# Other chains

*As of 2026-12-10. Public sources only. Much of this is from news coverage and trackers, not each chain's own pages. Best live source: [pqtracker.xyz](https://pqtracker.xyz/).*

**Short version:** Ethereum and Bitcoin are going hash-only. Almost everyone else picked lattices (ML-DSA or Falcon). Several smaller chains already have opt-in PQ accounts live. None of the big ones has moved its validators.

## Table

| Chain | Scheme | Plan | Status |
|---|---|---|---|
| **Ethereum** | leanSPHINCS accounts, leanXMSS validators. Hash-based only. | Hegotá 2027, then Izar | Devnets |
| **Bitcoin** | SHRINCS (hash-based) proposed. Lattices rejected for now. | Draft BIPs with code by end of January 2027. No activation plan. | Proposed. Nothing decided. |
| **Solana** | Three recovery keys at once (Falcon, ML-DSA, SLH-DSA). Hash-based for validators. | Recovery keys on mainnet by Mar 31, 2027. Validators by end of 2027. | Announced. No spec yet. |
| Sui | ML-DSA-65 | Accounts live Dec 9, same address. Consensus Feb 2027. | Live, opt-in (secondary) |
| NEAR | ML-DSA-65 | Accounts live since Jul 2026. Consensus late 2027. | Live for accounts (secondary) |
| Algorand | Falcon-1024 | Accounts live Aug 2026 (about 1,800 accounts). Consensus is research. | Live for accounts |
| Aptos | SLH-DSA-128s, 7,856-byte signatures | Accepted. Public testnet Dec 10. Mainnet needs a vote. | Testnet |
| Tron | Falcon-512 and ML-DSA-44 | Testnet since Jul 2026. Target Q1 2027. | Testnet |
| BNB Chain | ML-DSA-44 and SLH-DSA precompiles | Roadmap Dec 3. Testnet in 4–8 weeks. | Proposed |
| Hedera | ML-DSA-87 | Roadmap Dec 10. Testnet keys by end of Q1 2027. Dropped Falcon because its standard isn't final. | Roadmap |
| XRPL | ML-DSA-44 leading | Target moved from 2028 to 2027 on Dec 3. | Experimental |
| Cardano | ML-DSA and SLH-DSA discussed | 50-page draft Dec 3. No deadline. | Draft |
| Polkadot | Hybrid with Falcon (draft) | No vote. | Draft |
| Avalanche | Not named | No dates. | Research |
| Zcash | SPHINCS-style for transparent addresses | "Within weeks". Fully PQ shielded pool end of 2027. | Devnet |
| Monero | None chosen | Three-stage plan Dec 5. No dates. | Research |
| QRL | XMSS since 2018; ML-DSA for its 2.0 | 2.0 on testnet. | PQ from the start |

Sources for each row: [pqtracker](https://pqtracker.xyz/) (Dec 10), [The Block's Dec 3 roundup](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707), [Solana Compass](https://solanacompass.com/news/solana-targets-post-quantum-asset-security-on-mainnet-by-march-31-2027), [algorand.co](https://algorand.co/blog/how-algorand-uses-post-quantum-signatures), [Hedera](https://x.com/hedera/status/2131021827510071299). Trackers disagree on Cosmos and on Sui's scheme.

## Bitcoin

- **Exposed coins:** about 6.9M BTC, 34% of supply. About 5.0M from address reuse, 1.7M in old pay-to-public-key outputs (about 1.0–1.1M of those are Satoshi's). Most studies reuse one dataset. ([21Shares, Dec 6](https://www.21shares.com/en-eu/insights/bitcoin-outlook-december-2026))
- **BIP-360** (Draft): a new output type with no exposed key. It contains no PQ signature and no activation plan.
- **BIP-361** (Draft, Lopp and others): three years after activation, stop sends to vulnerable address types; two years later, restrict old spends; later, recover with a proof of your seed phrase. Needs a PQ signature BIP that doesn't exist yet.
- **Dec 7 design** ([Delving Bitcoin](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338), proposed, by Poinsot, Wuille, Corallo, Nick and others): hash-based SHRINCS signatures, 548 bytes if the wallet keeps state, up to 5,777 if not. Lattices rejected for "the recent breakthrough in lattice-based cryptography" and "relative youth". On freezing old coins: "we do not take a stance as a group."
- **Lopp, Dec 9** (opinion): "I really don't think that elliptic curves are gonna be broken anytime in the next few years." He still prefers a freeze to theft.
- CryptoQuant: the upgrade "could take all of 2027 or longer".

**Against Ethereum (my reading):** Bitcoin has no smart accounts, so every holder must move coins to a new output type by hand, and there is no agreed way to turn off old keys. Ethereum can schedule a fork and let accounts keep their address.

## Solana

- Every address *is* the public key, so every account is exposed from creation.
- The bet is the opposite of Ethereum's: "nobody knows what exact signatures may be secure", so users register recovery keys under three schemes at once.
- The Winternitz Vault (opt-in, live since Jan 2025) is an app, not a protocol fix. A flaw in its library's first version was reported in December.

## Hash-based against lattice

| Scheme | Family | Public key | Signature | Used by |
|---|---|---|---|---|
| ECDSA / Ed25519 | elliptic curve | 32–33 | 64–65 | today |
| Falcon-512 | lattice | 897 | 666 | Tron, Solana option |
| ML-DSA-44 | lattice | 1,312 | 2,420 | XRPL, BNB, Solana option |
| ML-DSA-65 | lattice | ~1,900 | ~3,300 | Sui, NEAR |
| SLH-DSA-128s | hash | 32 | 7,856 | Aptos, BNB, Solana option |
| SHRINCS | hash | 48 | 548 to 5,777 | Bitcoin proposal |
| leanSPHINCS | hash | 36 | 5,646 | Ethereum |

- Lattice signatures are smaller but the keys are big, and the maths is newer.
- Hash-based needs only a hash function to be safe. It wins when the key travels with every signature and when signatures are folded into one proof, which is Ethereum's plan. ([ethresear.ch, Sep 15](https://ethresear.ch/t/post-quantum-lattice-or-hash-based-one-question-two-right-answers/26003): "the broader internet is converging on lattices, Ethereum on hashes. Neither side is confused.")
- Without a precompile, a lattice check in a contract costs 1.2M gas (ML-DSA-44) to 4.8M (Falcon-512).
- Anthropic's Nov 30 lattice paper is cited by Bitcoin developers as a reason against lattices. Reviewers put that attack far beyond practical.

## Standards and governments

- **NIST:** ML-KEM, ML-DSA and SLH-DSA are final (Aug 2024). Falcon's standard is not. Elliptic-curve signatures are deprecated in 2030 and disallowed in 2035 (IR 8547, final Oct 27, 2026, secondary).
- **NSA:** told national-security system owners on Dec 2 to "immediately accelerate". New purchases must comply from Jan 1, 2027. Does not mention blockchains.
- **IOSCO, Nov 19:** the only regulator paper on blockchains and quantum. Names Ethereum, Solana and Tron. No binding rules. ([PDF](https://www.iosco.org/library/pubdocs/pdf/IOSCOPD833.pdf))
- **SEC, BIS, FSB, ECB:** nothing found.
- **Industry pledge, Dec 9:** 83 firms will publish roadmaps and use NIST standards "where applicable". **leanSPHINCS is not a NIST standard.**
