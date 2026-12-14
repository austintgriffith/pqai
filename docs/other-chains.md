# Other chains

*As of 2026-12-10. Public sources only. Re-checked against each chain's own pages on Dec 10; rows marked (secondary) still rest on a tracker or news. Best live source: [pqtracker.xyz](https://pqtracker.xyz/).*

**Short version:** Ethereum and Bitcoin are going hash-only. Almost everyone else picked lattices (ML-DSA or Falcon). Several smaller chains already have opt-in PQ accounts live. None of the big ones has moved its validators.

## Table

| Chain | Scheme | Plan | Status |
|---|---|---|---|
| **Ethereum** | leanSPHINCS accounts, leanXMSS validators. Hash-based only. | Hegotá 2027, then Izar | Devnets |
| **Bitcoin** | SHRINCS (hash-based) proposed. Lattices rejected for now. | Draft BIPs with code by end of January 2027. No activation plan. | Proposed. Nothing decided. |
| **Solana** | Three recovery keys at once (Falcon-512, ML-DSA-44, SLH-DSA-128s). Hash-based for validators. | Recovery keys on mainnet by Mar 31, 2027. Validators by end of 2027. | Announced. A v1 key-registry spec is public ([repo](https://github.com/solana-program/pq-key-registry), Dec 7). No formal proposal yet. |
| Sui | ML-DSA-65 | Accounts live on mainnet (Dec 9 per tracker), same address. No consensus date. | Live, opt-in ([Sui docs](https://docs.sui.io/develop/transactions/transaction-auth/post-quantum-signatures)) |
| NEAR | ML-DSA-65 | Accounts live since Jul 2026. Consensus by end of 2027. | Live for accounts ([NEAR](https://near.org/blog/near-quantum-safe-roadmap)) |
| Algorand | Falcon-1024 | Accounts live Aug 2026 (1,800 accounts by Sep 7). Consensus is research. | Live for accounts |
| Aptos | SLH-DSA-128s, 7,856-byte signatures | Accepted (AIP-137). Testnet since Dec 9 (secondary). Mainnet needs governance to turn it on. | Testnet |
| Tron | Falcon-512 and ML-DSA-44 | Testnet since Jul 2026. Target Q1 2027. | Testnet |
| BNB Chain | ML-DSA-44 and SLH-DSA precompiles | Roadmap Dec 3. Testnet in 4–8 weeks. | Proposed |
| Hedera | ML-DSA-87 | Roadmap Dec 10. Testnet by end of Q1 2027. Falcon "may also be added later, once it is standardized". | Roadmap ([Hedera](https://hedera.com/blog/roadmap-to-post-quantum-cryptography-on-hedera/)) |
| XRPL | Not chosen. ML-DSA-44, UOV and Falcon all tested. | Ripple's CEO said 2027, not 2028, on Dec 3 (secondary). Ripple's own roadmap post still says 2028. | Experimental ([XRPL Foundation](https://pages.xrpl.foundation/quantum-migration/)) |
| Cardano | ML-DSA and SLH-DSA verification proposed (CIP-0206) | Roadmap talk Dec 3. No deadline (secondary). | Proposed |
| Polkadot | Hybrid with Falcon (draft) | No vote. | Draft |
| Avalanche | ML-DSA and SLH-DSA precompiles. Working ML-DSA proof of concept Dec 7. | No dates. | Proof of concept ([Avalanche](https://www.avalanche.com/about/blog/avalanche-publishes-working-proof-of-concept-post-quantum-signature-verification)) |
| Zcash | Hash-based ("Bonsai") for transparent addresses | "Within weeks" (secondary). Fully PQ shielded pool end of 2027 (secondary). | Proposed |
| Monero | Sketch uses SPHINCS+ and STARKs. Nothing adopted. | Three-stage plan Dec 5. No dates. | Research |
| QRL | XMSS since 2018; ML-DSA for its 2.0 | 2.0 on testnet. | PQ from the start |

Sources for each row: [pqtracker](https://pqtracker.xyz/) (Dec 10), [The Block's Dec 3 roundup](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707), [Solana Compass](https://solanacompass.com/news/solana-targets-post-quantum-asset-security-on-mainnet-by-march-31-2027), [algorand.co](https://algorand.co/blog/how-algorand-uses-post-quantum-signatures), [Hedera](https://x.com/hedera/status/2131021827510071299).

## Bitcoin

- **Exposed coins:** about 6.9M BTC, 34% of supply, as of Dec 6 ([21Shares, Dec 9](https://www.21shares.com/en-eu/insights/bitcoin-outlook-december-2026)). About 1.7M of that sits in old pay-to-public-key outputs, Satoshi's among them (tracker).
- **BIP-360** (Draft): a new output type with no exposed key. It contains no PQ signature and no activation plan.
- **BIP-361** (Draft, Lopp and others): about three years after activation, stop sends to vulnerable address types. At five years, old-key spends are blocked unless they go through a rescue that proves you hold the wallet's parent key. Needs a PQ signature BIP that doesn't exist yet.
- **Dec 7 design** ([Delving Bitcoin](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338), proposed, by Poinsot, Wuille, Corallo, Nick and others): hash-based SHRINCS signatures, 548 bytes if the wallet keeps state, up to 5,777 if not. Lattices rejected for "the recent breakthrough in lattice-based cryptography" and "relative youth". On freezing or burning old coins: "We do not take a stance as a group".
- **Lopp, Dec 7** (opinion, [Unchained](https://unchainedcrypto.com/bitcoin-will-likely-let-attackers-take-exposed-coins-stacks-muneeb-ali-says/)): "I really don't think that elliptic curves are gonna be broken anytime in the next few years." He is an author of BIP-361.
- CryptoQuant (as reported by The Block): the upgrade could take all of 2027 or longer.

**Against Ethereum (my reading):** Bitcoin has no smart accounts, so every holder must move coins to a new output type by hand, and there is no agreed way to turn off old keys. Ethereum can schedule a fork and let accounts keep their address.

## Solana

- An ordinary address *is* the public key, so those accounts are exposed from creation (tracker).
- The bet is the opposite of Ethereum's: "nobody knows what exact signatures may be secure", so users register recovery keys under three schemes at once.
- The Winternitz Vault (opt-in, live since Jan 2025) is an app, not a protocol fix. Its library's first releases "must not be used" (README note, Nov 14).

## Hash-based against lattice

| Scheme | Family | Public key | Signature | Used by |
|---|---|---|---|---|
| ECDSA / Ed25519 | elliptic curve | 32–33 | 64–65 | today |
| Falcon-512 | lattice | 897 | 666 | Tron, Solana option |
| ML-DSA-44 | lattice | 1,312 | 2,420 | Tron, BNB, Solana option |
| ML-DSA-65 | lattice | ~1,900 | ~3,300 | Sui, NEAR |
| SLH-DSA-128s | hash | 32 | 7,856 | Aptos, BNB, Solana option |
| SHRINCS | hash | 48 | 548 to 5,777 | Bitcoin proposal |
| Bonsai | hash | not checked | 7,812 | Zcash |
| leanSPHINCS | hash | 40 | 6,772 (repo, Dec 14; EIP-8141 still 5,646) | Ethereum |

- Lattice signatures are smaller but the keys are big, and the maths is newer.
- Hash-based needs only a hash function to be safe. It wins when the key travels with every signature and when signatures are folded into one proof, which is Ethereum's plan. ([ethresear.ch, Sep 15](https://ethresear.ch/t/post-quantum-lattice-or-hash-based-one-question-two-right-answers/26003): "the broader internet is converging on lattices, Ethereum on hashes. Neither side is confused.")
- Without a precompile, a lattice check in a contract costs about 1.2M gas (ML-DSA-44) to about 4.7M (Falcon-512); ZKNox lists 3.8M for Falcon.
- Anthropic's Nov 30 lattice paper is cited by Bitcoin developers as a reason against lattices. Reviewers put that attack far beyond practical.

## Standards and governments

- **NIST:** ML-KEM, ML-DSA and SLH-DSA are final (Aug 2024). Falcon's standard is not. Elliptic-curve signatures are deprecated in 2030 and disallowed in 2035 ([IR 8547](https://csrc.nist.gov/pubs/ir/8547/final), final Oct 27, 2026).
- **NSA:** told national-security system owners on Dec 2 to "immediately accelerate". Does not mention blockchains.
- **IOSCO, Nov 19:** the only regulator paper on blockchains and quantum that I found. Names Ethereum, Solana and Tron. No binding rules. (From news coverage; the PDF would not load.) ([PDF](https://www.iosco.org/library/pubdocs/pdf/IOSCOPD833.pdf))
- **SEC, BIS, FSB, ECB:** nothing found.
- **Industry pledge, Dec 9:** 83 firms will publish roadmaps and build on NIST standards "as applicable". **leanSPHINCS is not a NIST standard.**
