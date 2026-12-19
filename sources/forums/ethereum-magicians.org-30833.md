# ERC-8569: Threshold Quorum Verifiers

https://ethereum-magicians.org/t/30833 , fetched 2026-12-19, 5 posts

bernalli | 2026-12-18 20:27:01 UTC | #1

I want a wallet or council executor to be able to ask one question. Did enough distinct members of this roster approve this exact action under this policy?

I propose one function on top of ERC-165.

```solidity
interface IQuorumVerifier is IERC165 {
    function verifyQuorum(bytes32 rosterRoot, bytes32 actionDigest, uint256 policy, bytes calldata proof)
        external
        view
        returns (bool);
}
```

The selector and interface ID are both `0xcf61b5e4`. I keep the roster and policy visible so I can check which threshold applies at the call site. The verifier defines the roster commitment, policy encoding and proof format.

I require the verifier to bind all three public inputs and count each member at most once. I accept only a successful static call returning exactly one 32-byte word equal to one. The application handles nonces and execution.

I built a [Zero-DKG adapter](https://github.com/glaux-eth/pq-stark-prover/blob/main/quorum/examples/ZeroDkgQuorumVerifierAdapter.sol) for the [interface](https://github.com/glaux-eth/pq-stark-prover/blob/main/quorum/examples/IQuorumVerifier.sol) and an [ERC-1271 signer](https://github.com/glaux-eth/pq-stark-prover/blob/main/quorum/examples/SafeQuorumErc1271Signer.sol) that passes the proof as the signature. For a Safe transaction, I use `ZeroDkgSafeTxSigner` to bind the Safe hash to the action format the proof checks.

I also wrote a [Safe 1.5.0 example](https://github.com/glaux-eth/pq-stark-prover/blob/main/quorum/examples/safe-9of12/Safe9of12QuorumSigner.sol) with one contract owner and a Safe threshold of one. I set the policy threshold to nine and check the twelve-member roster off-chain. This signer calls the native verifier directly.

I measured [2,966,675 gas for verification and 3,095,101 for controller execution](https://github.com/glaux-eth/pq-stark-prover/blob/main/quorum/README.md#measured-evm-gas-and-transaction-size) on both Prague and Osaka. I used a 100,177-byte proof with two weighted approvals at capacity 16. I calculated 4,692,557 gas for the controller transaction after refund. I [tested the Safe binding separately](https://github.com/glaux-eth/pq-stark-prover/blob/main/quorum/examples/safe-9of12/README.md#honest-limits) and have no end-to-end gas figure for a nine-approval Safe transaction.

I describe the proof system on [Ethereum Research](https://ethresear.ch/t/zero-dkg-hash-only-post-quantum-threshold-quorums-on-todays-evm-4-69m-gas-t-5-break-even/26464). I would not use this unaudited prototype for funds or upgrades.

I'd particularly like feedback on two decisions.

1. Should I keep the roster and policy explicit, or encode them as a single [ERC-7913 key](https://eips.ethereum.org/EIPS/eip-7913)?
2. For a council with separate emergency and upgrade thresholds, can I express both rules with one roster root and two policy words? What would that leave out?

-------------------------

ted0x | 2026-12-19 05:59:49 UTC | #2

@bernalli The consumer rules reject a verifier that is a 7702 delegation indicator, but say nothing about the ERC-1271 signer itself. An EOA can delegate to a deployed `ZeroDkgSafeTxSigner`. It then answers `isValidSignature` with the council's roster and policy, since they're immutables in the code, and looks like a quorum-only owner. Its own key still signs for it wherever ecrecover is tried. Three tests at 296fffa, with the wire-only probe:

- The delegated EOA accepts a quorum proof for a Safe tx hash and refuses an empty one.
- The EOA's ECDSA signature over the same hash passes Safe 1.5.0's v = 27/28 owner branch, with no proof.
- It also passes an ECDSA-then-1271 checker (OpenZeppelin's order).

So "a quorum as its sole authorization rule" can't hold for a delegated EOA, at least until something like EIP-8151 restricts its ecrecover, and the key can also re-delegate. Two small changes would cover it: apply the same 7702 check to whoever configures a quorum signer as an owner, and have the signer refuse to run as a delegate (`address(this) == SELF`, with SELF set in the constructor).

On your second question: two policy words over one roster root work in this profile. The policy is bound in both the statement and the preimage, so an emergency proof can't meet the upgrade rule. What the proof doesn't carry is which actions each policy may authorize. That mapping has to be fixed in the executor rather than picked by whoever submits, and the example controller holds a single `policyWord`, so it would need two controllers or a per-action policy table.

Tests: https://github.com/glaux-eth/pq-stark-prover/pull/31

-------------------------

bernalli | 2026-12-19 07:07:09 UTC | #3

Thanks for catching this and for opening PR #31. That is a real asymmetry in the draft.

The spec tells consumers to reject a delegated verifier, yet says nothing about the ERC-1271 signer itself. As your tests show, an EOA delegated to `ZeroDkgSafeTxSigner` exposes the council's immutable `rosterRoot` and `policy` and passes `isValidSignature` for proofs bound to its address, while keeping unilateral control. The exact same gap applies to `Safe9of12QuorumSigner`, where it also breaks the post-quantum guarantee.

Two nuances are worth spelling out clearly so we do not overstate what the contract-side check buys:

1. **The real security boundary is verifying the signer address at configuration time, not `address(this) == SELF`.** A malicious EOA can still delegate to a clone without `SELF`, bypass `isValidSignature` altogether on Safe 1.5.0 (`v = 27/28`, `v > 30` `eth_sign`, and `v = 1` via `msg.sender == owner` / `approveHash`, so even restricting `ecrecover` alone leaves `v = 1` open), or re-delegate via a Type-4 transaction against a pure ERC-1271 consumer. Checking that the configured signer has non-empty code, does not start with a `0xef01` delegation prefix (covering `0xef0100` and future `0xef01xx` variants with zero false positives under EIP-3541), and matches the expected immutable runtime bytecode closes both delegated EOAs and upgradeable proxy signers.
2. **`address(this) == SELF` is still useful as defense in depth.** It stops accidental delegation of an EOA to a canonical deployed signer and stops piggybacking on a verified signer's bytecode during setup dry-runs.

On question 2, agreed: binding `policy` in both the statement and the action preimage lets two policy words share one `rosterRoot`, while the executor has to fix the action-to-policy mapping. Two caveats to add when generalizing that to ERC-8569: the base `SafeQuorumErc1271Signer` passes `hash` through unchanged (so multi-policy profiles still need `policy` bound in the signed digest), and a multi-policy executor should isolate replay nonces per policy so a lower-threshold policy cannot consume nonces needed by a higher-threshold revocation or emergency action.

Next steps I will take:

* Update `ERC-8569` (`ethereum/ERCs#2400`) to broaden the delegation check to the `0xef01` prefix, add the signer configuration requirement and bytecode/proxy warning, and note per-policy nonce isolation for shared-roster multi-policy executors.
* Review and run CI on `glaux-eth/pq-stark-prover#31`, then follow up with `address(this) == SELF` and `0xef01` checks in the example signers/adapter (`SafeQuorumErc1271Signer`, `Safe9of12QuorumSigner`, `ZeroDkgQuorumVerifierAdapter`) and docs.

-------------------------

douglasborthwick-cry | 2026-12-19 16:15:08 UTC | #4

Thanks for keeping the roster and policy visible at the call site, it makes this easy to review. One gap between the draft and your own controller: how long an approval stays usable.

`ZeroDkgQuorumController` handles this. Each action carries `validAfter` and `validUntil`, `execute` checks them, and `cancelNonce` lets the quorum cancel an action it approved. The README in `quorum/examples` also says "Enforce validity windows and consume the nonce in the executor." The ERC text doesn't carry that over. The list of what a one-time action must bind is chain, account or executor, action contents and a nonce or unique identifier. Security Considerations says "Executors must enforce freshness even if validation is repeatable", but not what freshness means, and binding an epoch or the roster only ends old approvals when the roster or policy is rotated. An executor can follow every MUST in the draft and accept an approval signed years ago.

The verifier can't fill the gap, since its result "MUST NOT depend on the caller, block context or mutable application state". I think that rule is right. The Abstract says the application controls "when an approval can be used", but the Specification never tells it to set a limit.

The Safe signers show the effect. `ZeroDkgSafeTxSigner` and `Safe9of12QuorumSigner` use the controller's 416-byte preimage layout, but set `validAfter` and `validUntil` to zero and never check them, and a Safe transaction hash has no expiry field of its own. Take your 9-of-12 setup, with the signer as sole owner and no modules or transaction guard (from reading the code at `38e5736`, not run):

1. Six members sign a Safe transaction at the current nonce. The proposal is dropped, and the Safe executes nothing else for some months.
2. Three more members then sign the same hash. The proof verifies and the Safe executes it.

If one of the first six changes their mind in between, they can't take the signature back. They can ask the others not to sign, or get nine members to approve a different transaction at that nonce.

The check then means "nine members approved this at some point", not "nine members approve it now". Ordinary Safe owner signatures have the same limit, but here the preimage already has a place for the expiry.

Two possible changes:

- Add an expiry to the list for one-time actions, checked at execution, with an explicit way to say "no expiry" for pre-signed emergency actions. The text could also say that a single member can't withdraw an approval before the expiry unless the application provides a way.
- Cover the ERC-1271 path as well, since that is where the expiry gets lost today. The preimage already has the field, so what's left is how the signer learns the value, given that the expected digest has to be derived or authenticated "independently" of the proof. The rule that a quorum-only signer MUST return `0x1626ba7e` "if verification succeeds" would also need to allow for an expired approval.

-------------------------

bernalli | 2026-12-19 17:47:43 UTC | #5

Thanks for catching that gap between the controller and the Safe ERC-1271 examples, and for pointing out the wording issue in the ERC-1271 section.

You are right on both counts: setting `validAfter` and `validUntil` to zero silently dropped the expiry protection that `ZeroDkgQuorumController` enforces, and requiring `isValidSignature` to return `0x1626ba7e` whenever quorum verification succeeds would forbid an ERC-1271 signer from rejecting expired approvals.

I just shipped both fixes:

1. **Updated `ERC-8569` (`ethereum/ERCs#2400`):**

   * One-time actions `SHOULD` bind a validity window (`validUntil`, and optionally `validAfter`) into the approved digest unless approvals are intentionally non-expiring and documented as such or marked with an explicit no-expiry sentinel, and whenever a window is bound the executor or signer `MUST` enforce it.
   * Updated the ERC-1271 rule so a quorum-only signer returns `0x1626ba7e` if and only if both quorum verification and any signer-enforced constraints (such as validity windows) succeed, returning `0xffffffff` on expired or not-yet-valid approvals, and clarified that `signature` `MAY` carry `(validAfter, validUntil)` alongside the proof when hashed into `actionDigest` so `IQuorumVerifier` stays independent of block context.
   * Expanded Security Considerations to describe stale partial-approval accumulation, explicit cancellation/rotation, rejecting `validUntil == 0` in windowed profiles in favor of `type(uint64).max` opt-in, and the ERC-7562 `TIMESTAMP` conflict during `validateUserOp` (where ERC-4337 accounts should return packed bounds in `validationData` instead).

2. **Updated `ZeroDkgSafeTxSigner`, `ZeroDkgErc1271DigestSigner`, and `Safe9of12QuorumSigner` in `glaux-eth/pq-stark-prover#33` (merged at `4728773`):**

   * Signatures now carry a 16-byte big-endian `(uint64(validAfter), uint64(validUntil))` prefix before the raw wire proof (`abi.encodePacked(uint64(validAfter), uint64(validUntil), proof)`).
   * `isValidSignature` rejects short headers, `validUntil == 0`, and timestamps outside `[validAfter, validUntil]` fail-closed (`0xffffffff`), while hashing both bounds into the 416-byte `Controller.Action` preimage so neither value can be altered without re-signing.
   * `type(uint64).max` serves as explicit opt-in for non-expiring pre-signed actions, `actionDigest(bytes32)` reverts with `WindowRequired()`, and `actionDigest`/`actionPreimage` revert with `InvalidWindow()` if `validUntil == 0` or `validAfter > validUntil`.
   * `SafeQuorumErc1271Signer` keeps the raw timestamp-free path for executors and ERC-4337 validators that enforce validity externally.

-------------------------

