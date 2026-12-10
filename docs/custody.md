# Exchanges, custodians and stablecoin issuers

*As of 2026-12-10. Public sources only. "Secondary" means I have news coverage, not the company's own page.*

**Short version:** nobody in this group has announced post-quantum signing on Ethereum. What exists: moving funds to addresses whose public key has never been shown, roadmaps that run to the end of 2027, and one design paper from Circle.

## Exchanges

| Who | What | Status | Source |
|---|---|---|---|
| Coinbase | Move custody to single-use addresses. ETH, USDC and ERC-20s on Ethereum and Base: Jan 6 to Feb 28, 2027. 85% of assets by end of February, all by end of 2027. Staked ETH excluded, no date. | Decided by Coinbase. Secondary. | [CryptoSlate, Dec 10](https://cryptoslate.com/coinbase-plans-to-cut-quantum-risk-for-85-of-the-crypto-it-stores-by-februarys-end/) |
| Coinbase | About 99.9% of custodied assets are under MPC. PQ MPC for "lattice-based and potentially other" schemes is years out. Hash-based is not named. | Proposed, July. Secondary. | [postquantum.com](https://postquantum.com/security-pqc/coinbase-bitcoin-post-quantum-requirements/) |
| Binance | "Consolidating assets in batches into new addresses" whose public keys "have never appeared on-chain." No chain list, no ETH detail, no timeline. $10M+ support program that names the EF. | Decided. Primary. | [Binance, Dec 5](https://www.binance.com/en/support/announcement/detail/b22b2ee7892c40daa7033f7c9298955a) |
| Bybit | Platform migration by end of Q3 2027, cold wallets first. Testing ML-DSA. | Proposed. Secondary. | [Chainwire, Dec 10](https://www.tradingview.com/news/chainwire:732bbc865094b:0-bybit-outlines-initial-post-quantum-security-actions-prioritizing-cold-wallet-protection-and-transparency/) |
| OKX | Will support chain migrations. | Pledge. Secondary. | [exchange.news](https://exchange.news/news/okx-post-quantum-readiness-exchange-wallet-support-pqc-migration-internal-upgrade/) |
| Kraken | Nothing found. | — | — |

**Industry letter, Dec 9:** 83 firms (Coinbase, Kraken's parent, OKX, PayPal, Paxos, Anchorage, BitGo, Fireblocks) pledged to publish roadmaps. No deadlines. Circle, Tether and Binance reported absent. ([The Block](https://www.theblock.co/news/regulation/2026-12-09-coinbase-ripple-81-crypto-firms-commit-post-quantum-security-joint-letter-452800))

## Custodians

| Who | What | Status | Source |
|---|---|---|---|
| Fireblocks | Roadmap "from now through the end of 2027". Now: bunker addresses, an exposure dashboard, automated sweeps. Stage 1 signing: HSMs, a customer-side dealer, "or onchain smart contract multisig". Stage 2: full PQ MPC, no date. Does not mention Ethereum's scheme. | Proposed. Primary. | [Fireblocks, Dec 9](https://www.fireblocks.com/blog/post-quantum-readiness-roadmap) |
| Anchorage | Says PQ algorithms run in its HSMs. Nothing Ethereum-specific. "No evidence of imminent, catastrophic risk." | Statement | [Anchorage](https://www.anchorage.com/press-room/anchorage-digital-outlines-industry-leading-post-quantum-compute-preparedness-strategy) |
| BitGo | Simulated an ML-DSA MPC transaction, May 2026. No Ethereum plan. | Fact. Primary. | [BitGo](https://investors.bitgo.com/news/news-details/2026/BitGo-and-Silence-Laboratories-Complete-First-Post-Quantum-MPC-Transaction-Simulation-by-a-Regulated-Custodian/default.aspx) |
| Ledger | PQ for firmware signing and device channels in 2027. Nothing on transaction signing. | Statement. Secondary. | [Incrypted](https://incrypted.com/en/ledger-revealed-its-plan-to-prepare-wallets-for-quantum-threat-key-updates-scheduled-for-2027/) |
| Copper | Nothing found. | — | — |
| Project Eleven | Claims MPC for hash-based signatures including leanSPHINCS. No paper or audit found. | Vendor claim, unverified | [X, Nov 12](https://x.com/apruden08/status/2120888795927101747) |

## Stablecoin issuers

**Circle is the only one with a design** ([whitepaper](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/PDFs/quantum_paper.pdf), May 2026, proposed, no dates):

- USDC will "operate in a dual mode, supporting both classical and post-quantum signatures", with a switch to turn classical off.
- **At the switch, "assets held in accounts that have not migrated will be frozen for user protection."**
- Cold storage moves to multisig smart contracts. MPC "is prohibitive in the near term."
- If a chain lacks protection, Circle "may need to consider withdrawing support."
- "Ethereum has not approved EIP-8141 yet; we hope that this or a similar solution is eventually adopted."

Gaps others have pointed at (third-party reads of the chain, not Circle statements; they disagree on details): some USDC admin roles are single ordinary keys, and CCTP attestations are ECDSA with no published plan. ([Kate M Grey](https://katemgrey.substack.com/p/how-is-circle-preparing-for-q-day))

| Who | What | Source |
|---|---|---|
| Tether | No USDT plan found. Third-party read: the Ethereum contract is from 2017, not upgradeable, owned by a 3-of-6 multisig of ordinary keys. | [Kate M Grey](https://katemgrey.substack.com/p/how-is-tether-preparing-for-q-day) |
| Paxos / PYUSD | No plan found. Signed the Dec 9 letter. | [QR Index](https://qrindex.org/projects/paypal-usd/) |
| Sky / MakerDAO | Nothing found. DAI can't be changed and accepts old-key permits. | census, below |

## What Ethereum tells them

- **EF** ([pq.ethereum.org/for-you](https://pq.ethereum.org/for-you/), Dec 10): map which keys are exposed and long-lived. List the keys that can upgrade, pause or move funds. Ask your multisig and wallet providers for their plans. Plan around H1 2027. Nothing on MPC, stablecoins or deposit addresses.
- **Justin Drake** (Dec 3, opinion): put cold storage in bunker mode and migrate "within weeks, e.g. 8-12 weeks."
- **Ethereum Institutional** (Dec 8, independent, the most useful guide): "Ask your MPC vendor for a leanSPHINCS plan or a smart-contract multisig alternative." Don't plan around ML-DSA. Sweep deposit addresses into fresh omnibus addresses and never reuse one after it sends. ([post](https://ethereuminstitutional.org/insights/the-post-pqai-shift))
- **Forkcast** ([pqai.json](https://forkcast.org/api/pqai.json), Dec 9) puts custodians, HSM vendors and MPC providers under "Tooling & Infrastructure". Its one goal for them: "Sign, carry and display transactions whose signatures are post-quantum." It notes that a larger key lifetime "costs performance on constrained hardware and in MPC signing", and that PQTS #19 heard of a transaction service whose signature limit is under 5 KB. First thing to test on: hegota-devnet-0.
- **Core dev calls:** no exchange, custodian or issuer has stated a position on any stored call.

## The real problems

1. **MPC can't easily do hash-based signatures.** Most custody runs on MPC. Research presented at NIST says threshold signing of hash-based signatures can't treat the hash as a black box, so it is slow and hard ([NIST MPTS 2026](https://csrc.nist.gov/Presentations/2026/mpts2026-4b4)). The interim answer from both Circle and Fireblocks is a smart-contract multisig or an HSM.
2. **Vendors bet on lattices; Ethereum picked hashes.** BitGo, Bybit, Coinbase's research and Fireblocks' test verifier all centre on ML-DSA.
3. **Moving to fresh addresses is a stopgap.** It does nothing for keys that sign again and again: hot wallets, admin roles, attesters. A key is also visible between broadcast and inclusion ([Google paper](https://arxiv.org/pdf/2612.13694)).
4. **Sweeping deposit addresses gets expensive.** A leanSPHINCS send is about 519K gas ([Ethlabs PQAI-Accounts](https://github.com/ethlabs-org/PQAI-Accounts)). Nobody has published a cost for doing this at exchange scale.
5. **Old permits stay live.** 359 of 406 tokens with `permit` still accept the old key after an account migrates, including DAI, USDS, wstETH and cbBTC. USDC refuses. ([census, Dec 6](https://ethresear.ch/t/in-place-account-migration-leaves-ecdsa-authority-alive-in-tokens-seaport-and-safe-a-behavioral-census/26358))
6. **Token admin keys.** No issuer has published a date for rotating them. USDT is not upgradeable.
7. **Staked ETH.** Coinbase excludes it. Registration needs the withdrawal address, which the operator often doesn't hold.
8. **FIPS.** Keccak-256 and leanSPHINCS are not FIPS-approved, so regulated custodians may not be able to run them on certified HSMs.
9. **Proof of reserves.** Only Binance mentions it. Proving ownership by signing shows the key that the fresh address was hiding (my inference, no source).
