# What the `ecRecover` change breaks

*As of 2026-12-10; the "two kinds of permit" section added 2026-12-14; "Since Dec 15" added 2026-12-17; "Since Dec 17" added 2026-12-19. From [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis): its [census report](https://github.com/ethereum/pq-chain-analysis/blob/main/REPORT.md) (November, by Kevaundray Wedderburn's fork) and its [EIP-8151 study](https://github.com/ethereum/pq-chain-analysis/tree/main/studies/eip-8151-impact) (CPerezz, still running). The counts below are mine, from the repo's 15,901 finding files on Dec 10. Much of the classification was done by agents; the repo says which cards no person or agent read.*

This is the evidence behind the biggest open fight in [Hegotá scope](hegota-scope.md).

## The change

[EIP-8151](tech.md#retiring-the-old-key): `ecrecover` looks at the code of the address it recovers. If that account has real contract code, it returns nothing. Gas: 3,000 warm, 5,900 cold, against 3,000 today (lowered on Dec 15, see below).

An account with only an EIP-7702 delegation still signs as before. Only real code switches the old key off.

## Two kinds of permit

*Added 2026-12-14, from the [Permit2 source](https://github.com/Uniswap/permit2/blob/main/src/libraries/SignatureVerification.sol), [OpenZeppelin's ERC20Permit](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC20/extensions/ERC20Permit.sol) and the EIP-8141 and EIP-8151 texts.*

`ecrecover` only does math. It returns the address that made a signature and never looks at the account. So a migrated account's old key still works wherever a contract trusts `ecrecover`.

| | Token's own `permit` (ERC-2612) | Permit2 |
|---|---|---|
| Where | Inside the token contract | One shared contract, approved once per token |
| How it checks | `ecrecover` only, in the common OpenZeppelin code | Looks at the signer's code first |
| Signer has no code | Old key works | `ecrecover` |
| Signer has code | Old key still works | Calls the account's `isValidSignature` (ERC-1271) |
| After migration, without EIP-8151 | A cracked old key can still move the tokens | Old key is dead; the wallet decides |

- The token `permit` column is the exposure in the table below. EIP-8151 is the only fix for tokens whose code can't change.
- Permit2 needs no change. A PQ wallet answers `isValidSignature` with `HASCLAIM`, and the signature rides in a proof frame of the same transaction. Shown working with mainnet Permit2 bytecode in [pq-frames](https://github.com/rahul-kothari/pq-frames) ([implementations](implementations.md)).
- After migration, a token's own `permit` only works through an EIP-8151 vouch, which needs the wallet's code to run in the same transaction.
- `HASCLAIM` does not look at account code either, so a contract that tests for a secp256k1 claim keeps accepting a retired key (EIP-8141, security considerations).

## Two problems that pull in opposite directions

**Without EIP-8151, a migrated account's old key keeps working** anywhere a contract calls `ecrecover`.

| What | Size |
|---|---|
| Contracts that accept only `ecrecover` for user signatures | 165 of the 346 biggest apps, $569B a year through them |
| Tokens with ECDSA-only `permit` | about $34B of supply, $22B of it in code that can't change |
| Biggest single cases | wstETH $8.4B, USDe $4.8B, DAI $4.4B, Morpho $2.2B, sUSDe $1.2B, GHO $0.7B |
| Checks account code first, so already safe once you have code | Permit2, USDC |

"Protection depends entirely on EIP-8151" for the tokens that can't change (report, section 6).

**With EIP-8151, some things break.**

| Kind | Findings | What it means |
|---|---|---|
| Breaks on activation day | 366 (195 critical, 171 low) | Fails for everyone the day the fork goes live. Mostly a gas amount fixed in the code. Value held by the critical ones is small: a few million dollars in total. |
| Breaks when someone else migrates | 80 | A signature you already rely on stops counting when its signer takes code. |
| Check before you migrate | 14,257, all "informational" | Works until a key holder migrates. The holder must act first: rotate the signer, or use a direct call instead of a signature. |

Notable ones:

- **OP Stack fault proofs** (rated high, about $680M): the dispute system answers an L2 `ecrecover` with L1's precompile. Once a signer has real code on L1, it "can rule wrongly".
- **ERC-4337 bundlers** (rated high): one shared signer taking code can void a whole bundle of pending operations.
- **Fixed 3,000-gas calls:** the exact pattern is rare. The census found it in only 3 unique codes since block 18M. The wider class (any fixed or capped gas on the way to `ecrecover`) has 226 findings.
- **BitGo-style multisig wallets that can't change:** about 21,900 of them hold 390,000 ETH behind fixed ECDSA signers. EIP-8151 does not help or hurt them; "owners must move funds".

## What this says about the decision

- The breakage on day one is real but small in money. The repo's own rule is that value never lowers a rating, so "critical" here means "certain to break", not "large".
- The exposure without the change is large: tens of billions in tokens whose code can't be fixed.
- The biggest group by far is not breakage at all. It is 14,257 notices that say "do this before you migrate".
- The fix that went in on Dec 9 (a migrated account can "vouch" for one old-style signature per transaction) is aimed at that group and at `permit` flows. Since Dec 18 it is the VOUCH instruction (below).
- The lower gas ([EIPs #12854](https://github.com/ethereum/EIPs/pull/12854), merged Dec 15) is aimed at the day-one group.

## Since Dec 15

- **Gas lowered.** [EIPs #12854](https://github.com/ethereum/EIPs/pull/12854) merged Dec 15: base cost 2,800, so a warm signer costs 3,000 as today. A contract that forwards a fixed 3,000 gas now works if the transaction warms the signer first, with an access list for example (EIP-8151 text).
- **Carlos (CPerezz) at the [community call](calls.md), Dec 15:** with the lower gas and the vouch, "90% of the issues or 95% of the issues are just gone". He said the vouch cannot fix the OP Stack fault-proof contract, which he hears is moving to ZK proofs, or accounts reached through user operations or relayers.
- **A relayer tested it on hegota-devnet-0** ([thread](https://ethereum-magicians.org/t/30787), [repo](https://github.com/mortezashojaei/pqai-signature-paths), Dec 15). For a migrated payer:

| Path | Result |
|---|---|
| Token `permit` (OpenZeppelin), relayed | reverts |
| Same `permit` inside the payer's own call that sets a vouch | settles |
| ERC-3009 with `ecrecover` only | reverts |
| ERC-3009, Circle v2.2 routing, wallet signature (ERC-1271) | settles |
| Permit2, wallet signature (ERC-1271) | settles |
| Wallet whose ERC-1271 still checks `ecrecover` against itself | reverts |

- What he draws from it: gasless approval through `ecrecover`-only tokens is gone for a migrated payer, because in a relayed call the payer's code never runs and so cannot vouch. Wallets must change their ERC-1271 logic when they turn ECDSA off. One person's test, run with `eth_call` and state overrides; I did not rerun it.
- **Two fixes proposed for the relayed case, neither merged:** a draft ERC for a standard `vouch` entrypoint a relayer can call ([thread](https://ethereum-magicians.org/t/30788), [repo](https://github.com/mortezashojaei/relayable-vouches)), and a `VOUCH` precompile in place of transient storage ([EIPs #12949](https://github.com/ethereum/EIPs/pull/12949), open). Circle asked for vouching through verified claims at the community call; Toni took it offline.
- A wallet and app migration note was added to the EIP ([EIPs #12960](https://github.com/ethereum/EIPs/pull/12960), merged Dec 18). It says signatures made before migration, such as outstanding permits, may still check out off chain but fail on chain unless the account vouches.

## Since Dec 17

- **The vouch is now its own instruction**, VOUCH (`0xa5`, 100 gas), in [EIP-8565](https://eips.ethereum.org/EIPS/eip-8565) (merged Dec 18, [EIPs #12965](https://github.com/ethereum/EIPs/pull/12965)). It replaces the transient-storage slot and the precompile idea (#12949). Two reasons in the text: transient storage is wiped between frames, and any library the account runs through `DELEGATECALL` could have vouched. The vouch now lasts the whole transaction. It is in the devnet-1 draft. A cleanup that moves the vouch text out of EIP-8151 is open ([EIPs #12983](https://github.com/ethereum/EIPs/pull/12983)).
- **The relayed case is still not fixed.** VOUCH still needs the payer's own code to run in the transaction.
- **Mempool rule simplified** ([EIPs #12967](https://github.com/ethereum/EIPs/pull/12967), merged Dec 17): one limit on pending transactions per recovered address, in place of the two-part split. The EIP now works an example: with a limit of 16, one key switch costs about 2,760 gas per invalidated transaction ([EIPs #12980](https://github.com/ethereum/EIPs/pull/12980)).
- **7702 delegations, counted.** A MetaMask engineer scanned every type-4 transaction: 14.4M accounts hold a live EIP-7702 delegation, but 86% hold no ETH. About 489,000 hold at least 0.001 ETH, with about 286,000 ETH between them; 20 delegate contracts cover 97% of that ETH ([ethresear.ch](https://ethresear.ch/t/26356), Dec 18, his own measurement). These are the accounts that would need an extra step to move under a set-key design.
- **EF checker.** The EF plan page now links a [one-address checker](https://ethereum.github.io/pq-chain-analysis/) for these findings, "best effort" (Dec 18).

## Wider census (not only `ecrecover`)

- In one year, 787,000 addresses made 32.2M transactions that used pre-quantum signature or curve checks inside the EVM. About 5% of all mainnet transactions.
- `ecrecover` is nearly all of it. 75% of its callers are EIP-7702 accounts, 18% contract wallets, 6% apps.
- Lattice signatures are almost absent on mainnet: six verifier contracts, about 13 calls.
- 43 big contracts are both unchangeable and have no other path: $15.6B held, mostly in the `permit` tokens above.
- Operator and committee keys (market-maker quote signers, CCTP attesters, Wormhole guardians, oracle signers) carry about $544B a year and "are independent of user PQ-ness". 117 contracts can rotate the key but not the scheme.

## Limits

- The EIP-8151 study is marked "running". It can't be reproduced yet; its engine is not published.
- "Code at a signer is simulated: no account can take real code before the fork."
- 376 code families without source are not settled. 2,094 of the findings are still "candidate", not confirmed.
- I did not find the "about 1,000 multisigs" figure quoted at PQ-EL #1 in the repo. It stays sourced to the call.
- Check one contract: <https://ethereum.github.io/pq-chain-analysis/>.
