# Resources

Where the good information is. I add to this list every time I find a source worth going back to. "Not read directly" means I only have it through a summary so far.

**Check first for what changed:** [pq.ethereum.org/updates](https://pq.ethereum.org/updates/) and [Forkcast PQAI](https://forkcast.org/pqai/).

## PQAI helper sites

Sites built to follow the transition. Start here.

| Site | Who | Good for | Notes |
|---|---|---|---|
| [pq.ethereum.org](https://pq.ethereum.org/) | EF Post-Quantum team | The official line: plan, per-audience guidance, FAQ, dated updates | Has [llms-full.txt](https://pq.ethereum.org/llms-full.txt), the whole site as text |
| [forkcast.org/pqai](https://forkcast.org/pqai/) | Forkcast | Call outcomes, EIP status, Hegotá scope, client positions | Page is JavaScript-only. My fetch tool gets an empty shell, so I need a browser to read it. Also [/decisions](https://forkcast.org/decisions/), [/calls](https://forkcast.org/calls/), [/upgrade/hegota](https://forkcast.org/upgrade/hegota/) |
| [pqtracker.xyz/chains/ethereum](https://pqtracker.xyz/chains/ethereum/) | @yq_acc (AltResearch) | Best single status page. Per-metric stage (accounts, consensus, old keys, apps, data, bridges, network), exact numbers, 66 primary sources. Marks each update "checked by hand" or not. | Covers 32 chains. Has [updates](https://pqtracker.xyz/updates/), a BN254 page, RSS, and a [markdown export](https://pqtracker.xyz/chains/ethereum.md) |
| [strawmap.org](https://strawmap.org/) | EF Architecture (Justin, Thomas, Toni, Vitalik) | The fork-by-fork map everything else cites | The content is a Google Drawing. Text fetch misses it. "Not a prediction." |
| [eip8141.io/pq-roadmap](https://eip8141.io/pq-roadmap) | Frames tracking site | Frame transactions and every companion EIP, with status | Skeptical tone: "necessary but not sufficient" |
| [eth.risqlist.org](https://eth.risqlist.org) | Project Eleven | List of exposed addresses and balances. Drake pointed to it. | Counts 88.2M ETH (72%) at risk. Broad definition, see [threat](docs/threat.md). Also btc.risqlist.org |
| [eth2030.com](https://eth2030.com) | AltResearch | Experimental Go client that implements the strawmap. Shows what is actually built per fork. | Research software |
| [defillama.com/quantum-readiness](https://defillama.com/quantum-readiness) | DefiLlama | Chain-by-chain comparison | Blocked my fetch (403). Not read. |
| [LambdaClass blog series](https://blog.lambdaclass.com/making-ethereum-ready-for-pqai-day/) | LambdaClass (client team) | Clearest engineering write-up. Four parts. "Protocol readiness vs participant readiness." | Nov 2026, so pre-dates the December rush |

Smaller trackers, not checked closely: [cryptoquantum.info](https://cryptoquantum.info/chain/eth), [balance0014 post-quantum-blockchains](https://balance0014.github.io/post-quantum-blockchains/chains/ethereum/), [Datawallet roadmap explainer](https://www.datawallet.com/crypto/ethereum-quantum-roadmap).

## Code

- [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs) — the account signature scheme, with Lean 4 proof and EVM verifier
- [leanEthereum/leanVM](https://github.com/leanEthereum/leanVM) — the aggregation zkVM
- [leanEthereum/leanSig](https://github.com/leanEthereum/leanSig) — leanXMSS in Rust
- [ethereum/EthLib](https://github.com/ethereum/EthLib) — formal spec in Lean 4
- [lambdaclass/ethrex](https://github.com/lambdaclass/ethrex), [lambdaclass/ethlambda](https://github.com/lambdaclass/ethlambda) — client implementations

## Primary — the people making the decisions

- pq.ethereum.org pages: [Plan](https://pq.ethereum.org/plan/) · [For you](https://pq.ethereum.org/for-you/) · [FAQ](https://pq.ethereum.org/faq/) · [Transition](https://pq.ethereum.org/transition/) · [Updates](https://pq.ethereum.org/updates/)
- [Ethlabs: pqai27](https://ethlabs.org/writings/pqai27.html) — Nov 11, 2026. Where the term comes from.
- [Ethlabs: pq-orbit](https://ethlabs.org/writings/pq-orbit.html) — Dec 10, 2026. PQ consensus without aggregation.
- [Ethlabs: Ethereum Accounts Can Be PQAI Today](https://ethlabs.org/writings/pqai-accounts-today.html) — Dec 6, 2026. Bunker mode.
- [Vitalik on the wallet-level transition](https://x.com/VitalikButerin/status/2128671226604495203) — Dec 2026. Not read directly.
- [Vitalik's quantum resistance roadmap](https://x.com/VitalikButerin/status/2027075026378543132) — early 2026. Not read directly.
- [Lean Consensus: 2026 Plan](https://hackmd.io/@tcoratger/ryS1ElrWbx) — Thomas Coratger. Not read directly.
- [Vitalik on leanSPHINCS, leanSTARK, leanPCS](https://x.com/VitalikButerin/status/2122233780371083553) — Nov 16, 2026. Not read directly.
- [Vitalik: hard fork to save funds in a quantum emergency](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901) — March 2024. Not read directly.

## Trackers — status of EIPs and calls

- [ethereum.org Glamsterdam](https://ethereum.org/roadmap/glamsterdam/)

## News — secondary, check against primary

- [The Block, Dec 3 — chains advance PQ roadmaps](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707) — has the Drake quotes
- [Crypto Briefing, Dec 3 — Vitalik on wallets](https://cryptobriefing.com/ethereum-pqai-eip-8141-leansphincs-wallet/)
- [Unchained — NYT report on elliptic curves](https://unchainedcrypto.com/anthropic-and-openais-encryption-finding-involves-elliptic-curves-new-york-times-reports/)
- [Digital Today, Dec 10 — attack cost estimate](https://www.digitaltoday.co.kr/en/view/137690/anthropic-ai-may-break-ecc-without-quantum-computers-attack-cost-seen-at-billions-of-dollars)
- [The Block, Nov 27 — Glamsterdam on Hoodi Dec 15](https://www.theblock.co/news/ecosystems/2026-11-27-ethereum-devs-schedule-glamsterdam-upgrade-hoodi-447051)
- [Blockchain Reporter — Q1 2027, execution only](https://blockchainreporter.net/ethereum-quantum-target-q1-2027-execution-only/)
- [Etherworld — ACDE #245](https://etherworld.co/ethereum-protocol-update-acde-245/)
