# Resources

Where the good information is. I add to this list every time I find a source worth going back to. "Not read directly" means I only have it through a summary so far.

**Check first for what changed:** [pq.ethereum.org/updates](https://pq.ethereum.org/updates/) and [Forkcast PQAI](https://forkcast.org/pqai/).

## PQAI helper sites

Sites built to follow the transition. Start here.

| Site | Who | Good for | Notes |
|---|---|---|---|
| [pq.ethereum.org](https://pq.ethereum.org/) | EF Post-Quantum team | The official line: plan, per-audience guidance, FAQ, dated updates | Has [llms-full.txt](https://pq.ethereum.org/llms-full.txt), the whole site as text |
| [forkcast.org/pqai](https://forkcast.org/pqai/) | Forkcast, kept up with the EF Access Layer team | The nitty gritty: what is decided vs open, each tied to the call it came from. Views for wallet devs, app devs, L2s, stakers, tooling. | JavaScript-only, so I read it through Austin's browser. Also [/calls](https://forkcast.org/calls/) (e.g. [ACDT #106](https://forkcast.org/calls/acdt/106/)), [/decisions](https://forkcast.org/decisions/), [/upgrade/hegota](https://forkcast.org/upgrade/hegota/) |
| [pqtracker.xyz/chains/ethereum](https://pqtracker.xyz/chains/ethereum/) | @yq_acc (AltResearch) | Best single status page. Per-metric stage (accounts, consensus, old keys, apps, data, bridges, network), exact numbers, 66 primary sources. Marks each update "checked by hand" or not. | Covers 32 chains. Has [updates](https://pqtracker.xyz/updates/), a BN254 page, RSS, and a [markdown export](https://pqtracker.xyz/chains/ethereum.md) |
| [strawmap.org](https://strawmap.org/) | EF Architecture (Justin, Thomas, Toni, Vitalik) | The fork-by-fork map everything else cites | The content is a Google Drawing. Text fetch misses it. "Not a prediction." |
| [eip8141.io/pq-roadmap](https://eip8141.io/pq-roadmap) | Frames tracking site | Frame transactions and every companion EIP, with status | Skeptical tone: "necessary but not sufficient" |
| [eth.risqlist.org](https://eth.risqlist.org) | Project Eleven | List of exposed addresses and balances. Drake pointed to it. | Counts 88.2M ETH (72%) at risk. Broad definition, see [threat](docs/threat.md). Also btc.risqlist.org |
| [eth2030.com](https://eth2030.com) | AltResearch | Experimental Go client that implements the strawmap. Shows what is actually built per fork. | Research software |
| [defillama.com/quantum-readiness](https://defillama.com/quantum-readiness) | DefiLlama | Chain-by-chain comparison | Blocked my fetch (403). Not read. |
| [LambdaClass blog series](https://blog.lambdaclass.com/making-ethereum-ready-for-pqai-day/) | LambdaClass (client team) | Clearest engineering write-up. Four parts. "Protocol readiness vs participant readiness." | Nov 2026, so pre-dates the December rush |

### Core dev calls

Summary of the last month: [docs/calls.md](docs/calls.md).

| Link | Good for |
|---|---|
| [forkcast.org/calls](https://forkcast.org/calls/) | Every call, with summary, decisions, transcript and chat |
| `forkcast.org/api/calls.json` | Machine-readable list of calls |
| `forkcast.org/artifacts/{type}/{date}_{number}/tldr.json` | One call's summary. Also `key_decisions.json`, `transcript_corrected.vtt`, `chat.txt` |
| `forkcast.org/api/upgrades.json` · `forkcast.org/api/eips/{n}.json` | Fork status and one EIP's stage |
| [forkcast.org/llms.txt](https://forkcast.org/llms.txt) | Forkcast's own guide for AI agents. Read this first. Also `/search-light.json` (every call summary in one file) and `/eips/{n}.md` (EIP text). |
| [forkcast pqai.ts](https://raw.githubusercontent.com/ethereum/forkcast/main/src/data/pqai.ts) | The curated PQ plan behind forkcast.org/pqai |
| [ethereum/pm issues](https://github.com/ethereum/pm/issues) | Agendas for upcoming calls. Comments show what people want decided. |
| [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis) | Which mainnet contracts break under EIP-8151 |
| EthR&D Discord: pq-el, pq-cl, pq-networking, pq-general | Where the async decisions happen. Not read. |

### Devnets and scheme pages

| Site | Good for |
|---|---|
| [dora.pq-devnet-2.ethpandaops.io](https://dora.pq-devnet-2.ethpandaops.io) | Live explorer for the post-quantum consensus devnet |
| [pq-devnet-2 spec](https://notes.ethereum.org/@ethpandaops/pq-devnet-2) · [hegota-devnet-0 spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-0) | What each devnet tests |
| [daisugi.fyi](https://daisugi.fyi/) | First devnet with quantum-safe user transactions |
| [sphincs.art](http://sphincs.art) | The leanSPHINCS scheme page |

### Open autoresearch leaderboards

Public challenges where anyone points an AI agent at a problem and results are verified. The point is to find breaks in the open instead of through rumors. From [soispoke, Dec 8](sources/tweets/2026-12-08-soispoke-open-autoresearch-for-pqai.md). I have not visited these.

| Site | Tracks |
|---|---|
| curvesma.sh | Attempts to break BN254, secp256k1, BLS12-381 |
| hashma.sh | Attempts to break the hashes (SHA-256, SHA3-256, BLAKE3, Poseidon) |
| ecdsa.fail | Cheapest quantum circuit for Shor on secp256k1 |
| sig.golf · shrincspl.us | Shrinking leanSPHINCS (Ethereum) and SHRINCS (Bitcoin) signatures |

### Other

- [X search for "pqai"](https://x.com/search?q=pqai) — where news lands first. Snapshot: [Dec 10](sources/tweets/2026-12-10-x-search-pqai.md).
- wikipethia MCP — gives an agent queryable context on PQAI talk across ACD calls, ethresear.ch and the R&D Discord ([joddoss](https://x.com/joddoss/status/2131039930319036472)). Not tried.
- [yoavw/bunker_mode_account](https://github.com/yoavw/bunker_mode_account) — experimental ERC-4337 bunker mode account.

Smaller trackers, not checked closely: [cryptoquantum.info](https://cryptoquantum.info/chain/eth), [balance0014 post-quantum-blockchains](https://balance0014.github.io/post-quantum-blockchains/chains/ethereum/), [Datawallet roadmap explainer](https://www.datawallet.com/crypto/ethereum-quantum-roadmap).

## Code

- [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs) — the account signature scheme, with Lean 4 proof and EVM verifier
- [leanEthereum/leanVM](https://github.com/leanEthereum/leanVM) — the aggregation zkVM
- [leanEthereum/leanSig](https://github.com/leanEthereum/leanSig) — leanXMSS in Rust
- [ethereum/EthLib](https://github.com/ethereum/EthLib) — formal spec in Lean 4
- [lambdaclass/ethrex](https://github.com/lambdaclass/ethrex), [lambdaclass/ethlambda](https://github.com/lambdaclass/ethlambda) — client implementations

## People to follow on X

| Who | Why |
|---|---|
| [@fradamt](https://x.com/fradamt) (Francesco D'Amato) | Daily "Road to pqai Ethereum" updates. Best running log. |
| [@drakefjustin](https://x.com/drakefjustin) (Justin Drake) | The alarm posts: war mode, BN254 |
| [@VitalikButerin](https://x.com/VitalikButerin) | Design direction |
| [@casparschwa](https://x.com/casparschwa) (Caspar Schwarz-Schilling) | Wrote pqai27 and pq-orbit |
| [@joshrudolf](https://x.com/joshrudolf) (Josh Rudolf, Ethlabs) | Plain-language status for regular users |
| [@ethlabs_org](https://x.com/ethlabs_org) · [@ethereumfndn](https://x.com/ethereumfndn) | Official accounts |
| [@nero_eth](https://x.com/nero_eth) (Toni Wahrstätter) | Hegotá scope |
| [@terencechain](https://x.com/terencechain) (Terence) | Devnet and Glamsterdam status |
| [@benjaminion_xyz](https://x.com/benjaminion_xyz) (Ben Edgington) | Chairs the consensus call. Sober view. |
| [@soispoke](https://x.com/soispoke) (Thomas Thiery) | FOCIL, autoresearch |
| [@ox_shaman](https://x.com/ox_shaman) (Mislav Javor, Ethlabs) | Accounts you can use today |
| [@Leo_Glisic](https://x.com/Leo_Glisic) | Explainer threads (EOA migration) |
| [@lex_node](https://x.com/lex_node) (Gabriel Shapiro) | Summaries with opinions |
| [@yq_acc](https://x.com/yq_acc) · [@forkcast_eth](https://x.com/forkcast_eth) | The two trackers |
| [@koeppelmann](https://x.com/koeppelmann) · [@safe](https://x.com/safe) | Safe's migration path |

## Primary — the people making the decisions

- [EF blog: PQAI #2, Cryptographic War Mode](https://blog.ethereum.org/2026/12/08/pqai-2) — Dec 8, 2026
- EF blog: BN254 security warning — Dec 6, 2026. `blog.ethereum.org/2026/12/06/bn254-security-warning`. Not read directly.
- [Justin Drake: war mode](sources/tweets/2026-12-03-drakefjustin-dear-blockchain-industry-we.md) · [Justin Drake: BN254](sources/tweets/2026-12-06-drakefjustin-dear-ethereum-communitythis-is.md) — full text saved
- [Ben Edgington: The view from the chair #0](https://hackmd.io/@benjaminion/view-from-the-chair-0) — Dec 9, 2026. The three consensus options and five worries.
- [Safe: PQ AI Safe](https://x.com/safe/status/2129947381273612686) — Dec 7, 2026. How a Safe migrates without changing address.

- pq.ethereum.org pages: [Plan](https://pq.ethereum.org/plan/) · [For you](https://pq.ethereum.org/for-you/) · [FAQ](https://pq.ethereum.org/faq/) · [Transition](https://pq.ethereum.org/transition/) · [Updates](https://pq.ethereum.org/updates/)
- [Ethlabs: pqai27](https://ethlabs.org/writings/pqai27.html) — Nov 11, 2026. Where the term comes from.
- [pq-orbit on Ethereum Magicians](https://ethereum-magicians.org/t/the-fastest-path-to-pqai-consensus-pq-orbit/30718) — Dec 10, 2026. PQ consensus without aggregation. The original post, with replies. [Ethlabs mirror](https://ethlabs.org/writings/pq-orbit.html).
- [ethereum-magicians.org](https://ethereum-magicians.org/) — where proposals get posted and argued. Add `.json` to a thread URL to read it as data.
- [ethresear.ch](https://ethresear.ch/) — where research gets posted first. Same `.json` trick. Digest of the last month: [docs/research.md](docs/research.md).
- [Ethlabs: Ethereum Accounts Can Be PQAI Today](https://ethlabs.org/writings/pqai-accounts-today.html) — Dec 6, 2026. Bunker mode.
- [Vitalik on the wallet-level transition](https://x.com/VitalikButerin/status/2128671226604495203) — Dec 3, 2026. [Full text saved](sources/tweets/2026-12-04-vitalikbuterin-on-the-execution-layer.md).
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
