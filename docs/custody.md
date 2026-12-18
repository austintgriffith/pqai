# Exchanges, custodians and stablecoin issuers

*As of 2026-12-10. Public sources only. Re-checked against the original pages on Dec 10. "Secondary" means I have news coverage, not the company's own page.*

**Short version:** nobody in this group has announced post-quantum signing on Ethereum. What exists: moving funds to addresses whose public key has never been shown, roadmaps that run to the end of 2027, and one design paper from Circle.

## Exchanges

| Who | What | Status | Source |
|---|---|---|---|
| Coinbase | Move custody to addresses whose key stays hidden until they spend. ETH, USDC and ERC-20s on Ethereum, Base, XRP, Avalanche, Polygon and Arbitrum: Jan 6 to Feb 28, 2027. "85% of all assets by February 28". Then "as close to 100% as possible by the end of 2027", depending on institutional clients opting out and on protocol readiness. Staked assets: "tracking per protocol roadmap", no date. | Decided by Coinbase. Primary. | [Coinbase on X, Dec 10](https://x.com/coinbase/status/2131021776398274745) |
| Coinbase | About 99.9% of custodied assets are under MPC. Full MPC for lattice-based schemes is two to three more years of research. Coinbase's own July post would not load for me, so I can't say whether it names hash-based schemes. | Proposed, July. Secondary. | [postquantum.com](https://postquantum.com/security-pqc/coinbase-bitcoin-post-quantum-requirements/) |
| Binance | "Consolidating assets in batches into new addresses" whose public keys "have never appeared on-chain." No chain list, no ETH detail, no timeline. $10M+ support program that names the EF. | Decided. Primary. | [Binance, Dec 5](https://www.binance.com/en/support/announcement/detail/b22b2ee7892c40daa7033f7c9298955a) |
| Bybit | Platform migration by end of Q3 2027. Cold wallet protection is a "core security priority". Has done ML-DSA interoperability tests. | Proposed. Primary (press release). | [Chainwire, Dec 10](https://chainwire.org/2026/12/10/bybit-outlines-initial-post-quantum-security-actions-prioritizing-cold-wallet-protection-and-transparency/) |
| OKX | "Ready to work with all blockchain ecosystems to support their migration". | Pledge. Primary. | [OKX on X, Dec 3](https://x.com/okx/status/2128482595793228191) |
| Kraken | Nothing found. | — | — |

**Industry letter, Dec 9:** 83 organizations (among them Coinbase, Payward (Kraken), OKX, PayPal, Paxos, Anchorage, BitGo, Fireblocks) pledged to publish roadmaps. No deadlines, no scheme named. Circle, Tether and Binance are not on the signature list (my read of it). ([letter](https://theblockchainassociation.org/posts/digital-asset-organizations-commit-to-post-quantum-security-in-joint-industry-letter), [signatures PDF](https://theblockchainassociation.org/api/media/file/Post-Quantum-Joint-Industry-Letter))

## Custodians

| Who | What | Status | Source |
|---|---|---|---|
| Fireblocks | Roadmap "from now through the end of 2027". Shipping now: an exposure dashboard and manual or automated sweeps into fresh addresses. Stage 1 signing: HSMs, a customer-side dealer, "or onchain smart contract multisig". Stage 2: full PQ MPC, no date. Does not mention Ethereum's scheme. | Proposed. Primary. | [Fireblocks, Dec 9](https://www.fireblocks.com/blog/post-quantum-readiness-roadmap) |
| Anchorage | Says it runs PQ algorithms in its HSMs in production. Nothing Ethereum-specific. On X, Dec 3: "we see no evidence of imminent, catastrophic risk to the cryptographic systems in use." | Statement. Primary. | [Anchorage](https://www.anchorage.com/press-room/anchorage-digital-outlines-industry-leading-post-quantum-compute-preparedness-strategy), [X](https://x.com/Anchorage/status/2128507591651152366) |
| BitGo | Simulated an ML-DSA MPC transaction, May 2026. No Ethereum plan. | Fact. Primary. | [BitGo](https://investors.bitgo.com/news/news-details/2026/BitGo-and-Silence-Laboratories-Complete-First-Post-Quantum-MPC-Transaction-Simulation-by-a-Regulated-Custodian/default.aspx) |
| Ledger | 2027: a new chip with PQ accelerators, a hybrid PQ channel between devices and Ledger's servers, a hardened SDK. Firmware-update signing will move to PQ, no date. ML-DSA signing is in the SDK as experimental. Will "recommend hybrid schemes to the blockchains we support". No leanSPHINCS. | Statement. Primary. | [Ledger, Dec 3](https://www.ledger.com/blog-preparing-post-quantum-cryptography) |
| Copper | Nothing found. | — | — |
| Project Eleven | Claims MPC for hash-based signatures including leanSPHINCS. No paper or audit found. | Vendor claim, unverified | [X, Nov 12](https://x.com/apruden08/status/2120888795927101747) |

## Stablecoin issuers

**Circle wants NIST schemes.** At the [community call](calls.md), Dec 15, Mira Belenkiy said ML-DSA or SLH-DSA with the standard hash functions are "pretty much required for us" for the next 3 to 5 years. Ansgar's answer: the L1 will not ship acceleration for ML-DSA, on purpose; contract verifiers remain possible. An EIP draft for SLH-DSA verifiers in proof frames was opened the next day ([EIPs #12945](https://github.com/ethereum/EIPs/pull/12945), open).

**Update Dec 17 (ACDE #251):** Circle (Mira Belenkiy) repeated the ask to core devs and named ML-DSA-65. The reason given: an HSM takes three to five years to support a new scheme such as leanSPHINCS. Built-in SLH-DSA, ML-DSA and P-384/521 verifiers were left as proposed, default out, with a final round on Dec 29. If none ships, Circle asked for an audited SLH-DSA contract verifier; the chair said the protocol side would supply at least that. From my own transcript of the [recording](https://youtube.com/watch?v=5zvvIdZe5fw); see [scope](hegota-scope.md).

**Circle is the only one with a design** ([whitepaper](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/PDFs/quantum_paper.pdf), May 2026, proposed, no dates):

- USDC will "operate in a dual mode, supporting both classical and post-quantum signatures", with a switch to turn classical off.
- **At the switch, "assets held in accounts that have not migrated will be frozen for user protection."**
- Cold storage moves to multisig smart contracts. MPC "is prohibitive in the near term."
- If a chain lacks protection, Circle "may need to consider withdrawing support or pausing certain contract functionality."
- "Ethereum has not approved EIP-8141 yet; we hope that this or a similar solution is eventually adopted into the EVM."

Gaps one outside writer has pointed at (a third-party read of the chain, not a Circle statement): some USDC admin roles are single ordinary keys, and CCTP attestations are ECDSA with no published plan. ([Kate M Grey](https://katemgrey.substack.com/p/how-is-circle-preparing-for-q-day))

| Who | What | Source |
|---|---|---|
| Tether | No USDT plan found. Third-party read: the Ethereum contract is from 2017, not upgradeable, owned by a 3-of-6 multisig of ordinary keys. | [Kate M Grey](https://katemgrey.substack.com/p/how-is-tether-preparing-for-q-day) |
| Paxos / PYUSD | No plan found. Paxos and PayPal both signed the Dec 9 letter. | [QR Index](https://qrindex.org/projects/paypal-usd/), letter PDF |
| Sky / MakerDAO | Nothing found. DAI can't be changed and accepts old-key permits. | census, below |

## What Ethereum tells them

- **EF** ([pq.ethereum.org/for-you](https://pq.ethereum.org/for-you/), Dec 11): "Map which of your keys are exposed and long-lived." "Plan around the H1 2027 target, not a fork date." Its section for protocol admins adds: list the keys that can upgrade, pause or move funds, and ask your multisig and wallet providers for their plans. Nothing on MPC, stablecoins or deposit addresses.
- **Justin Drake** (Dec 3, opinion): put cold storage in bunker mode and migrate "within weeks, e.g. 8-12 weeks."
- **Ethereum Institutional** (Dec 8, independent, the most useful guide): "Ask your MPC vendor for a leanSPHINCS plan or a smart-contract multisig alternative." Don't plan around ML-DSA. If you rotate deposit addresses, sweep them into fresh omnibus addresses and never reuse one after it sends. ([post](https://ethereuminstitutional.org/insights/the-post-pqai-shift))
- **Forkcast** ([pqai.json](https://forkcast.org/api/pqai.json), Dec 9) puts custodians, HSM vendors and MPC providers under "Tooling & Infrastructure". Its one goal for them: "Sign, carry and display transactions whose signatures are post-quantum." It notes that a larger key lifetime "costs performance on constrained hardware and in MPC signing", and that PQTS #19 heard of a transaction service whose signature limit is under 5 KB. First thing to test on: hegota-devnet-0.
- **Derek Chiang, Ethlabs** (Dec 18, [post](../sources/tweets/2026-12-18-decentrek-default-account-custodians.md)): the default account agreed in Berlin lets an account with no contract code sign with leanSPHINCS. He says custodians avoid smart contract wallets for four reasons: hack record, a bigger stack, a different contract per chain, and regulators' risk models built around keys. The default account keeps "keys only" custody. Two gaps he names: the same address on chains without frames (a wrapper is being built), and nothing yet on which account MetaMask will use. It does not fix problem 1 below: the key itself is still hash-based, so MPC signing stays hard.
- **Core dev calls:** no exchange, custodian or issuer has stated a position on any stored call.

## The real problems

1. **MPC can't easily do hash-based signatures.** Most custody runs on MPC. Research presented at NIST says threshold signing of hash-based signatures can't treat the hash as a black box, so it is slow and hard ([NIST MPTS 2026](https://csrc.nist.gov/Presentations/2026/mpts2026-4b4)). The interim answer from both Circle and Fireblocks is a smart-contract multisig or an HSM.
2. **Vendors bet on lattices; Ethereum picked hashes.** BitGo and Bybit tested ML-DSA. Coinbase's research is on lattice schemes. Ledger expects ML-DSA.
3. **Moving to fresh addresses is a stopgap.** It does nothing for keys that sign again and again: hot wallets, admin roles, attesters. A key is also visible between broadcast and inclusion ([Google paper](https://arxiv.org/pdf/2612.13694)).
4. **Sweeping deposit addresses gets expensive.** A leanSPHINCS send is about 519K gas as a frame transaction, 339K through ERC-4337 today ([Ethlabs PQAI-Accounts](https://github.com/ethlabs-org/PQAI-Accounts)). Nobody has published a cost for doing this at exchange scale.
5. **Old permits stay live.** 359 of 406 tokens with `permit` still accept the old key after an account migrates, including DAI, USDS, wstETH and cbBTC. USDC refuses. ([census, Dec 6](https://ethresear.ch/t/in-place-account-migration-leaves-ecdsa-authority-alive-in-tokens-seaport-and-safe-a-behavioral-census/26358))
6. **Token admin keys.** No issuer has published a date for rotating them. USDT is not upgradeable.
7. **Staked ETH.** Coinbase gives it no date. Registration needs the withdrawal address ([EIP-8483](tech.md#validators-registering-and-switching)), which the operator often doesn't hold.
8. **FIPS.** Keccak-256 and leanSPHINCS are not FIPS-approved, so regulated custodians may not be able to run them on certified HSMs (my inference, no source).
9. **Proof of reserves.** Of the pages above, only Binance mentions it. Proving ownership by signing shows the key that the fresh address was hiding (my inference, no source).
