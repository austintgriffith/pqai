# Resources

Where the good information is. I add to this list every time I find a source worth going back to. "Not read directly" means I only have it through a summary so far.

**Check first for what changed:** [pq.ethereum.org/updates](https://pq.ethereum.org/updates/) and [Forkcast PQAI](https://forkcast.org/pqai/).

## PQAI helper sites

Sites built to follow the transition. Start here.

| Site | Who | Good for | Notes |
|---|---|---|---|
| [pq.ethereum.org](https://pq.ethereum.org/) | EF Post-Quantum team | The official line: plan, per-audience guidance, FAQ, dated updates | Has [llms-full.txt](https://pq.ethereum.org/llms-full.txt), the whole site as text |
| [forkcast.org/pqai](https://forkcast.org/pqai/) | Forkcast, kept up with the EF Access Layer team | The nitty gritty: what is decided vs open, each tied to the call it came from. Views for wallet devs, app devs, L2s, stakers, tooling. | The whole page as data: `forkcast.org/api/pqai.json` (decisions plus one view per audience; the tooling view covers custodians, HSM vendors and MPC providers). Also [/calls](https://forkcast.org/calls/) (e.g. [ACDT #106](https://forkcast.org/calls/acdt/106/)), [/decisions](https://forkcast.org/decisions/), [/upgrade/hegota](https://forkcast.org/upgrade/hegota/) |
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
| [hegota-devnet-1 spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-1) | Draft, read Dec 19. The best single list of which EIP pull requests are in the next devnet, merged or not, with the 160-bit sizes and contract addresses. |
| [dora.orb-devnet-0.ethpandaops.io](https://dora.orb-devnet-0.ethpandaops.io/) | Explorer for the pq-orbit devnet, live since Dec 17 |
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
- [ETHBEAT: How leanSPHINCS works, level by level](https://ethbeat.org/pqai/leansphincs) — Dec 16, 2026. The best explanation of leanSPHINCS so far: seven levels from the idea to every hash, with a list of what the proofs do not cover. Has a [markdown version](https://ethbeat.org/pqai/leansphincs.md). Uses the 5,646-byte set. My short version: [docs/leansphincs.md](docs/leansphincs.md).
- [Symbolic Software: Releasing leansphincs](https://symbolic.software/blog/2026-12-10-leansphincs/) — Dec 10, 2026. A Rust implementation, and the clearest side-by-side of leanSPHINCS against SLH-DSA with the reason for each change. Uses the 5,646-byte set.
- [sphincs.cr.yp.to](https://sphincs.cr.yp.to/) — the original 2015 SPHINCS. Its [slides](https://sphincs.cr.yp.to/slides-sphincs-20150421.pdf) are where the name is spelled out.
- [conduition/hypertree-pruning-paper](https://github.com/conduition/hypertree-pruning-paper) — where leanSPHINCS's pruning comes from (its spec cites it). Explains pruning, the signature budget it costs, and the speedups for standard SLH-DSA.
- [leanEthereum/leanVM](https://github.com/leanEthereum/leanVM) — the aggregation zkVM
- [unattended-backpack/aseity](https://github.com/unattended-backpack/aseity) — Tim Clancy's EIP-8288-style aggregation as a contract: leanVM proofs folded into one STARK and checked in Solidity on mainnet today. Good for what a leanVM proof costs to check in the EVM. Also has a leanSPHINCS 4337 account (`ark/`). An edge case, not a likely path. Not audited.
- [leanEthereum/leanSig](https://github.com/leanEthereum/leanSig) — leanXMSS in Rust
- [ethereum/EthLib](https://github.com/ethereum/EthLib) — formal spec in Lean 4
- [lambdaclass/ethrex](https://github.com/lambdaclass/ethrex), [lambdaclass/ethlambda](https://github.com/lambdaclass/ethlambda) — client implementations

- [aidenybai/tla-ts](https://github.com/aidenybai/tla-ts) — Dec 18, 2026. Model checker for TypeScript (TypeScript to TLA+). Good for wallet and relay logic: races, state, owner changes. Not crypto. Used in [docs/formal-checks.md](docs/formal-checks.md).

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
- [EF blog: BN254 security warning](https://blog.ethereum.org/en/2026/12/06/bn254-security-warning) — Dec 6, 2026. The only official statement on the curve. "Treat as insecure"; names no attack.
- [Justin Drake: war mode](sources/tweets/2026-12-03-drakefjustin-dear-blockchain-industry-we.md) · [Justin Drake: BN254](sources/tweets/2026-12-06-drakefjustin-dear-ethereum-communitythis-is.md) — full text saved
- [Ben Edgington: The view from the chair #0](https://hackmd.io/@benjaminion/view-from-the-chair-0) — Dec 9, 2026. The three consensus options and five worries.
- [Safe: PQ AI Safe](https://x.com/safe/status/2129947381273612686) — Dec 7, 2026. How a Safe migrates without changing address.

- pq.ethereum.org pages: [Plan](https://pq.ethereum.org/plan/) · [For you](https://pq.ethereum.org/for-you/) · [FAQ](https://pq.ethereum.org/faq/) · [Transition](https://pq.ethereum.org/transition/) · [Updates](https://pq.ethereum.org/updates/)
- [Ethlabs: pqai27](https://ethlabs.org/writings/pqai27.html) — Nov 11, 2026. Where the term comes from.
- [pq-orbit on Ethereum Magicians](https://ethereum-magicians.org/t/the-fastest-path-to-pqai-consensus-pq-orbit/30718) — Dec 10, 2026. PQ consensus without aggregation. The original post, with replies. [Ethlabs mirror](https://ethlabs.org/writings/pq-orbit.html).
- [Potuz: operators, prepare to consolidate](https://x.com/potuz_eth/status/2132657204880650322) — Dec 14, 2026. The ask to stakers for a Q1 consensus fork, and the first pushback in the replies. [Text saved](sources/tweets/2026-12-14-potuz_eth-were-aiming-not-only.md).
- [Derek Chiang: the default account, for custodians](https://x.com/decentrek/status/2133929780953366698) — Dec 18, 2026. Best plain explanation of the default account and why custodians want no contract code. [Text saved](sources/tweets/2026-12-18-decentrek-default-account-custodians.md).
- [Ryan McOso (MetaMask): wants a real leanSPHINCS EOA](https://x.com/mcoso_/status/2134285373408792871) — Dec 19, 2026. The case against the default account as specced: no PQ-key address. [Text saved](sources/tweets/2026-12-19-mcoso_-leansphincs-eoa-address.md).
- [Toni Wahrstätter: from EOA to PQ in one transaction](https://ethresear.ch/t/26495) — Dec 21, 2026. Best single explanation of how accounts move to PQ after Berlin: migration frames, default code, `CREATE2` accounts, ERC-1271 and VOUCH. Some parts are ahead of the EIP text. [Text saved](sources/forums/ethresear.ch-26495.md).
- [Eisblume decision log](https://hackmd.io/@matt/eisblume-decision-log) — Matt (lightclient), Berlin interop, updated Dec 17. The written decisions behind EIP-8141's changes: default account, keystore bar, mempool v1, working timeline. [Copy](sources/interop/eisblume-decision-log.md).
- [EF PQ calendar](https://pq.ethereum.org/calendar/) — new Dec 18. Every PQ call and milestone on one page, with the EF's target months (Hegotá Q1 2027; Izar April or August 2027 by path).
- [EIP-8565: VOUCH](https://eips.ethereum.org/EIPS/eip-8565) — Dec 17. The vouch for `ecRecover` as its own instruction. Short and readable.
- [EIP-8560: temporarily disable attester slashings](https://eips.ethereum.org/EIPS/eip-8560) — rewritten Dec 18 after PQ-CL #11. Good on why one broken BLS key could slash 131,072 validators.
- [Forkcast PQAI view per audience](https://forkcast.org/pqai/) — updated Dec 18. What each Hegotá EIP means for wallets, apps, L2s, stakers, tooling. Its wallet page links an experimental draft of the canonical PQ account ([kassandraoftroy/lean-account](https://github.com/kassandraoftroy/lean-account)).
- [lean-sphincs #117: seed phrase to key](https://github.com/ethereum/lean-sphincs/pull/117) — merged Dec 18. The leanSPHINCS derivation path, with test vectors.
- [Ethlabs: pq-orbit in ten slides](https://x.com/ethlabs_org/status/2131100134620434789) — Dec 10, 2026. The plain-language version, with the three-path comparison table. Text saved in `sources/tweets/`.
- [fradamt: Road to pqai Ethereum, Day 6](https://x.com/fradamt/status/2131170183687401652) — Dec 10, 2026. An author's short case for pq-orbit: why a fixed core is acceptable and what small stakers are for.
- [pq-orbit on today's validators](https://curve.detychey.tech/pqorbit/) — Jerome de Tychey's simulator, linked from the forum thread. Has a consolidated-stake toggle. Not checked by me.
- [ethereum-magicians.org](https://ethereum-magicians.org/) — where proposals get posted and argued. Add `.json` to a thread URL to read it as data.
- [ethresear.ch](https://ethresear.ch/) — where research gets posted first. Same `.json` trick. Digest of the last month: [docs/research.md](docs/research.md).
- [Ethlabs: Ethereum Accounts Can Be PQAI Today](https://ethlabs.org/writings/pqai-accounts-today.html) — Dec 6, 2026. Bunker mode.
- [Vitalik on the wallet-level transition](https://x.com/VitalikButerin/status/2128671226604495203) — Dec 3, 2026. [Full text saved](sources/tweets/2026-12-04-vitalikbuterin-on-the-execution-layer.md).
- [Vitalik's quantum resistance roadmap](https://x.com/VitalikButerin/status/2027075026378543132) — early 2026. Not read directly.
- [Lean Consensus: 2026 Plan](https://hackmd.io/@tcoratger/ryS1ElrWbx) — Thomas Coratger. Not read directly.
- [Vitalik on leanSPHINCS, leanSTARK, leanPCS](https://x.com/VitalikButerin/status/2122233780371083553) — Nov 16, 2026. Not read directly.
- [Vitalik: hard fork to save funds in a quantum emergency](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901) — March 2024. Not read directly.

## By audience — added Dec 10, 2026

- [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis) — the census of pre-quantum crypto in mainnet contracts and the EIP-8151 impact study, one file per contract. Has a [per-address lookup](https://ethereum.github.io/pq-chain-analysis/). Read Dec 10.


Apps:
- [Jalil Wahdat: SIWE pqai migration](https://x.com/jalilwahdat/status/2133518072371658860) — Dec 17. Why Sign-In with Ethereum can't be checked offline after migration, and the plan to update the SIWE libraries by end of January. A draft. [Text saved](sources/tweets/2026-12-17-jalilwahdat-siwe-pqai-migration.md).

Wallets:
- [Joseph Lubin: Building a Financial System for the Post-Quantum Era](https://x.com/ethereumJoseph/status/2131403618687267123) — Dec 11. MetaMask's first public statement: roadmap to come, no dates. Also says 84 firms signed a Blockchain Association letter promising PQ roadmaps (via CoinDesk, not checked). His line that core devs "set a target" of Q1 2027 for consensus overstates it: that is the Ethlabs pq-orbit proposal, not a call decision.
- [Consensys: PQAI commitment for Lineth](https://consensys.io/blog/our-pqai-commitment-for-lineth) (Dec 10) and [for Besu QBFT](https://consensys.io/blog/our-post-quantum-commitment-to-enterprise-besu) (Dec 7) — the gnark path off BN254; private Besu chains need their own consensus change. The site needs a browser; curl returns nothing.
- [Vitalik: why 160 bits](https://ethereum-magicians.org/t/why-160-bits-should-be-ethereums-long-term-security-level/30775) — Dec 14. The reason leanSPHINCS grew to 6,772 bytes, and what else has to follow (leanVM, addresses).
- [Vitalik: leanSPHINCS vs Bonsai vs SHRINCS](https://ethereum-magicians.org/t/notes-on-comparison-between-leansphincs-vs-bonsai-vs-shrincs/30776) — Dec 14. The one table comparing Ethereum's, Zcash's and Bitcoin's hash-based schemes.
- [E-SHRINCS](https://ethereum-magicians.org/t/30740) — Dec 12. The main proposal for PQ accounts without frames.

Custody and issuers:
- [Ethereum Institutional: the post-PQAI shift](https://ethereuminstitutional.org/insights/the-post-pqai-shift) — Dec 8. Checklist and vendor questions for custodians. Independent, not the EF.
- [Circle PQ whitepaper](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/PDFs/quantum_paper.pdf) — the only issuer design: dual mode, freeze at the switch, multisig cold storage.
- [Fireblocks roadmap](https://www.fireblocks.com/blog/post-quantum-readiness-roadmap) — Dec 9. Clearest custodian plan; shows PQ MPC has no date.
- [Binance announcement](https://www.binance.com/en/support/announcement/detail/b22b2ee7892c40daa7033f7c9298955a) — Dec 5. Primary text for an exchange cold-wallet move.
- [NIST MPTS talk](https://csrc.nist.gov/Presentations/2026/mpts2026-4b4) — why threshold signing of hash-based signatures is hard.
- [Permit census](https://ethresear.ch/t/in-place-account-migration-leaves-ecdsa-authority-alive-in-tokens-seaport-and-safe-a-behavioral-census/26358) — Dec 6. Which tokens still accept the old key after migration.
- [Guardian tracker](https://guardian.security/blog/quantum-resistant-crypto-list/) — Dec 6. Status of 56 wallets, custodians and bridges with links. Third party.
- Kate M Grey: [Circle](https://katemgrey.substack.com/p/how-is-circle-preparing-for-q-day) · [Tether](https://katemgrey.substack.com/p/how-is-tether-preparing-for-q-day) — on-chain reads of admin keys. One author.

Wallets:
- [ERC-8499](https://github.com/ethereum/ERCs/blob/master/ERCS/erc-8499.md) and its [thread](https://ethereum-magicians.org/t/erc-8499-hash-based-key-derivation-from-bip-39/30375) — seed phrase to hash-based user key. The place to ask about a leanSPHINCS key type.
- [SLIP-0027](https://github.com/satoshilabs/slips/blob/master/slip-0027.md) — SatoshiLabs' competing approach. Shows what Trezor will build.
- [SLIP-0028 draft](https://github.com/satoshilabs/slips/pull/2136) and the [ERC-8499 rewrite on top of it](https://github.com/ethereum/ERCs/pull/2391) — Dec 17. One path layout across chains; ERC-8499 shrinks to Ethereum account types and recovery. Both drafts, asking wallets for feedback.
- [andreolf/mldsa-gas-bench](https://github.com/andreolf/mldsa-gas-bench) — reproducible timings for ML-DSA, SLH-DSA and leanSPHINCS against `ecrecover`, with worst-case vectors. One MetaMask engineer's own work. Best numbers for the Dec 29 verifier decision.
- [andreolf/7702-delegation-census](https://github.com/andreolf/7702-delegation-census) — how many EIP-7702 accounts exist and what they hold (14.4M delegated, about 489,000 funded, Dec 17).
- [lean-sphincs-HW-PoC](https://github.com/nconsigny/lean-sphincs-HW-PoC) — the only leanSPHINCS hardware numbers; labels modelled vs measured.
- [Blockstream hardware benchmarks](https://blog.blockstream.com/hardware-wallets-post-quantum-signatures) — hash-signature times across devices.
- [Ledger roadmap](https://www.ledger.com/blog-preparing-post-quantum-cryptography) · [Trezor Safe 7 FAQ](https://trezor.io/guides/trezor-devices/trezor-safe-7/trezor-safe-7-faqs) — what each vendor actually covers.
- [mortezashojaei/pqai-signature-paths](https://github.com/mortezashojaei/pqai-signature-paths) — one command that tests `permit`, ERC-3009 and Permit2 for a migrated payer against hegota-devnet-0. Good for showing a team what breaks under EIP-8151. [Write-up](https://ethereum-magicians.org/t/30787). Draft fix: [relayable-vouches](https://github.com/mortezashojaei/relayable-vouches).
- [rahul-kothari/pq-frames](https://github.com/rahul-kothari/pq-frames) — frame transaction examples for hegota-devnet-0. POC 1 runs mainnet Permit2, unchanged, with a leanSPHINCS account. The [write-up](https://github.com/rahul-kothari/pq-frames/blob/main/docs/poc1-pq-permit2.md) is the clearest walk through proof frames, `HASCLAIM` and ERC-1271.
- [ethlabs-org/PQAI-Accounts](https://github.com/ethlabs-org/PQAI-Accounts) — Ethlabs' leanSPHINCS account and a gas table.
- [eip8141.io developer tooling](https://eip8141.io/developer-tooling) — which wallet ERCs map onto frames.
- [Safe transaction service issue 3152](https://github.com/safe-global/safe-transaction-service/issues/3152) — big signatures breaking real infrastructure.

L2s and bridges:
- [Forkcast L2 view](https://forkcast.org/pqai/?view=layer2s) — what each EIP changes for a rollup.
- L2 posts: [Base](https://www.base.org/blog/post-quantum-roadmap) · [ZKsync](https://www.zksync.io/blog/beyond-bn254-airbender-prime) · [Polygon](https://polygon.technology/blog/polygon-post-quantum-readiness) · [Optimism](https://optimism.io/blog/a-post-quantum-roadmap-for-the-superchain) · [Starknet](https://www.starknet.io/blog/quantum-resistance/)
- [EIP-8288 on OP Stack](https://ethresear.ch/t/its-time-to-scale-the-trust-eip-8288-on-op-stack/26208) — the only numbers on PQ signatures in blobs.
- [EIP-8390](https://eips.ethereum.org/EIPS/eip-8390) and the [EIP-8530 thread](https://ethereum-magicians.org/t/eip-8530-post-quantum-consensus-signatures/30592) — removing sync committees and the light-client objection.
- [LambdaClass: ready for PQAI day](https://blog.lambdaclass.com/making-ethereum-ready-for-pqai-day/) — Nov 18. The calldata fallback for rollups.

BN254:
- [PQ Tracker BN254](https://pqtracker.xyz/bn254/) — 64 projects: exposure, controls, statements. Has markdown and JSON exports.
- [ETHBEAT BN254 flows](https://ethbeat.org/privacy/bn254-flows) — money moving in and out of nine privacy protocols.
- [Botrel, ePrint 2026/2831](https://eprint.iacr.org/2026/2831) — the one costed attack estimate.
- [leanPCS draft](https://github.com/leanEthereum/leanPCS/blob/main/eip-draft_leanPCS.md) — the replacement design and its gaps.

Other chains:
- [Delving Bitcoin: cryptography upgrade design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) — Dec 7. Bitcoin's current direction, with replies.
- [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki) · [BIP-361](https://bips.dev/361/) — primary texts.
- [Lattice or hash-based](https://ethresear.ch/t/post-quantum-lattice-or-hash-based-one-question-two-right-answers/26003) — Sep 15. Best size and cost comparison.
- [IOSCO report](https://www.iosco.org/library/pubdocs/pdf/IOSCOPD833.pdf) — Nov 19. The only regulator paper on blockchains and quantum.

Primary EIP texts are saved in `sources/eips/`.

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
