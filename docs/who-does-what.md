# Who has to do what

*As of 2026-12-10. Main source: [pq.ethereum.org/for-you](https://pq.ethereum.org/for-you/) (updated Dec 9), plus Justin Drake's Dec 3 post as reported by [The Block](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707).*

Note the split in tone. The EF site says plan around H1 2027. Drake says big custodians should move in 8–12 weeks. Drake is one researcher and says part of his post is guesswork. Both are below, labeled.

## Regular users

**Now: nothing.**

- EF: "For most individual holders, no migration action is needed today."
- Drake: "If you hold less than $10M in assets, no action is currently required." "Small wallets are safu."
- **Scams are the real risk.** "Ignore anyone asking you to 'migrate' or 'register' your wallet keys."
- Be wary of products claiming to make you quantum-safe today. EIP-7702 delegation alone does not.

- Vitalik: "For most users, you basically just need to wait for the leanSPHINCS wallet to come out, and then switch to it."
- **If you have money in Tornado Cash: withdraw.** See [threat](threat.md).

**Later:** the upgrade "will come through the wallets you already use." Ethlabs says PQAI accounts are weeks away, before any fork. After Hegotá, your wallet offers a switch to a post-quantum account. With Frames you keep your address. With an ERC-4337 smart account (may come earlier) you get a new address and have to move funds.

**Good to know:** if your account has ever sent a transaction, its public key is exposed. If it only received, it isn't. Past transactions stay valid either way.

## Whales

**Now: review exposure with a security team.** If you are over Drake's ~$10M line, you are in the "sophisticated actors" group.

- Know which of your addresses have exposed public keys.
- Bunker mode is available: keep funds in addresses that have never signed. Rotate to a fresh address on every spend.
- Treat public keys as sensitive, like private keys.
- Specialist setups can lock you out. That risk is real and may be bigger than the cryptographic one.
- Biggest targets get hit first if an attack is expensive. That is you.

## Exchanges and custodians

*Full detail: [custody](custody.md).*

**Now: preparing (EF). Now: move (Drake).**

- Map which keys are exposed and long-lived.
- Drake: get funds off addresses with known public keys "within weeks, e.g. 8-12 weeks." He named Binance's two exposed BTC addresses holding "hundreds of billions."
- Cold storage: rotate to a fresh address with every spend.
- Check where custody systems encrypt data with quantum-breakable algorithms. "Harvest now, decrypt later" applies to your internal systems even though it doesn't apply to onchain funds.
- Hot wallets rank just after user accounts in the EF's priority order.
- Plan to support deposits from and withdrawals to frame-transaction accounts after Hegotá.
- Don't assume a depositing account is controlled by one ECDSA key.

## Wallet teams

*Full detail: [wallets](wallets.md).*

**Now: building.** Vitalik says most of the transition happens here.

- Prototype account migration on Frames "so users can move without a flag day."
- The target is one standard leanSPHINCS smart-contract wallet, formally verified, with normal features. Work is underway.
- Retiring the old key must close both the transaction path and the contract path.
- leanSPHINCS keys cap at 2^30 signatures. High-volume signers must count and rotate.
- If you support stateful schemes, design recovery and backup first (EIP-8310).
- Multisigs: every signer gets replaced with a PQ signer. Vitalik plans this for his own multisig.
- **Safe** says a Safe can keep its address and setup and add a mandatory PQ key, because owners can be verifier contracts (EIP-1271). A plain EOA today can only migrate by moving everything.
- Hardware wallets: about 14 seconds per signature on a Ledger Nano S+.
- Join the transaction-signature breakout calls ([forkcast](https://forkcast.org/calls/pqts/)).
- Integration starts in earnest once leanSPHINCS parameters are frozen.

## Validators

**Solo stakers — now: nothing live. Watch.**

- Hegotá (if EIP-8483 gets in): register a leanXMSS key next to your BLS key, via your execution withdrawal address.
- I\*: switch to signing with it. **Validators with no registered PQ key get exited at the fork.**
- Keys are stateful: "one key must never sign from two machines."
- You register with your **withdrawal address**, not your validator key (PQ-CL #1).
- The EIP-8483 text (Dec 10) says only 0x02 (compounding) validators can register. A 0x01 validator converts first; a 0x00 validator sets a withdrawal address first. This was argued on the calls. See [calls](calls.md).
- Miss registration and you are exited at the fork. Funds come back after about 72 days.
- **Still on 0x00 credentials at the switch fork: funds are locked** (EIP-8530 draft). BLS-signed credential changes stop working then. Fix it before.
- Use one leanXMSS key per validator per network. Signing the registration proof twice with one key weakens it (EIP-8483).
- If pq-orbit ships: small validators attest rarely, with rewards and penalties scaled up. More variance, same expected return.
- Bandwidth and hardware needs go up. Numbers not final.

**Pools and operators — now: preparing.**

- Key generation, registration and rotation at scale.
- Failover changes. Two machines with a copy of one key can burn it.
- Distributed validators (DVT) still work: Obol has a 3-of-4 leanXMSS test running. Key generation is the cost, about 347 GB of traffic per operator for a 3-year key.
- pq-orbit raises MaxEB to 8,192 ETH and rewards consolidation. Validators that pre-register the same PQ key get merged at the fork and skip the churn queue.
- LSTs and custodians have open questions on pre-registration logistics. The operator often doesn't control the withdrawal address that has to register the key.
- Consolidating now helps the whole network get there faster.
- Key registration may open before the fork.

## App and contract devs

**Now: audit.**

- Find every place you verify a signature: `ecrecover`, permits, custom verifiers.
- "Don't assume an account is controlled by a single ECDSA key." `tx.origin` and EOA assumptions get weaker again.
- **Check for hardcoded gas on `ecrecover` calls and for non-upgradeable multisigs.** About 1,000 multisigs could lock funds if a signer migrates (PQ-EL #1). Analysis: [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis).
- **Glamsterdam comes first and also breaks things.** EIP-8037 breaks contracts with hardcoded gas amounts. Fix by mid-January.
- A contract that still accepts a migrated account's old ECDSA signature is a hole. A [Dec 6 census](https://ethresear.ch/t/in-place-account-migration-leaves-ecdsa-authority-alive-in-tokens-seaport-and-safe-a-behavioral-census/26358) found 359 of 406 permit tokens do, plus Seaport and Safe 1.3/1.4. Permit2 and USDC don't. EIP-8151 covers `ecRecover` if it ships. Custom verifiers are on you.
- Support contract-signature checks (ERC-1271 style) wherever you take signatures.
- Admin keys and upgrade multisigs rank high in the EF's priority list. Plan their rotation.
- Bigger signatures may cost more gas.

## L2s and bridges

*Full detail: [L2s and bridges](l2s-bridges.md) and [apps on BN254](bn254.md).*

**Now: preparing.**

- Map every place a few keys control large value: sequencer keys, admin keys, security councils, bridge signers.
- Drake: security councils and bridge operators "have a similar duty of care" to custodians. Per-signature key rotation as a stopgap.
- Blobs use KZG, which is exposed. EIP-8479 is the replacement. Until then, calldata is the fallback at higher cost.
- zk-rollups and privacy apps on BN254: treat the curve as broken. Review your defence in depth now. Move to hash-based SNARKs "in due course" and "do not rush" (Drake).
- Coordinate standards with the chains you bridge to.

## Core devs and client teams

**Now: this is the only priority.**

- EF: PQ is "the first priority for everyone at the EF." Drake: "exclusive focus on PQAI is now IMO warranted."
- Anything not on the critical path is being cut: FOCIL, Quick Slots.
- Implement against EthLib and the spec tests.
- Bring real bandwidth and latency numbers to calls.
- Hardening against AI bug-finding is part of the job, not an extra.
- Two consensus designs run in parallel (PQ Gasper, PQ decoupled) plus pq-orbit.
- Long-term: move SSZ merkleization from SHA-256 to Keccak-256.

## Other chains, for comparison (Dec 3)

*Full detail: [other chains](other-chains.md).*

| Chain | Plan |
|---|---|
| Solana | PQ on mainnet by end of Q1 2027, PQ consensus by end of 2027 |
| Starknet | Proposed its own quantum-resistant settlement "vault", Q1 2027, pending vote |
| Avalanche | Says no consensus redesign needed |
| BNB Chain | BEP-713, four phases, no mainnet date |
| Zcash | Hash-based signature proposal, possibly before year-end |
| Polygon | PQ verification on devnet, roadmap early 2027 |
| Bitcoin | Proposal to allow hash-based (SHRINCS) signatures. ~5% of supply is dormant and exposed. |
