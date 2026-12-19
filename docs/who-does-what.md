# Who has to do what

*As of 2026-12-10; updated with Dec 17–19 changes on Dec 19. Rewritten from the topic docs after they were checked against original sources. Each section links to the doc that holds the sources. Hegotá scope is not final until Dec 17, so "after Hegotá" items assume the scope in [forks](forks.md) holds.*

Two voices disagree on urgency. The EF site says plan around H1 2027 ([for-you](https://pq.ethereum.org/for-you/)). Justin Drake says big custodians should move in 8–12 weeks ([Dec 3](https://x.com/drakefjustin/status/2128545577956782355)); he is one researcher and says part of it is a guess. Both are labeled below.

## At a glance

| Who | Now | After Hegotá | At the consensus fork (Izar) |
|---|---|---|---|
| Regular users | Nothing. Watch for scams. | Switch to a PQ account in your wallet. Same address. | — |
| Whales | Know which addresses are exposed. Consider bunker mode. | Migrate, test with a small account first. | — |
| Exchanges, custodians | Move funds off exposed keys. Ask your MPC vendor for a plan. | Accept and send frame transactions. Rotate hot keys. | — |
| Stablecoin issuers | Plan admin-key rotation. Say what happens to unmigrated holders. | Stop accepting old-key permits from migrated accounts. | — |
| Wallet teams | Build on hegota-devnet-0. Agree a seed-phrase standard. | Ship migration. | — |
| Solo stakers | Convert to `0x02`. Get off `0x00`. | Register a leanXMSS key from your withdrawal address. | Unregistered validators are exited. |
| Pools, operators | Work out who controls each withdrawal address. | Register at scale. | Change failover: one key, one machine. |
| App devs | Find every `ecrecover` and permit. Fix hardcoded gas. | Accept contract signatures. | — |
| L2s | Pick a scheme. Plan for bigger signatures. | Decide on frames and EIP-8151. | Blobs and light clients change. |
| Bridges | If you use sync committees or BN254, start replacing them. | — | Sync-committee light clients stop. |
| Privacy apps | Tell users what to do. Tornado Cash users: withdraw. | — | Cheap hash-based proofs (if EIP-8288 and leanPCS ship). |
| Core devs | Devnets. Execution scope mostly set Dec 17; spec freeze aimed for Dec 29. | — | Choose pq-gasper or pq-orbit. |

## Regular users

**Now: nothing.**

- EF: "For most individual holders, no migration action is needed today."
- Drake: "If you hold less than $10M in assets, no action is currently required."
- **Scams are the real risk.** "Ignore anyone asking you to 'migrate' or 'register' your wallet keys." Since Dec 18 the EF page also names "free or discounted migration services".
- The EF page (Dec 18) now says to **"expect to keep your address"**: the frames route upgrades the account in place, while an ERC-4337 smart account before Hegotá means a new address and moving funds.
- EIP-7702 delegation alone does not make you safe. The old key still works.
- **If you have money in Tornado Cash: withdraw.** One transaction per deposit, to fresh addresses ([bn254](bn254.md)).

**After Hegotá:** your wallet offers a switch.

- You keep your address. One transaction adds a leanSPHINCS key and turns the old key off for good ([tech](tech.md)).
- It can't be undone. If the new account's code is wrong, the account is stuck.
- Disabling the old key is opt-in. Nothing forces you at the fork.
- A send costs more: about 290K gas against 21K today, because the signature is 5.6 KB (about 345K if the EIP follows the repo to 6.8 KB; EIP-8141 text of Dec 19) ([cost per send](tech.md#cost-per-send)). Aggregation, which fixes this, is not in Hegotá.
- A key signs about 130,000 times (repo, Dec 14; it was 340,000). A person won't reach that, and going over weakens the key slowly, not at once.
- **Your seed phrase may not move between wallets.** The leanSPHINCS repo merged a recipe on Dec 18, and ERC-8499 is being rewritten on SatoshiLabs' drafts. No wallet ships either yet ([wallets](wallets.md)).
- Old `permit` approvals can still work after you migrate, on most tokens. EIP-8151, scheduled for Hegotá, closes that for `ecRecover`-based checks.

**Good to know:** an address that has sent a transaction has shown its public key. One that only received has not.

## Whales

**Now: review exposure with a security team.** Over Drake's ~$10M line you count as a "sophisticated actor".

- List your addresses with exposed keys.
- Bunker mode: keep funds in addresses that have never signed; move to a fresh one on every spend. Two unaudited tools exist ([implementations](implementations.md)).
- A key is still visible between broadcast and inclusion.
- Specialist setups can lock you out. Ethlabs: "Unless you belong to a small subset of technical users, you should not migrate today."
- If an attack is expensive, the biggest balances go first.
- Multisig owners: Safe's backend rejects signatures over 5,000 bytes today, so a leanSPHINCS owner can't use the Safe app yet ([wallets](wallets.md)).

## Exchanges and custodians

*Full detail: [custody](custody.md).*

**Now: move funds off exposed keys, and find out if your signing stack can do hash-based signatures.**

- EF: "Map which of your keys are exposed and long-lived." "Plan around the H1 2027 target."
- Drake: put cold storage in bunker mode and migrate "within weeks, e.g. 8-12 weeks."
- What peers have said: Coinbase aims for 85% of assets in hidden-key addresses by Feb 28, 2027. Binance is consolidating into never-used addresses. Fireblocks ships sweeps now and a roadmap to end of 2027. Nobody has announced PQ signing on Ethereum.
- **The hard part is MPC.** Most custody runs on it, and threshold signing of hash-based signatures is slow and hard. Circle and Fireblocks both name a smart-contract multisig or an HSM as the interim answer.
- **Don't plan around ML-DSA for Ethereum.** L1 picked hash-based only ([Ethereum Institutional](https://ethereuminstitutional.org/insights/the-post-pqai-shift)).
- Fresh addresses are a stopgap. They do nothing for keys that sign repeatedly: hot wallets, admin roles.
- After Hegotá: accept deposits from, and withdraw to, accounts that are not one ECDSA key. Parse frame transactions and their receipts.
- Sweeping many deposit addresses at about 500K gas each is a real cost. Nobody has published numbers.
- Staked ETH: the withdrawal address must register the validator's new key. Work out who holds it.
- Test on hegota-devnet-0.

## Stablecoin and token issuers

*Full detail: [custody](custody.md).*

- **Admin keys.** Owner, pauser and blacklist roles that are single keys need a rotation plan. No issuer has published a date.
- **Old permits.** 359 of 406 permit tokens still accept the old key after an account migrates. USDC refuses.
- **Unmigrated holders.** Circle's paper says that when it turns classical signatures off, "assets held in accounts that have not migrated will be frozen for user protection." Proposed, no date. Others have said nothing.
- Tokens that can't be upgraded (USDT on Ethereum, DAI) depend entirely on what the protocol does.

## Wallet teams

*Full detail: [wallets](wallets.md).*

**Now: build on the devnet. Most of the transition happens here.**

- Build and sign a PROOF-frame transaction on hegota-devnet-0, then devnet-1 (Dec 21–23, 160-bit keys).
- **Missing standards, in order of pain:** seed phrase to leanSPHINCS key; how a restored wallet finds its PQ accounts; a wallet RPC for PQ signing; tracking a key's signature count across devices.
- Seed phrase: the lean-sphincs repo has a recipe (SLIP-0010 path, merged Dec 18). ERC-8499 is being rebuilt on SatoshiLabs' SLIP-0027/0028 (draft, Dec 17). The two still differ ([wallets](wallets.md)).
- The EF page (Dec 18) asks wallet teams to join the standard work and wait for it before shipping a PQ account.
- Signing hash changed Dec 17: 40 bytes of SHAKE256, not Keccak ([frames](frames.md)).
- Migration must close both doors: the transaction path (EIP-7851) and the contract path (EIP-8151).
- Ways to brick an account at migration: delegating to an address with no code, to a precompile, or to another delegated account.
- Signature limit: 130,687 per key for people, about 34M for automated signers (repo, Dec 14). High-volume signers must count and rotate.
- **Hardware:** no vendor has shipped leanSPHINCS. A third-party Ledger Nano S+ app models 18–29 s per signature; nothing is measured on the current parameters.
- **ERC-4337 accounts** work before the fork but need a second migration to frames after it.
- **Multisigs:** each owner becomes a PQ verifier contract. Safe says this needs no move of funds; its transaction service needs its size cap raised first.
- The parameters are set and under audit. They can still change if the audit finds something.
- Calls to join: transaction signatures (PQTS), PQ-EL, the Dec 15 community call.

## Validators

*Full detail: [tech](tech.md#validators-registering-and-switching).*

**Solo stakers — now: get your credentials in order.**

- **On `0x00`: convert to `0x01` now.** At the switch fork, `0x00` funds are locked (EIP-8530 draft). After Hegotá, a deposit that would create a new `0x00` validator loses the ETH (EIP-8365).
- **`0x01` and `0x02` validators can register a PQ key** in the current text (EIP-8483, changed Dec 14). Before that it was `0x02` only, which the calls questioned because many pooled validators are `0x01`.
- After Hegotá: your **withdrawal address** registers a leanXMSS key. Not your validator key.
- One key per validator per network. Reusing a key across validators or testnets weakens it.
- Miss registration and you are exited at the switch fork. Funds return after about 73 days.
- Keys are stateful. Never run one key on two machines. Never restore an old backup and start signing.
- If pq-orbit is chosen: small validators attest rarely, with rewards and penalties scaled up.
- **From Glamsterdam (Jan 26) until Izar, attester slashings are off** (PQ-CL #11, Dec 18; to be ratified). Proposer slashings stay. Slashers keep running and offences stay on chain, so core devs said misbehaviour could still be punished later. Keep your slashing protection on.
- Registration fee stays 0.0005 ETH per request (PQ-CL #11).

**Pools and operators — now: preparing.**

- Find out who controls each withdrawal address. The operator often doesn't.
- Failover changes. A hot standby with a copy of the key can destroy it. The keystore draft (EIP-8310) makes signing without the usage count a hard error.
- Distributed validators still work: Obol has a 3-of-4 leanXMSS test running. Key generation is the cost.
- Consolidating to `0x02` now puts you on the registration path and helps the network.
- Registration may open before the fork; the contract can be deployed early. Its addresses are now in EIP-8483 (Dec 18): validator registration `0x8874…8483`, builder `0xB02e…8483` ([FACTS](../FACTS.md)).
- Moving a leanXMSS key between signers: a file format (EIP-8559) lists used leaf ranges. Lido's TEE signer backs it (PQ-CL #11, magicians 30778).

## App and contract devs

**Now: audit.**

- Find every place you check a signature: `ecrecover`, permits, custom verifiers.
- "Don't assume an account is controlled by a single ECDSA key."
- **EIP-8151 changes `ecRecover`** (scheduled for Hegotá Dec 17): it returns nothing for a migrated account, and costs 5,900 gas cold (3,000 warm, as today). Contracts that forward exactly 3,000 gas break unless the signer is warmed first, for example with an access list. Analysis: [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis).
- About 1,000 multisigs that can't be upgraded could lock funds if a signer migrates (PQ-EL #1).
- **Sign-in:** stop checking logins by recovering an address offline. Check on chain, on the chain named in the message. A retired key still signs. See [sign-in](sign-in.md).
- Accept contract signatures (ERC-1271) wherever you take signatures. A migrated account's wallet code decides how its signature is checked.
- A migrated account can "vouch" for one old-style signature per transaction, so `permit` flows can keep working. Since Dec 18 this is a new instruction, VOUCH ([EIP-8565](https://eips.ethereum.org/EIPS/eip-8565)), and the vouch lasts the whole transaction. The wallet's code has to run in that transaction, so relayed `permit` still fails ([ecRecover impact](ecrecover-impact.md)).
- **SELFDESTRUCT reverts inside frame transactions** (EIP-8141 text since Dec 17), even when used only to send ETH. Contracts that a migrated account calls in a frame transaction must not rely on it.
- The EF's [contract checker](https://ethereum.github.io/pq-chain-analysis/) looks up one address against the EIP-8151 findings. Best effort: no finding is not a clean bill (EF plan page, Dec 18).
- **Glamsterdam comes first and also breaks things.** EIP-8037 breaks contracts with hardcoded gas amounts. Fix by mid-January.
- Admin keys and upgrade multisigs: plan their rotation.
- Governance: a forged vote from an unmigrated address is a risk. Apps can read the `0xef0101` code prefix to tell migrated accounts apart (an idea from [one thread](../sources/tweets/2026-12-09-leo_glisic-how-will-eoas-migrate.md), not a standard).
- Join the [Dec 15 community call](https://github.com/ethereum/pm/issues/2343).

## Privacy apps and anything on BN254

*Full detail: [bn254](bn254.md).*

- EF, Dec 6: treat BN254 as insecure. No break has been shown and no method is public.
- **Can't be upgraded** (Tornado Cash, Privacy Pools v1, old Aztec): users must withdraw. Tornado Cash held about $399M on Dec 10, down from $444M on Dec 7.
- **Upgradeable** (RAILGUN, Privacy Pools v2): say what the plan is. RAILGUN's upgrade takes a vote and a 7-day wait.
- Stopgaps teams use: a TEE as a second check, BLS12-381 (also doubted), or checking a STARK directly.
- The real fix (EIP-8288 plus leanPCS) is not in any fork. EIP-8288's draft doesn't yet enable the proof type you need.
- Past privacy can't be repaired.

## L2s

*Full detail: [L2s and bridges](l2s-bridges.md).*

- **Each L2 picked differently.** Base and Polygon: NIST schemes. Starknet: Falcon. Arbitrum: SPHINCS family. Optimism: undecided, with a 2036 date written before December. L1: leanSPHINCS. Whether one account works the same on L1 and L2 is open.
- No L2 has said it will adopt frames.
- **Signature size.** One third-party test: a batch holds about 155 transfers instead of 6,600. Zk rollups can fold signatures into their proof. Optimistic rollups have no accepted answer.
- **EIP-8151** makes `ecRecover` depend on account state. A fault proof replayed on L1 can disagree with L2.
- **Proofs.** Most zk rollups wrap in BN254. ZKsync is adding a hash-based second proof; Base runs a TEE next to its ZK prover.
- **Keys.** Sequencer, batcher, admin and security-council keys need a plan. Several teams name them; none gives a date.
- **Blobs** use KZG, which a quantum computer breaks. The replacement (EIP-8479) is an unmerged proposal. Fallback is calldata, at higher cost.

## Bridges and light clients

*Full detail: [L2s and bridges](l2s-bridges.md).*

- **The switch fork removes sync committees** (EIP-8530 draft). Light clients built on them stop at that fork.
- The EIP points to optional execution proofs (EIP-8025). An objection on the forum says that covers execution, not consensus. No answer yet.
- Signer-quorum bridges: Chainlink says hybrid signatures in 2027. LayerZero covers only its own chain. Wormhole, Axelar and Hyperlane have no public plan (tracker).
- Drake: security councils and bridge operators "have a similar duty of care" to custodians.

## Core devs and client teams

*Full detail: [forks](forks.md), [calls](calls.md).*

- EF: PQ is "the first priority for everyone at the EF."
- Hegotá is PQ only. FOCIL and Quick Slots are out.
- Dec 11: hegota-devnet-0. Dec 17: ACDE #251 set most of the execution scope ([scope](hegota-scope.md)).
- Open in Hegotá: the extra verifiers and the Keccak-f opcode (Dec 29), RLP or SSZ, the transaction ID, the `0xA7` opcode number, timing (EF wants Q1 2027; core devs say March to June). EIP-7851 and EIP-8151 were scheduled Dec 17.
- Open for Izar: pq-gasper or pq-orbit. Headliner decided in January.
- Attester slashings off from Glamsterdam until Izar (PQ-CL #11, Dec 18); ratify at the next consensus call.
- Hardening against AI bug-finding is part of the job.

## Other chains

See [other chains](other-chains.md). Short version: Ethereum and Bitcoin chose hash-based signatures only; most others chose lattice schemes, and several already have opt-in PQ accounts live.
