# ERC: Relayable Vouches for Restricted ecRecover

https://ethereum-magicians.org/t/30788 , fetched 2026-12-17, 14 posts

mortezashojaei | 2026-12-15 02:26:46 UTC | #1

Under EIP-8151, a migrated account can make `ecRecover` return its address again by vouching for an exact `(hash, v, r, s)` in its own transient storage. Only the account's code can write that slot, so this works when the account sends the transaction. It does not work for relayed flows (gasless `permit`, ERC-3009 transfers), where the relayer sends the transaction and the payer's code never runs. In [an earlier post](https://ethereum-magicians.org/t/relayed-token-signatures-after-migration-to-post-quantum-accounts-results-from-hegota-devnet-0/30787) I tested these flows on hegota-devnet-0: without a vouch, every `ecrecover`-only path reverts for a migrated payer.

This ERC standardizes the entrypoint a relayer can call:

```
function vouch(Vouch[] calldata vouches, uint256 deadline, bytes calldata authorization) external;
```

`function isVouched(bytes32 hash, uint8 v, bytes32 r, bytes32 s) external view returns (bool);`

`function vouchAuthorizationHash(Vouch[] calldata vouches, uint256 deadline) external view returns (bytes32);`

Anyone can call `vouch`. The account checks `authorization` under its own scheme (a post-quantum signature, a multisig, a `HASCLAIM` check in a frame transaction) over an EIP-712 message that binds the exact inputs, the account, the chain and a deadline. The account's own calls may skip the check.

The vouches are meant to last for the transaction (or the EIP-8141 frame), not for one wrapped call. Relayed flows need that lifetime, as @frangio argued in the EIP-8151 thread: ERC-3009 `receiveWithAuthorization` requires the payee to be the caller, and a call routed through the account cannot complete it. This departs from EIP-8151's recommendation to clear a vouch after the call it was meant for, and the draft explains why in its Rationale.

There is no nonce. An authorization only vouches for signatures the account has already approved, and the consuming contracts keep their own replay protection.

Draft, reference implementation, test vectors and tests: https://github.com/mortezashojaei/relayable-vouches

On hegota-devnet-0, simulated with `eth_call` and state overrides with the payer on `0xef0101`, one relayer batch running `vouch`, `permit`, then `receiveWithAuthorization` (payee: the batch contract) settles. It reverts without the vouch, with a vouch for another signature, with an authorization from a key the account does not accept, and with an expired authorization.

Open questions:

1. Should the interface also define an optional `vouchAndCall` for accounts that prefer call-scoped vouches, as in Glaux's module, or is one lifetime better for interoperability?
2. How should an authorization travel from the wallet to the relayer: a wallet RPC method, or a field in payment payloads such as x402's?
3. Should the interface include an event, or a way to revoke an authorization before its deadline?

Feedback from wallet teams is especially welcome. @bernalli, I'd value your view given the Glaux module.

-------------------------

Zealynx | 2026-12-15 12:05:49 UTC | #2

Read the draft and RelayableVouches.sol. One thing on the self-call path: vouch() skips the authorization check when msg.sender == address(this). The "Restricted execution rights" note says session keys and modules must not reach vouch, but that's only in Security Considerations. 

Would it help to make it a MUST in the spec, since anyone inheriting the reference contract gets that skip for free? On revocation, with no nonce an authorization works until its deadline, so short deadlines do most of the job. I'd only add revocation if wallets really need to cancel one that's already out.

-------------------------

mortezashojaei | 2026-12-15 20:56:33 UTC | #3

Good point, done. The Specification now lets an account skip the checks for its own calls only if no session key, module or executor can make it call itself, and the reference contract has the skip off by default, so inheriting it is safe.

Agreed on revocation. I'll leave it out unless a wallet team needs it.

-------------------------

mortezashojaei | 2026-12-15 20:57:45 UTC | #4

Updated the draft: https://github.com/mortezashojaei/relayable-vouches

* Self-call skip: conditional, off by default (thanks @Zealynx).
* Relayer flow: vouch every recovery in the call path, including the relayer's own signature check (from @siriusthemaster's devnet run).
* New Rationale section on recovering from PROOF frame claims.

@mirabel on the PQAI call you suggested recovering from frame claims instead of a TSTORE vouch. I agree it is simpler for relayers and needs no wallet code. One gap I see: as sketched in EIP-8141, a post-quantum claim recovers the key's alias address, not an account that migrated in place, so a permit owned by that account would still fail. Do you see a way to map the claim to the account? If so, the two fit together: claims for frame transactions, this interface for legacy transactions and signatures users already hold.

@Nerolation on keeping ecRecover cheap: this ERC adds no work to ecRecover. It only standardizes how an account writes the vouch EIP-8151 already reads.

@CPerezz does a relayer-callable vouch cover the relayer part of the gap you described on the call? It can't help where nothing runs before the recovery, like a VERIFY frame, and I'm not sure it helps for user ops.

-------------------------

mirabel | 2026-12-16 00:56:36 UTC | #5

The trick to recovering the address is to put it into the "signature" s. We need some way for the account to then recognize its own key - either 1271 style verification (stateful) or modify 8151 to add the key to the account code. 

Here is how it could work end-to-end:

**Migrated account code:** Modify EIP-7851 to add keyhash to account code

`0xef0101 || delegate (20 bytes) || keyhash (32 bytes)      // 55 bytes`

\- `keyhash = keccak256(pk)` is the same key format as an 8141 `LEANSPHINCS_VERIFIER` claim.

**Payload sent to dapp:** Build h as normal, r,s,v are modified:

```
h = digest of message

r = 0 # sentinel value
s = migrated account address (left-padded),
v = 27 
```

**PROOF frame**: The post-quantum key claims the account and digest.
`LEANSPHINCS_VERIFIER, key = keyhash, msg = keccak256(PREFIX || h || v || r || s), proof = pk || signature`\`. 

Choose some PREFIX for domain separation.

**ecrecover code:** The account claims the key

```
def ecrecover(h, v, r, s):

if (v not in {0, 1, 27, 28}) 
   # old OpenZeppelin (<= 4.7) and many copies of it require v in {27, 28}
   # so we can't use v as a sentinel
   return EMPTY

if r != 0:
   # r == 0 is the sentinel because a real ECDSA signature never has r == 0 
   return legacy_ecrecover(h, v, r, s)

if not is_frame_tx:
   # claims exist only in an EIP-8141 frame transaction. 
   return EMPTY

if s >> 160 != 0:
   # s carries the account address, also ensures "s <= n/2" check in
   # OpenZeppelin >= 4.7 passes.
   return EMPTY

A = address(s)
code = raw_code(A) # the raw bytes in state, without following the delegation. 
if (len(code) != 55 or code[0:3] != 0xef0101):
    # only migrated accounts qualify. 
    return EMPTY

key = code[23:55] # read key from the account code
m = keccak256(PQ_PREFIX, h, v, r, s) # bind digest h to account address s
if not HASCLAIM(LEANSPHINCS_VERIFIER, key, m):
   # note: potentially can put preferred verifier id into account code as well
   return EMPTY

return A
```

-------------------------

Zealynx | 2026-12-16 10:05:04 UTC | #6

Thanks, off by default is the right call. One thought on the new condition: whether a session key, module or executor can make the account call itself isn't something the contract can check on-chain, so it's really something the deployer asserts. Maybe say who asserts it, for example a flag set only in the constructor, so a wallet that adds a module later doesn't keep the skip on without noticing.

-------------------------

siriusthemaster | 2026-12-16 17:22:46 UTC | #7

thanks for adding it to the relayer flow. the forwarder and vouch run is now merged in ecrecover-lockout-harness as its own case, cases/forwarder-vouch, run with ./run.sh --forwarder. it uses read only eth_calls at hegota-devnet-0 block 6646, pinned by hash. both migrated payer states revert with SignerCodeRestricted at the relayer's own check. vouching the withdrawal signature and the permit signature together settles, vouching only one does not, and erigon, reth and nethermind give the same cells. feel free to link it from here.

-------------------------

bernalli | 2026-12-16 19:18:22 UTC | #8

@mortezashojaei @siriusthemaster Quick update: I merged `IRelayableVouches` (`vouch`, `isVouched`, `vouchAuthorizationHash`, `supportsInterface`) into `Glaux8151VouchModule` alongside call-scoped `vouchAndCall`: https://github.com/glaux-eth/glaux/pull/105

It uses the `"RelayableVouches"` v1 EIP-712 domain, keeps the self-call authorization skip off, requires an anchored non-upgraded `MODE_PQ` account, and verifies the authorization directly against the account's live SLH-DSA-SHA2-128s reserve root. Happy to align if the draft interface changes.

-------------------------

siriusthemaster | 2026-12-16 21:05:57 UTC | #9

thanks bernalli, good to see IRelayableVouches live in Glaux8151VouchModule with the self call skip off. i will add it to the forwarder-vouch case in ecrecover-lockout-harness as a second implementation once the draft interface settles.

-------------------------

mortezashojaei | 2026-12-16 22:43:11 UTC | #10

Thanks, this solves the address problem: putting the account in s and the key hash in the account code lets ecRecover return the account itself, with no wallet code. For frame transactions I think it's cleaner than a vouch.

Where I see the two fitting together:

* It only works in frame transactions (your is_frame_tx check). Today's relayers, x402 facilitators and 4337 bundlers send ordinary transactions, and a vouch works there.
* It fixes one key and one verifier in the account code. Key rotation or a 2-of-n scheme like Glaux's needs a code rewrite, while a vouch leaves the authorization scheme to the account.
* It needs signatures in the new format. Permits and orders signed before migration only work through a vouch.

So I'd see your change as the long-term path for frame transactions, and this ERC as the path for everything else until then. Would you want to write it up as a draft EIP? I'd be glad to help with the spec text and test cases, and to prototype the ecrecover change in a client so it can be tried on a devnet.

-------------------------

mortezashojaei | 2026-12-16 22:44:10 UTC | #11

Agreed, the contract can't check that, so the deployer asserts it. I'll make the opt-in an immutable set in the delegate's constructor and say in the spec that a wallet that later adds modules must ship a delegate with it off.

-------------------------

mortezashojaei | 2026-12-16 22:48:01 UTC | #12

Thanks, linked it from the repo. Your tip on the eRPC proxy mattered: pinning each client with X-ERPC-Use-Upstream, both of my suites now give the same results on Erigon, Geth, Reth, Nethermind, Besu and ethrex. Nimbus's RPC ignores state overrides, so these cases can't run there.

-------------------------

mortezashojaei | 2026-12-16 22:48:56 UTC | #13

Great to see it in Glaux. I read the module: same type strings, domain and slot formula as the draft, so the draft's test vectors apply to it. I've listed it under implementations in the repo.

-------------------------

mirabel | 2026-12-17 00:27:48 UTC | #14

Happy to write this up! Let's connect.

-------------------------

