# Core dev calls: local index

Built by `tools/sync_calls.py` from forkcast.org. Do not edit by hand.
Summaries are AI-written by Forkcast. Check the transcript before stating something as fact.

## 2026-12-18 — PQ-CL Breakout #11 - December 18, 2026

Folder: `sources/calls/pqcl/2026-12-18_011/` — transcript: yes, summary: yes

Decisions:
- [00:26:50] Fully disable attester slashings in Glamsterdam; keep proposer slashings; commit to re-enabling attester slashings at Izar. Communicate it as a temporary removal of automated slashing. To be ratified formally on next week's call.
- [01:57:51] EIP-8483 PQ registration fee kept at current value (0.0005 ETH) as the status quo; may be revisited briefly on Tuesday (Dec 22) if a strong consensus for a change emerges

Highlights:
- [00:02:42] Three options debated: do nothing, limit attester slashing to 1, or disable attester/all slashings
- [00:05:57] Pawan (Lighthouse): limiting to 1 attester slash is security theater; a motivated adversary sends aggregates with extra validators to avoid it; slasher DB would grow 5x to support it
- [00:09:56] Potuz: keep proposer slashings to prevent equivocating-block MEV games; attester slashing limit (0 vs 1) is secondary concern
- [00:23:50] Rough consensus: fully disable attester slashings, keep proposer slashings; framed as temporary until PQ sigs land in Izar; slasher machinery retained to gather data
- [00:31:14] EIP-8559: extends EIP-3076 slashing-protection interchange format to add used-leaf ranges for XMSS; version bump 5→6, JSON format
- [00:34:07] Potuz: the spec should define how vanilla clients use leaves, since operators also sign off-protocol with external tools (deposit CLI, builder auth); the interchange format may need to follow that scheme
- [00:38:17] Lido (Dima): supports EIP-8559; TE Signer may derive leaves from timestamps (non-sequential), making range-based interchange necessary
- [00:42:16] New deposit contract (EIP-8394) redesign: registry maps PQ pubkeys to state (unoccupied/occupied/pre-registered hash); pre-registration flow lets operator commit PoP on-chain before pool finalizes deposit, eliminating front-running
- [00:48:23] From the H-star (Heze) fork, the end-of-block system call forwards PQ pubkeys drained from the EIP-8483 queue to the deposit contract registry as 'spent' nullifiers before sending the requests to the CL; spent keys cannot be re-registered
- [01:01:38] Potuz: forwarding EIP-8483 keys into the new registry makes Heze dependent on the Izar deposit contract design, which will delay Heze; strongly opposed
- [01:02:28] Potuz alternative: upload existing keys into the registry when the Izar contract is deployed (possibly with a deposit pause until then), or let pools hard-code the finite set of pre-existing keys; avoids the Heze dependency
- [01:04:42] Dima: open to populating it at Izar, but the registry must be fully consistent (all CL-active keys marked spent); partial registry breaks pre-registration guarantees for all delegated stakers, not just Lido
- [01:11:35] Chat side-thread: Oisín (Obol) asked for EVM access to beacon state; Potuz sketched a CL→EL request/reply over execution requests (not for Heze); Mikhail unsure it belongs in the core protocol
- [01:24:05] Maria's analysis: dynamic fee mostly better but the complexity doesn't pay off; moving to a constant fee was a good change
- [01:25:43] Optimal fee is 0.003 ETH ("an order of magnitude above" the current 0.0005 ETH); shorter pre-registration window (14 days vs 30) halves attacker exposure window; together they approximate dynamic-fee protection
- [01:31:20] Pushback: 0.003 ETH = 3 ETH per 1,000 validators (Dima); attacker budgets of 10K–1M ETH deemed unrealistically high; Potuz argues attack is censorable/attributable and can be handled socially
- [01:59:33] Rough consensus: keep current fee (0.0005 ETH) unchanged; Ben will revisit briefly on Tuesday (Dec 22) if a strong consensus for a change emerges

Action items:
- Open spec PR to apply regular consolidations before PQ consolidations at fork boundary (ethDreamer (Mark))
- Continue deposit contract registry design discussion in Discord thread (link posted by Francesco) (Francesco Risitano (Tau) + Lido + CL/EL teams)

Targets:
- Attester/proposer slashing decision ratified — next week's call
- Fee decision revisited — Tuesday (Dec 22), only if a strong consensus for a change emerges

## 2026-12-17 — ACDE #251 - December 17, 2026

Folder: `sources/calls/acde/2026-12-17_251/` — transcript: yes, summary: yes

Decisions:
- [00:24:36] DFI for Hegota: EIP-8148 (custom sweep threshold); expected inclusion in Isar
- [00:41:50] SFI for Hegota: EIP-7851 (SETSELFDELEGATE), EIP-8151 (restricted ecRecover), EIP-8163 (reserve EXTENSION opcode)
- [01:21:09] Additional crypto verifiers (SLH-DSA, ML-DSA-44, P-384/P-521) default DFI; keccak-f opcode (EIP-8563) default PFI — both subject to one final round of decisions Dec 29
- [01:23:54] DFI for Hegota: EIP-8455 (RESERVOIR), EIP-8456 (CALLSTATUS)
- [01:38:28] DFI for Hegota: 20 EIPs (3298, 4758 moved to PFI instead, 5920, 7668, 7709, 7906, 7979, 8077, 8131, 8250, 8253, 8272, 8279, 8298, 8360, 1930, 7907, 8368, 8372, 8555); EIP-8116 demoted to PFI; EIP-4758 kept PFI
- [01:40:47] Next ACDE rescheduled to Tuesday December 29, 14:00 UTC

Highlights:
- [00:06:11] Glamsterdam mainnet confirmed for January 26, 2027
- [01:40:47] Next ACDE moved from Thursday Dec 31 to Tuesday Dec 29, 14:00 UTC
- [01:41:00] Hegota spec freeze targeted for Dec 29 ACDE; treat all spec changes as urgent
- [00:08:04] Justin Drake: cryptographic situation evolving rapidly; BLS curves may be more vulnerable than ECDSA; CL prioritization over EL under consideration as contingency
- [00:13:48] EIP-8560 (attester slashing limit): proposal to limit to 1 validator slashed per block as soft fork in Gloas; decision deferred to PQCL breakout on Dec 18
- [00:24:19] EIP-8148 (custom sweep threshold): DFI for Hegota; expected to be included in Isar alongside pre-registration contract
- [00:26:49] Key decisions: default account usable standalone; ERC-1271 support in default account; signature hash extended to 40 bytes (Shake256-320) for 160-bit security
- [00:30:35] DevNet 1 will use RLP + 40-byte sig hash; SSZ vs RLP decision deferred to Dec 29 ACDE
- [00:27:09] Hegota DevNet 1 targeted for December 21; includes 160-bit crypto upgrade from DevNet 0's 144-bit
- [00:41:50] EIP-7851 (SETSELFDELEGATE): moved from DFI to SFI for Hegota
- [00:44:46] EIP-8151 (restricted ecRecover): moved from CFI to SFI for Hegota; notable wallet/app impact on ecRecover-only flows
- [00:44:27] EIP-8163 (reserve EXTENSION opcode): SFI'd for Hegota as informational-only EIP
- [01:17:44] Additional signature verifiers (SLH-DSA, ML-DSA-44, P-384/P-521): all remain PFI pending benchmarks; keccak-f opcode (EIP-8563) default-in pending PR/EIP review next week
- [01:23:54] EIP-8455 (RESERVOIR) and EIP-8456 (CALLSTATUS): DFI for Hegota; will revisit for Isar
- [01:38:28] Bulk DFI: 20 EIPs including 3298, 5920, 7668, 7709, 7906, 7979, 8077, 8131, 8250, 8253, 8272, 8279, 8298, 8360, 1930, 7907, 8368, 8372, 8555, and others
- [01:30:36] EIP-8116 (replace cumulative receipt fields): demoted CFI → PFI; may interact with frame transaction receipts
- [01:44:15] EIP-4758 (deactivate SELFDESTRUCT): kept PFI pending confirmation that frame transaction revert behavior is safe; not being shipped

Action items:
- CL teams: attend PQCL breakout Dec 18 to decide attester/proposer slashing soft-fork approach for Gloas (CL client teams + Ben Edgington)
- Benchmark SLH-DSA SHAKE verify via keccak-f opcode vs raw EVM; share gas numbers on EIP-8563 PR before Dec 29 ACDE (Kevaundray Wedderburn, Sirius, Nico)
- Wallets and app devs affected by EIP-8151 ecRecover changes or frame transaction SELFDESTRUCT behavior: review and reach out immediately (Ecosystem / wallet teams)

Targets:
- Glamsterdam mainnet — January 26, 2027
- Hegota DevNet 1 — December 21, 2026
- Hegota spec freeze — December 29, 2026 (next ACDE)

## 2026-12-16 — P2P networking #13 - December 16, 2026

Folder: `sources/calls/p2p/2026-12-16_013/` — transcript: yes, summary: yes

Decisions:
- [01:37:06] December 30th P2P call canceled; next call in 4 weeks

Highlights:
- [00:04:39] PQ devnets ran Dec 8+: compared gossip-sub vs Woof vs WAP (Woof with announce-and-pull only); 65K validators, ~180 nodes (supernodes/large/small)
- [00:11:50] Woof was the worst performer across the devnet runs; removing Lodestar, Nimbus and Prysm from the statistics changes the numbers a lot — implementation differences suspected
- [00:12:03] Without those three clients: small-node P95 ~15s on gossip-sub vs ~2.6s on WAP, with lower uplink/downlink congestion; supernodes got noticeably slower on WAP
- [00:17:26] PQ devnet 5 running soon, likely sticking with Woof (Barnabas: "maybe just do Woof"); not the final protocol. Next explorations: erasure coding and a higher per-peer request count, possibly only for supernodes
- [00:17:51] Erasure coding: c-kzg can't be reused (hard-coded for blobs); Csaba recommends Leopard (fastest, not limited to powers of 2, efficient Rust and Go implementations). Francesco raised unifying with the blob erasure code to avoid duplicate dependencies
- [00:31:00] Pollinate: announce-and-pull attestation sync (bitmaps shared with 10 peers/50ms, sized to ~5% of uplink); Sukun sees it as much the same as WAP, and as seacast minus mesh formation and sampling
- [00:36:55] Mesh formation and sampling are seacast's divergence points; Csaba: mesh aids scoring, peer accountability and push, but isn't mandatory. Daniel: stateful mesh relations open control-message attack vectors
- [00:51:41] No convergence forced: Lucas and Daniel think it's too early and want room to fine-tune; Csaba frames seacast as an experiment in codifying the shared building blocks
- [01:01:20] Chat: Pollinate for orb-devnets left open. Sukun expects pq-orbit to work on gossip-sub (Pollinate if orb-devnet-1 shows issues; wants it for pq-gasper devnets); Daniel argues better networking allows a larger validator set
- [01:18:51] Chat: Kamil floated specing beacon block broadcast without full attestations and proposing it to ACD; Daniel says that needs Pollinate to fetch missing attestations
- [01:01:18] First draft published by Felix and Bosul: QUIC node-to-node transport (network-specs PR #340) for EL and CL; replaces libp2p handshake, carries ENR exchange in the TLS handshake via ALPN
- [01:06:51] PQ motivation: libp2p handshake has 3 signatures (~12KB with ML-DSA vs ~8KB without the extra signature)
- [01:08:21] Appetite for keeping libp2p: Daniel undecided (João is optimizing Multistream Select), Sukun neutral but wants the new handshake, Kamil fine if backwards compatible
- [01:12:01] PQ discovery can't have signed ENRs, so ENR updates must be validated against the node; discovery is meant to run over the same QUIC transport later
- [01:30:20] QUIC anti-amplification limits server certificate send to 3× client data (~3600B); workaround options: client padding or early client-certificate send (not allowed by TLS today)
- [01:20:46] Recap of earlier plan (~6 months ago, pre-PQ): QUIC support mandatory at Glamsterdam, so mplex and eventually TCP can be deprecated in the following fork
- [01:22:43] Lighthouse pushing to deprecate mplex; wants to retain TCP+Yamux. Teku lacks Yamux — would keep mplex if TCP stays
- [01:24:16] Chat: Csaba proposes QUIC mandatory, TCP optional; Lucas: choose QUIC as main transport with a fallback (TCP+TLS or whatever), since PQ forces a reimplementation anyway
- [01:28:18] PQ Noise is only a proposal and would need a new handshake pattern (PQ ENRs carry only a key hash); Felix and Sukun lean toward TLS on TCP too, reusing the QUIC setup

Action items:
- Recheck uplink congestion numbers over the second half of the slot only, when proofs are broadcast (Kamil Salakhiev)
- Explore whether erasure coding helps Woof under different scenarios, weighing gain against complexity (others welcome to join) (Kamil Salakhiev)
- Read the QUIC node-to-node draft (network-specs PR #340) fully and give feedback (Daniel Knopik)

## 2026-12-15 — PQ-CL Breakout #10 - December 15, 2026

Folder: `sources/calls/pqcl/2026-12-15_010/` — transcript: yes, summary: yes

Decisions:
- [00:09:36] orb-devnet-0 reuses the PR 60 registration contract commit, avoiding EL changes; bump everything for devnet 1
- [00:49:24] PQ registration requests use a single 80-byte field carrying PQ data or the target pubkey, on both the user and EL→CL paths

Highlights:
- [00:05:47] PQ devnet 4 shut down; orb-devnet-0 aimed at Wednesday, needing at least 3 CL clients; keys regenerated for 160-bit security
- [00:09:36] orb-devnet-0 reuses the PR 60 registration contract commit, so no EL changes; everything bumps for devnet 1
- [00:10:23] Nico Flaig: Prysm computes the wrong genesis block root and state root against the spec (Terence found the genesis-root issue, per chat)
- [01:24:54] Potuz asked for orb-devnet-0 runs with proposers offline (e.g., 2 of 3 blocks missing); Mark pushed the orbit,cl metrics spec v0.6
- [00:11:27] Lido (Dima) proposed a front-run-proof deposit contract backed by an EL key-to-credentials registry filled during PQ registration (4788 proofs)
- [00:15:44] Francesco (Tau) suggested an optional pre-registration step with XMSS proof of possession instead; Lido found it promising and will iterate in Discord
- [00:21:22] Coinbase uses sync-committee light clients as an extra verification layer; losing them lowers certainty but breaks nothing
- [00:23:17] Francesco (Tau) floated off-chain leanVM aggregation of block attestations; Potuz: a per-epoch committee lacks the slowly-changing sync committee's guarantee
- [00:31:41] Mikhail proposed skipping PQ Gasper after PQ orbit and going to PQDC; Barnabé: too early to commit (chat: happy with orbit → Gasper → PQDC)
- [01:27:39] Justin will hold the Izar spec until the PQ orbit vs PQ Gasper choice; Ben wants a public Q&A at the December 22 ACDC before any formal decision
- [01:38:16] Barnabas wants fork-transition devnets for both PQ orbit and PQ Gasper (Gloas → Hegota → PQ fork) before choosing; moved to Discord
- [01:54:23] Mark: PQ Gasper may fit full-node upload with gossipsub, but only with headroom using Woof; the slower leanVM prover was never benchmarked
- [00:35:36] Lido expects ~6–7M ETH of its curated set could consolidate to 8K ETH; Coinbase would consolidate to 8K if rules and timing allow
- [00:39:17] Heze: transitive-consolidation checks removed; consolidations now require an active target validator (PR open)
- [00:40:21] Potuz proposed removing withdrawal-credential tech debt in Izar (version, execution address, sweep threshold, VRF fields); Justin, Greg K and Coinbase prefer a minimal PQ fork
- [00:49:42] Lido asked that 7002/7251 keep accepting the old BLS key (or a derivative) after the PQ fork; Dima to write a note
- [00:55:08] 0x00 validators lose BLS-to-execution changes in PQ; Potuz: keep minimal state for them; an EF blog post will urge migration
- [00:58:17] Coinbase can't self-consolidate (no 0x01 → 0x02 change) and its custody differs by validator type; moving all 0x01s could take ~3 months
- [01:21:44] Tom: a 40-byte SPHINCS address still gives only 80-bit collision resistance; 20 vs 40 bytes for withdrawal addresses left open
- [01:56:51] Potuz: treat the registration ABI as final; asked to pencil in maxEB at 8K ETH now so operators can plan
- [01:42:00] Asked for target months: Barnabé suggested March for PQ orbit, Potuz April, Justin May; Barnabas called March unreasonable, expecting late April to early May
- [01:45:41] Lido: March is barely doable for operators, especially permissionless validators; Greg K (chat) warned a missed public Q1 Izar target would hurt credibility

Action items:
- Iterate on the deposit-contract pre-registration alternative with George and continue in the Discord thread (Dima Gusakov (Lido))
- Open a PR proposing the validator structure cleanup (version, execution address, sweep threshold, VRF fields) (Potuz)
- Change the registration request PR to a single 80-byte field for PQ data or target pubkey (Potuz)
- Write a note on keeping BLS-key references for 7002/7251 after the PQ fork (Dima Gusakov (Lido))
- Publish an EF blog post urging migration away from 0x00 validators (Barnabas)
- Investigate how removing validator types affects Coinbase's custody setup and report back (Jordan (Coinbase))
- Implement the orbit,cl metrics profile, version 0.6 (CL client teams)

Targets:
- orb-devnet-0 launch — Wednesday, December 16, 2026 (at least 3 CL clients)

## 2026-12-15 — PQAI Community Call: App and Wallet Impact - December 15, 2026

Folder: `sources/calls/pqai/2026-12-15_001/` — transcript: yes, summary: yes

Highlights:
- [00:08:37] First PQAI community call: an informational walkthrough of the PQ transition for apps, wallets and institutions, to gather feedback; no decisions were made
- [00:09:24] Stated plan (Julian): user-facing accounts PQ-secure in Q1 2027, CL backend following in Q1–Q2; Derek later said end of Q1 or start of Q2 2027 for Hegota
- [00:11:59] Toni: Hegota's EL scope is three EIPs: EIP-8141 (frame transactions), EIP-7851 (set self-delegate), EIP-8151 (restricting ecRecover)
- [00:17:51] EOAs migrate in place with one frame transaction: sign with the old ECDSA key, write a new delegation that turns ECDSA off, register a leanSPHINCS key
- [00:22:51] EIP-8288 aggregation is not planned for Hegota, so leanSPHINCS signatures cost ~200–300K gas until then; Vitalik (chat): tentative plan is 8288 in a quick I* fork
- [00:29:36] EF and Ethlabs, with MetaMask, Offchain Labs and others, are building a canonical leanSPHINCS verifier and a canonical PQ account (frames + ERC-4337)
- [00:36:05] Bootloader prototype: same address on every chain, loading a chain-specific implementation on first use; plus an accounts interoperability standard for wallet portability
- [00:42:58] No migration deadline: no practical attack on ECDSA today, and most users shouldn't migrate before the canonical accounts and PQ EIPs ship
- [00:47:15] Carlos: lowering ecRecover's gas cost (for hard-coded callers) plus Toni's vouching scheme would remove 90–95% of lockout issues
- [00:50:15] Vouching can't fix OP Labs' fault-proof contract ($679M, reportedly moving to ZK proofs) or accounts reached through user ops or relayers
- [00:53:37] Findings in github.com/ethereum/pq-chain-analysis; wallets asked to warn affected users. Inclusion of 8151 not decided yet (Carlos hoped for the next day)
- [00:58:38] hegota-devnet-0 launched the day before with frame transactions and the CL pre-registration contract; about 2–3 devnets a week while specs change
- [01:00:21] Ansgar (chat): wallet/account migration is still being finalized, so early devnets suit stakers and infrastructure providers, not end users
- [01:04:21] MetaMask: keystore/external keys in 8141, a higher verify gas cap (100K is a placeholder; Nethermind benchmarks suggest 300K), one key derivation standard
- [01:09:45] Tom Lehman: define success as users migrated, not tech shipped; Ansgar: protocol changes first, user-focused planning early next year
- [01:18:34] Turnkey asked why AA rather than PQ EOAs; Ansgar: native AA avoids a split stack, with keystores aligned across EVM chains
- [01:23:07] Freedom Factory asked for SHA in leanSPHINCS for hardware wallets; lightclient: no plans (Keccak protocol-wide); Nico: pruning should give ~10 s signing
- [01:25:37] Circle asked for NIST schemes in frames and vouching via verified claims instead of TSTORE; Toni will work out the vouching design async
- [01:31:00] Ansgar urged wallet teams not to ship PQ accounts before the wallet standardization layer is agreed; offerings live in January make sense
- [01:35:17] Ansgar: Ethereum will intentionally not ship ML-DSA acceleration on L1 (lattice-safety concerns); recommends SLH-DSA for NIST compliance
- [01:36:50] Uniswap Labs: per-frame receipt outcomes (execution-apis PR 907), hasClaim bound to an account, wallet fragmentation risk; lightclient to review
- [01:43:16] Category Labs proposed a default-code flag in frame transactions for other EVM chains; lightclient favors delegating to a default account
- [00:41:55] Account and wallet working groups: Derek Chiang (Telegram) and Mislav (Ethlabs); PQ wallets channel on the ETH R&D Discord
- [01:45:46] Unanswered questions to Julian (email in chat); further calls in the series planned

Action items:
- Publish a BIP32 derivation standard for leanSPHINCS keys, probably in the leanSPHINCS repo ("by end of the day, something like this") (Nico (EF cryptography))
- Work out the best ecRecover vouching mechanism with Circle async (Toni Wahrstätter)
- Review the proposal to bind hasClaim to an account; Daniel to send it over (lightclient, Daniel Gretzke (Uniswap Labs))

## 2026-12-14 — RPC Standards #40 - December 14, 2026

Folder: `sources/calls/rpc/2026-12-14_040/` — transcript: yes, summary: yes

Highlights:
- [00:04:59] RPC Standards work is async-first via ethereum/execution-apis GitHub repo; meetings discuss issues and PRs
- [00:05:22] Recent focus: Glamsterdam changes to eth_simulateV1, tracer specs, and parity trace namespace standardization
- [00:09:21] Next meeting likely pushed to January due to low attendance and upcoming holidays

## 2026-12-14 — ACDT #107 - December 14, 2026

Folder: `sources/calls/acdt/2026-12-14_107/` — transcript: yes, summary: yes

Highlights:
- [00:17:55] Glamsterdam Hoodi fork tomorrow Dec 15 at 19:12 UTC (epoch 143,616)
- [00:20:49] Glamsterdam mainnet confirmed Jan 26, 2027 at 14:40 UTC (epoch 505,600)
- [00:18:26] Prysm shadow fork issues: wrong signing domain at fork transition and wrong sync committee scheduled; fixes exist, release requested as soon as possible
- [00:21:21] hegota-devnet-0 launched today; 100% participation; running consensus-specs v1.7.0-beta.6, leanVM 0.23.0-beta3, execution-specs tests-hegota-devnet@v0.1.0
- [00:22:08] Security bump 144→160 bits means devnet-0's signature schemes are not the final version; new leanVM release needed before devnet-1
- [00:34:49] Barnabas hopes devnet-1 carries the spec targeted for mainnet; scope to be finalized after this week's workshop, launch targeting Friday
- [00:23:07] Kev: security level already bumped 144→160 bits, proposed as Ethereum's standard for new components; leanSPHINCS sig ~6.7 KB (EL), leanXMSS ~2.2 KB (CL); public keys 40 bytes
- [00:26:40] leanVM, lean-sphincs, and lean-xmss split into separate repositories; leanVM releases carry implementations of both schemes
- [00:35:19] PQ registration (extend EIP-8483 or EIP-8148 in Heze) handed to the CL breakout; agenda expects a decision at PQ-CL #10 tomorrow; Barnabas prefers no merges until an approach is chosen
- [00:31:37] PQ pre-registration contract needs to go from 36- to 40-byte public keys
- [00:52:06] Three options on table for frame tx hashing: (1) RLP status quo, (2) SSZ with SHA-256 (CL-compatible), (3) SSZ with Keccak/SHAKE and 40-byte words
- [00:49:31] Vitalik: option 3 (SSZ + Keccak/SHAKE + 320-bit hashes) would make frame tx hashing plausibly final form, at the cost of front-loading decisions; not fully decided himself; no decision made, hash function stays open
- [00:48:07] lightclient concern: changing SSZ hash function still breaks consumer compatibility guarantee; value of doing SSZ now is weakened if hash changes later anyway
- [00:55:30] EIP-8151 (ecRecover behavior change) is top benchmarking priority; Jochem's proposal lowers base cost 3000→2800 gas so warm-address cost stays 3000
- [00:58:23] Frame tx opcode and transaction cost benchmarks in progress; benchmarks must run on devnet-1 client implementations before gas values can be finalized
- [01:01:38] devnet-2 expected to carry final frames spec + finalized gas values after benchmarking completes

Action items:
- Prysm to cut a release with the fork-domain signing fix and the sync committee fix as soon as possible (Prysm)
- Justin to post a PQ registration update (EIP-8483 vs EIP-8148) to ETH R&D Discord after the CL breakout, decision or not (Justin Traglia)
- Kev to check with Emil on a new leanVM release incorporating the 160-bit security bump (Kevaundray Wedderburn)

Targets:
- Hoodi Glamsterdam fork: Dec 15, 2026 at 19:12 UTC (epoch 143,616)
- Glamsterdam mainnet: Jan 26, 2027 at 14:40 UTC (epoch 505,600, slot 16,179,200)
- consensus-specs stable mainnet release after successful Hoodi upgrade tomorrow
- hegota-devnet-1 targeting Friday (Dec 18), after the workshop; scope finalized at the workshop
- hegota-devnet-2 to carry final frames spec + benchmarked gas values (timeline TBD)

## 2026-12-11 — PQ-CL Breakout #9 - December 11, 2026

Folder: `sources/calls/pqcl/2026-12-11_009/` — transcript: yes, summary: yes

Decisions:
- [01:40:03] Decide on Tuesday, December 15 between (A) mass consolidation via new PQ registration contract fields and (B) EIP-8148 custom sweep in Heze with a simple contract

Highlights:
- [00:05:22] pq-devnet-2 ran gossip-sub on 186 nodes; the same setup is now running Woof (devnet 3), with Woof + announce-and-pull (wap) next; the three runs will determine the networking stack
- [00:09:11] Slow nodes struggling on gossip-sub and Woof; Kamil proposes announcing to only ~4-6 peers per 50ms round instead of every peer; needs client implementation
- [00:56:37] Next PQ Gasper devnet (Heze-based, XMSS sig down from 2.2 KB to 1.8 KB) and a PQ Orbit devnet both aimed for next week; Justin suggested pq-devnet-5/6, Barnabas will pick the names
- [00:16:00] Francesco cleaned up the PQ Orbit spec and wants more reviewers; Justin would like to decide at the December 22nd ACDC (implying a devnet before then), Barnabas called that too rushed
- [00:23:36] Justin's main concern is mass consolidations at the fork: incentivizing them, how many are enough for I-star, edge cases like exiting early around the exit churn
- [00:58:58] PQ Orbit devnet to keep 65k validators with a mix of 32 ETH and 2048 ETH balances; Potuz prefers orbit genesis to avoid the fork-consolidation complexity
- [01:01:58] Spec sets CORE_SIZE=6144, ORBIT_SIZE=2048 (8k active); no aggregation — signatures concatenated; Potuz wants at least 3-4 attestations per block for liveness
- [00:24:28] Two options debated: (A) add target pubkey + sweep threshold fields to the EIP-8483 registration contract now (Potuz, consensus-specs PR 5987); (B) add EIP-8148 custom sweep to Heze and keep the contract simple
- [00:34:22] Potuz: contract API must be frozen next week — downstream pools and key-generation tooling are blocked; CL semantics also need freezing
- [01:10:31] Ignacio proposed adding the fields to EIP-8483 and removing the leaf-0 constraint; Dima and Barnabas then argued for EIP-8148 in Heze instead, so it stayed open
- [00:13:27] Obol (Oisin): MPC protocols for XMSS now look viable (Stanford/Dan Boneh and Project 11 papers); trust-minimized middleware approach similar to BLS DVT feasible; FYI only, not on critical path

Action items:
- Kamil to share the Woof announcement-restriction commit in the PQCL Discord; client teams (even just Lighthouse to start) to roll it out on the running pq-devnet-3 (Kamil Salakhiev / CL client teams)
- Barnabé to write up the two options (contract fields + mass consolidation at the fork vs. EIP-8148 in Heze + simple contract) by Monday; decision on Tuesday (Barnabé Monnot (write-up), Dima Gusakov / Lido (EIP-8148 option))

Targets:
- PQ registration contract API frozen — decision Tuesday, December 15
- Next PQ Gasper devnet and a PQ Orbit devnet both up sometime next week

## 2026-12-10 — ACDC #193 - December 10, 2026

Folder: `sources/calls/acdc/2026-12-10_193/` — transcript: yes, summary: yes

Decisions:
- [00:11:23] Glamsterdam Mainnet date unchanged at January 26, 2027; Lido's one-week delay request declined
- [00:23:51] Agreed in principle to limit/disable attester slashings shipping with Glamsterdam; exact cap TBD; EIP to be written
- [00:34:08] DFI for Hegota: EIP-7805 (FOCIL), EIP-8334 (Bundled Attestation Propagation), EIP-8383 (Reduce CL Block Retention), EIP-8411 (Fast Execution Payload Broadcast)
- [00:56:05] SFI for Hegota: EIP-8015 (Remove deposit/eth1data fields), EIP-8365 (Disallow new 0x00 validators, burn post-fork deposits); EIP-8483 (PQ Material Registration) moved straight from PFI to SFI
- [01:03:54] I* upgrade named Izar
- [01:35:32] Next ACDC: Tuesday December 22, 14:00 UTC; ACDC and ACDE may each take cross-layer decisions

Highlights:
- [00:06:03] Glamsterdam Mainnet date stays Jan 26; Lido's request to push to Feb 2 rejected
- [00:11:46] Soft fork to limit attester slashings agreed in principle; to ship with Glamsterdam as default-on flag; EIP needed; number (0/512/other) TBD
- [01:03:54] I* (CL) upgrade named Izar; EL half still unnamed
- [00:33:52] EIP-7805 (FOCIL): DFI — champions withdrew support
- [00:34:14] EIP-8015 (Remove deposit/eth1data fields): remains SFI
- [00:41:19] EIP-8148 (Custom sweep threshold): remains CFI pending decision on 0x01 validator fate
- [00:47:44] EIP-8334 (Bundled Attestation Propagation): DFI — champion withdrew; EIP-8365 (Disallow new 0x00 validators): SFI, burn deposits post-fork; EIP-8383 (Reduce CL block retention): DFI; EIP-8411 (Fast Execution Payload Broadcast): DFI — champion withdrew; EIP-8483 (Post-Quantum Material Registration): straight from PFI to SFI; EIP-8433 (Retire 0x00 Validators): not PFI'd — handled at Izar
- [01:05:58] PQ-DC ruled out for near-term; choice is between PQ Gasper (needs leanVM) and PQ Orbit (dependency-free, smaller attester set + orbit rotation)
- [01:08:38] XMSS signatures now 1.8 KiB (down from 2.2 KiB); without leanVM aggregation, block size forces attester set cap ~4K–16K validators
- [01:12:10] leanVM spec expected extremely solid by Jan 31 per Tom Wambsgans; Rust prover ~10K LoC and the main risk; Rust verifier formally verified in one day of agent work
- [01:23:50] No decision today: PQ Orbit and PQ Gasper paths both stay open; Mark proposed vibe-coded devnets ASAP; decision later, pending specs/simulations
- [01:27:06] ACD Urgent Mode proposed: single ACD can make cross-layer decisions; faster testnet/mainnet scheduling; not yet activated
- [01:34:22] ACDC and ACDE stay primary for their layers but either may take decisions for the other layer, at the start of the call (Ansgar also proposed ACDT)
- [01:35:32] Next ACDC moved to Tuesday December 22 at 14:00 UTC (replacing Christmas Eve slot)

Action items:
- Write EIP for attester slashing limit (soft fork); agree on cap number before year-end (Potuz / client teams)
- Discuss timelines for the next round of PQ devnets at tomorrow's PQ-CL breakout (Barnabas / PQ-CL breakout)

Targets:
- Glamsterdam Mainnet — January 26, 2027
- hegota-devnet-0 launch on consensus-specs Beta 6 / leanVM 0.23.0-beta.3 — December 11, 2026 (tomorrow)
- Next ACDC — Tuesday December 22, 2026 at 14:00 UTC

## 2026-12-09 — Encrypt The Mempool #13 - December 9, 2026

Folder: `sources/calls/etm/2026-12-09_013/` — transcript: yes, summary: yes

Highlights:
- [00:10:02] EIP-8491 splits key publishers into trusted/untrusted sets; trusted-set transactions execute first, shielding them from optionality attacks by untrusted publishers
- [00:11:46] Trusted key publisher list determined by validator-set vote; untrusted publishers and 'victimless' optionality remain unaddressed limitations
- [00:13:36] skas raised leanSEAL as alternative/complement to Lucid; Lucid's dependency on inclusion lists noted; Lucid authors unavailable (focused on PQ work)
- [00:16:50] brainbot received DAO Security Fund grant to advance encrypted mempools: threat model, economic analysis of key withholding, test vectors, and independent security review
- [00:18:40] Independent security reviewer sought — ideally a core dev or researcher; financial compensation available; contact Jannik if interested
- [00:19:28] Dhanush (EIPsInsight) offered in chat to track the CL spec and EIP-8491 on a public page and chart the sandwich data; Lucid dashboard at eipsinsight.com/lucid
- [00:21:15] Lucid's key publisher abstraction is broadly PQ-safe; sealed-ticket signatures need minor update to match Ethereum's PQ authentication mechanism when finalized
- [00:22:16] Gottfried: ticket authentication (likely via frame transactions) is orthogonal to Lucid, so Lucid itself is essentially PQ-safe; switching its auth is the obvious change
- [00:08:25] Low attendance; most regular participants focused on PQ work; working group continuing to avoid dormancy
- [00:16:27] No updates on consensus-specs PR #5403 (EIP-8184 CL spec, draft, no updates since 2026-09-14) or Besu EL prototype

Action items:
- Reach out to Jannik if able to provide independent security review of EIP-8491 (compensation available) (Core devs / researchers)
- skas to investigate leanSEAL and raise comparison with Lucid authors (skas)

## 2026-12-08 — PQ-EL Breakout #1 - December 8, 2026

Folder: `sources/calls/pqel/2026-12-08_001/` — transcript: yes, summary: yes

Decisions:
- [01:19:44] SETSELFDELEGATE (EIP-7851) replaces SETCODEFROM (EIP-8298) as the candidate path for the next devnet; Hegota ratification expected at Thursday's ACD
- [02:10:26] bogota-devnet-3 skipped; next devnet is cross-layer hegota-devnet-0
- [02:24:48] EIPs PR 12858 (ban DELEGATECALL/CALLCODE to SETSELFDELEGATE) not included in hegota-devnet-0; top of the list for ecosystem input before devnet 1
- [02:45:08] EIPs PR 12862 (8151: let a rejected account vouch for single signatures) accepted into hegota-devnet-0, unless there is major objection on Discord within 24h
- [02:52:20] SELFDESTRUCT refund restore and TCREATE not in hegota-devnet-0

Highlights:
- [00:19:15] Goals: make the decisions that unblock devnets, and work toward a finalized Hegota scope by ACDE on Thursday, December 17
- [02:10:05] bogota-devnet-3 skipped; next devnet is cross-layer hegota-devnet-0. Potuz: Lodestar already has an image, Prysm has three open PRs to squash into a branch
- [02:07:50] marc (chat): EIP-7851 was DFI'd from Hegota in September; can add reverting that to Thursday's ACD agenda
- [00:20:57] Kev: leanSPHINCS parameters expected internally final tomorrow, auditor outreach starting tomorrow/Thursday, final freeze Friday; core devs can assume no further changes
- [00:47:06] Toni: with SETSELFDELEGATE, frames' default account only does migration (a SETSELFDELEGATE branch plus an ECDSA branch for EOAs); key management, upgradability and ERC standards move to wallets
- [01:19:44] SETSELFDELEGATE (EIP-7851) chosen over SETCODEFROM (EIP-8298) as the candidate path because of SETCODEFROM's unknown unknowns; no veto; to be vetted immediately and likely ratified for Hegota at Thursday's ACD
- [01:21:33] Jochem (chat): SETSELFDELEGATE could later become SETCODEFROM as the same opcode, activated for non-delegated accounts (frangio's idea); to discuss async on Discord
- [01:32:04] Etan's tree-hash/SSZ proposal for frames (EIPs PR 12845, Keccak-based): per-field Merkle proofs and fields that can be added or dropped across forks without new tx types
- [02:06:53] Whether the next devnet includes SSZ frames will be decided async on Discord tomorrow; candidate is PR 12845 switched to standard SHA-256 SSZ (no divergence from the CL). Justin (Besu) skeptical; Nethermind, ethrex in favor
- [02:56:15] Verify-frame gas stays at 100k for now: Jochem wants worst-case mempool benchmarks before raising it to 200k–300k; decision taken offline, not tied to devnets
- [02:26:19] Carlos: 8151's impact is broader than it looks (non-upgradable 2-of-3 multisigs, Optimism fault proofs, hardcoded gas); findings at github.com/ethereum/pq-chain-analysis
- [02:30:19] Toni: ~1,000 multisigs could lock funds if a signer migrates and ecRecover stops working for them
- [02:31:11] Toni's mitigation (EIPs PR 12862): the upgraded account PQ-authorizes a hash into transient storage, which ecRecover checks before rejecting; accepted into hegota-devnet-0 unless clients object on Discord within 24h
- [02:46:43] Milos: ~3,000 ephemeral contracts a day self-destruct on mainnet (deposit addresses); asks to restore the SELFDESTRUCT refund (EIPs PR 12249)
- [02:52:20] Refund restore and TCREATE both out of hegota-devnet-0; clients to look at feasibility for devnet 1. Ben and Justin would rather do TCREATE than change 8037's rules

Action items:
- Coordinate the final SSZ frames PR version today, so everyone decides on the same version async on Discord tomorrow (Etan (Nimbus), lightclient)
- Review Toni's ecRecover mitigation (EIPs PR 12862); object on Discord within 24h or it stays in hegota-devnet-0 (EL client teams)
- Get external input ASAP on 8151's ecRecover impact and on whether Hegota needs a mitigation (Outreach / stakeholder leads; CPerezz (pq-chain-analysis))
- Check whether the SELFDESTRUCT refund adjustment could fit in the fork, for devnet 1 (EL client teams)
- Add reverting EIP-7851's DFI to Thursday's ACD agenda (marc | wolovim)

Targets:
- leanSPHINCS parameter freeze — Friday, December 11, 2026
- SSZ frames decision for the next devnet — Discord, Wednesday, December 9, 2026
- hegota-devnet-0 (cross-layer) — end of this week
- Finalized Hegota scope — ACDE, Thursday, December 17, 2026
- Next PQ-EL breakout — Tuesday, December 15, 2026

## 2026-12-08 — PQ-CL Breakout #8 - December 8, 2026

Folder: `sources/calls/pqcl/2026-12-08_008/` — transcript: yes, summary: yes

Highlights:
- [00:06:47] PQ devnet 2 launched today; early missing slots were a setup issue, now resolved; some orphan blocks not yet explained; Sam analyzing, wants it kept up at least 12 hours
- [00:09:23] Kamil: fewer than 4 aggregates per subnet in practice — an early aggregator covers all subnet signatures and later aggregators send nothing, so the worst case isn't exercised; Justin: working as intended with staggered aggregation
- [00:11:53] Mark: initial bandwidth results show capped nodes with ~200ms delay at 8 committees per slot; 16-committee geometry (most stressful) runs next
- [00:13:52] Francesco's PQCL FastPath: drop leanVM aggregation and fancier networking; only the top-N validators by stake (e.g. 16K) attest; the rest still propose, join the PTC and get most of their rewards until leanVM ships
- [00:17:49] Optional one-time consolidation at the fork: validators sharing a withdrawal credential register the same PQ pubkey and are merged, using PQ registration as the forcing function
- [00:20:40] Greg K (Lido): PQ registrations were planned for 0x02 only, but CSM validators are 0x01; registration steps and milestones need fleshing out soon
- [00:25:15] Oisin: raising max EB is the biggest lever; top 30 operators run 66% of validators and 73% of stake, while 7,252 small operators hold 3.4% of stake
- [00:27:16] Potuz: removing aggregates raises serious fork-choice issues — a 1MB block fits one attestation for 16K validators, but healing forks needs 3–4; doubts >5K validators without deep P2P changes
- [00:51:39] Potuz supports FastPath and forking post-PQ ASAP without leanVM, but sees the staking-landscape change as the biggest danger (CSM operators would be gone)
- [01:01:44] Potuz: slashing to be disabled for attesters but kept for proposers; knows of no strong low-stake fork-choice attack without colluding proposers
- [00:31:07] Barnabé: every blocker to a fast PQ transition has fallen away so far; argues against blocking the PQ transition on leanVM
- [00:56:32] Justin proposes keeping PQ Gasper the default while FastPath gets its own spec branch and maybe devnets; consider switching if it looks feasible in about a week
- [00:57:11] Barnabé estimates FastPath reaches mainnet at least a quarter sooner than waiting for leanVM
- [00:57:46] Ben: give the community a genuine choice between PQ Gasper and FastPath with timelines attached, rather than strong-arming a drastic change
- [01:06:27] danny: assume the threats are real and compounding; move on extremely accelerated timelines. Ben's counterpoint: don't gut the validator set so far that Ethereum isn't worth defending
- [01:08:35] When to decide is open: ACDC in two weeks falls on Christmas Eve; options are next week's PQCL (Tue Dec 15) or an irregular ACDC on Tue Dec 22; Potuz expects next week to present options rather than decide
- [01:17:32] Ansgar asked when CL clients can ship Hegota-0; Prysm says it's ready (PR open); Nimbus targets the agreed Friday on its trunk branch; today not feasible
- [01:19:12] Justin: likely consensus-specs release Thursday with the updated Heze spec for clients to test against
- [01:14:04] Tom aims to freeze XMSS (at least its shape) today, with a release; blog post timing isn't his call

Action items:
- Evaluate the FastPath specs, prototype it, and possibly launch a devnet (Justin Traglia / CL client teams)
- Determine the maximum CL block size broadcastable in time (and whether chunking is needed) and how attestation propagation changes without aggregates (P2P researchers)
- Write up the FastPath proposal and widen community consultation (Caspar, Barnabé Monnot, Francesco D'Amato)

Targets:
- consensus-specs release with updated Heze spec — Thursday, December 10, 2026
- Hegota-0 devnet launch — Friday, December 11, 2026

## 2026-12-07 — ACDT #106 - December 7, 2026

Folder: `sources/calls/acdt/2026-12-07_106/` — transcript: yes, summary: yes

Decisions:
- [00:38:36] First joint CL+EL Hegota devnet to launch this week (target Friday)
- [00:40:06] First joint devnet scoped to PQ-minimal EIPs: EL 8141, 8298 (or an alternative, still debated), 8151; CL pre-registration (8483), forbid 0x00 credentials, eth1 data removal (8015)
- [01:00:54] Consolidation churn increase decision deferred to ACDC Thursday
- [01:06:47] Disable-slashing discussion deferred to ACDC Thursday; Prysm has an open PR adding an opt-in flag

Highlights:
- [00:12:18] Prysm found critical bug; release today or tomorrow
- [00:12:24] ethlambda v2.0.1 and Reth Hoodi release today or tomorrow
- [00:13:07] Grandine already released (3.0.0-rc.5); blog post to be updated today for Grandine, tomorrow once Reth and Prysm are out
- [00:14:00] Specs soft-freezing today; signature size roughly 5.7 KB (parameters may still tweak), 144-bit security, single-layer XMSS
- [00:15:13] Solidity verifier ~400K gas if deployed before H-star; Ledger Nano S keygen ~50s, signing ~20s
- [00:15:50] Previously 8 KB at 128-bit; reduced to 5.7 KB at 144-bit via single-layer decision
- [00:19:09] Broad support for removing all non-PQ EIPs from the next EL devnet; focus on 3 EIPs: 8141, 8298 (or an alternative), 8151
- [00:21:42] Fork timing debated without agreement: Kev called April reasonable, Potuz wants to aim for March so mainnet is in April, Ansgar said end of Q1 only works with 2–3 tiny EIPs, otherwise May–June
- [00:37:13] Potuz's CL minimal scope: pre-registration contract (8483), forbid 0x00 BLS withdrawal credentials, remove eth1 data (8015)
- [00:38:36] First joint CL+EL Hegota devnet targeting this week (Friday); Barnabas to publish HackMD spec
- [00:40:48] FOCIL not formally removed from Hegota ("not official till Thursday"); Kev: still a headliner, but let's not work on it
- [00:57:06] Francesco proposes ~1.5x consolidation churn increase in Glamsterdam to accelerate 0x02 validator migration
- [00:59:30] Potuz suggests aggressive consolidation increase in Hegota instead to avoid risking Glamsterdam
- [01:01:17] Barnabas: any config change must also apply to Hoodi, not mainnet-only
- [01:02:47] Ansgar proposes soft fork to disable slashings; Prysm already has opt-in PR open
- [01:06:20] Fredrik (chat): ship as a flag now, default in a client release right after Glamsterdam; discuss at ACDC Thursday
- [01:08:19] Toni presented options: SETCODEFROM as is, SETCODEFROM integrated with frames, or a minimal set-key pointer plus PQ key in storage
- [01:21:48] lightclient: set key and set self-delegate are not mutually exclusive; EOA-only wallets need the first, existing smart-account stacks the second
- [01:23:41] Carlos: SETCODEFROM is superior but carries unknowns; if it can't be finalized without delaying frames, choose the least invasive alternative
- [01:28:17] Ansgar: devnet 3 choice should not be treated as final; a validation round with wallets is needed afterwards
- [01:32:41] Carlos: 8151 analysis shows hardcoded gas prices and return-zero behavior will break non-upgradeable contracts with TVL
- [01:37:29] lightclient: gas repricing is the confirmed problem; behavior change (return value) may be adjustable
- [01:38:28] Stefan: keep the minimal PQ set, 8151 included, in devnet 3 for now; whether 8151 ships stays open for tomorrow's breakout
- [01:43:42] Etan (Nimbus) proposes SSZ tree hashes for the 8141 signing hash (EIPs PR 12845); EPF has implemented similar SSZ proposals; should be decided early

Action items:
- Publish HackMD spec for first joint CL+EL Hegota devnet (this week) (Barnabas / Stefan Starflinger)
- Invite wallet devs to the PQ-EL breakout call on December 8 (suggested in chat; Mislav agreed) (marc / wolovim)
- Review Etan's EIP-8141 SSZ tree-hash PR before tomorrow's breakout (EL teams)

Targets:
- PQ signature spec soft-freeze - end of day December 7, 2026
- SPHINCS Solidity verifier contracts - Wednesday December 9, 2026
- Joint CL+EL Hegota devnet (hegota-devnet-0) - this week (Friday, December 11, 2026)
- PQ-EL Breakout #1 - December 8, 2026 (SETCODEFROM vs alternatives, 8151 analysis, tree hash)

## 2026-12-04 — PQ-CL Breakout #7 - December 4, 2026

Folder: `sources/calls/pqcl/2026-12-04_007/` — transcript: yes, summary: yes

Decisions:
- [01:14:21] Single-layer XMSS tree adopted for devnet 3 and forward; double-layer dropped
- [01:38:04] Devnet 3 spec: single-layer XMSS (2^32 lifetime), Woof v1, slot-indexed leaf checks removed
- [01:14:16] Slot-index / leaf-index enforcement removed from attestation validation; DVT operators may use arbitrary leaf counters

Highlights:
- [00:06:57] PQ devnet 2 readiness: Lighthouse (image published), Prysm (waggle branch pushed), ethlambda (CL metrics merged on pq-devnet-1 branch)
- [00:06:45] Barnabas proposed 2 additional devnets on Tuesday for Waggle and Waggle announce-and-pull; clients targeting readiness by then
- [00:10:20] ethlambda missing CL metrics per Mark; ethlambda confirmed fix merged; Mark to run agent review before devnet 2 launch
- [00:14:59] Kamil froze the Woof spec commit (Waggle proofs propagation); Teku and Lighthouse reported fine with the wire format; frozen unless critical objections raised
- [00:19:24] Potuz recommends: make the Heze branch the actual registrations/ETH1-data fork; put I-star PQ specs under specs/_features/<EIP> on master
- [00:20:21] Justin: will remove FOCIL from Heze and add PQ pre-registrations ahead of next Thursday; will rebase PQ specs on top of Heze after those changes
- [00:41:22] Tom: single-layer XMSS gives ~2x faster aggregation slightly above MTU (~1,500 bytes) or 25% faster at sub-MTU (~1,200 bytes)
- [00:44:26] Kamil: slightly above vs below 1 MTU matters little on QUIC streams; Csaba cautioned against sitting just above MTU without reason
- [01:38:04] Devnet 3 spec changes: single-layer XMSS tree with 2^32 lifetime, Woof v1 (implies Waggle v1), removal of slot-indexed leaf enforcement
- [01:46:48] Potuz: signature scheme must be finalized within ~1 week; PQ deposit contract needs auditing before Hegota; this is the critical bottleneck
- [01:15:30] DVT (Obol): single-layer survivable if PQDC later fixes rekeying economics; rekeying via consolidations would sacrifice ~22 ETH for a Lido-sized operator (rough estimate)
- [01:07:28] Potuz: in-protocol key rotation via new execution request is trivial to implement and preferable to consolidation path; not needed for I-fork
- [00:53:04] DVT leaf-index freedom: protocol should not enforce leaf-index/slot synchronization for attestations; DVT operators free to use any counter
- [00:33:43] Potuz proposed: condition PQ fork on finalized checkpoint being ≥ scheduled epoch − 2, preventing reorgs and surround slashings across the fork
- [00:38:42] Justin flagged gossip complexity at PQ fork boundary: state used for gossip validation may hold BLS keys while messages carry XMSS signatures

Action items:
- Emil to post XMSS signature size vs. aggregation performance numbers (1KB / 1200b / 1500b options) to Discord (Tom Wambsgans (Emil))
- Mark to publish telemetry spec v0.6 today; all CL clients upgrade their pq-devnet-2 branch to v0.6 before Tuesday launch (ethDreamer (Mark) + all CL client teams)
- Finalize XMSS signature scheme parameters by next ACDT to unblock PQ deposit contract audit (Potuz's ask) (PQ-CL working group)

Targets:
- PQ devnet 2 + Waggle devnets — Tuesday, December 8, 2026
- Devnet 3 — single-layer XMSS, Woof v1; timing TBD (in a week or a couple of weeks)

## 2026-12-03 — ACDE #250 - December 3, 2026

Folder: `sources/calls/acde/2026-12-03_250/` — transcript: yes, summary: yes

Decisions:
- [00:11:26] Glamsterdam mainnet target: January 26, 2027 (epoch 505600), contingent on clean Hoodi fork
- [00:35:46] All 6 EL clients prefer removing FOCIL from Hegota; the formal decision is for ACDC next week
- [01:35:22] SETCODEFROM (EIP-8298) kept in bogota-devnet-3 scope; no changes to devnet-3 scope today
- [01:36:01] PFI for Hegota: EIP-8456 (CALLSTATUS), reservoir introspection opcode, EIP-1930 (STRICTCALL)
- [01:39:15] Final Hegota scope to be decided at ACDE in two weeks (December 17)

Highlights:
- [00:10:00] Hoodi fork December 15; missing Reth (EL) and Prysm/Grandine (CL) releases
- [00:11:26] Glamsterdam mainnet penciled in January 26, 2027 (epoch 505600); confirmed post-Hoodi success
- [00:15:03] FOCIL champions (Thomas/soispoke and Jihoon) withdrawing support for FOCIL as Hegota headliner; citing concrete classical cryptography threats from frontier AI labs
- [00:20:43] Justin Drake: credible classical attack on elliptic curves; EF announcement expected within hours
- [00:35:46] All 6 EL clients (Geth, Nethermind, Besu, Erigon, ethrex, Reth) aligned: FOCIL removed from Hegota; formal decision deferred to ACDC next week
- [00:49:51] No timeline agreed: views ranged from end of Q1 (ethrex, Nethermind if minimal) to May/June (lightclient, Erigon); no team positions yet, so scope decisions deferred
- [01:25:36] bogota-devnet-3 targeting Monday as-is; SETCODEFROM kept in scope to get more people engaged with it
- [01:17:31] leanSPHINCS parameters mostly but not fully frozen (George: better view next week); Nico: zcash chose a much smaller lifetime, slightly bigger hash output, pruning — being taken into account
- [00:56:51] EIP-8151 (ecRecover restriction) contentious: CPerezz and Maria warn it could lock funds and is too last-minute for March; Nico and Mislav pushed back; no decision
- [01:30:29] EIP-7851 (Code-Controlled EOA Delegation) raised as a simpler alternative to SETCODEFROM (EIP-8298); to be debated at Tuesday breakout
- [01:35:58] Three late Glamsterdam-feedback EIPs PFI'd for Hegota: EIP-8456 (CALLSTATUS), reservoir introspection opcode, EIP-1930 (STRICTCALL)
- [00:09:01] Toni Wahrstaetter (@nerolation) and Marc (@wolovim) joining as ACDE co-facilitators
- [01:04:26] Chat only (agenda misc item, not reached): Will Corcoran's proposal to make every Thursday call a combined ACDE+ACDC drew several ➕
- [01:07:29] Tuesday PQ EL breakout call scheduled (2 hrs, same slot as the PQ CL breakout); goal: arrive at ACDE in 2 weeks with a concrete Hegota plan to ratify

Action items:
- CL teams: post Heze (CL) scope thoughts on Ben's R&D Discord post by Tuesday ahead of ACDC (CL client teams)
- EF cryptographers (Nico, George): bring answers as concrete as possible on leanSPHINCS parameter freezing to Tuesday breakout (EF cryptography team)
- Come prepared Tuesday on: (1) non-PQ frame bundle EIPs fate, (2) SELFDESTRUCT/TCREATE, (3) SETCODEFROM vs EIP-7851 (All EL teams)

Targets:
- Hoodi fork — December 15, 2026
- Glamsterdam mainnet — January 26, 2027 (epoch 505600)
- PQ EL breakout call — Tuesday, December 8, 2026 (2 hrs, same slot as the PQ CL breakout)

## 2026-12-02 — P2P Networking #12 - December 02, 2026

Folder: `sources/calls/p2p/2026-12-02_012/` — transcript: yes, summary: yes

Decisions:
- [01:23:28] No gossip-sub for PQ proof propagation; new protocols to be built on top of Waggle (reconfirming the Mumbai agreement)
- [01:29:00] WOOF is the name for the proof aggregation broadcast protocol; v1 technique selection deferred to follow-up call on December 3

Highlights:
- [00:04:27] Silver consensus client uses custom P2P stack (no libp2p): tile-based single-threaded architecture, zero-copy gossip via ring buffers, quinn-proto QUIC only
- [00:20:08] Multi-message UDP send (128 datagrams/syscall) vs Quinn's single send is the dominant performance difference; vlad may PR fix upstream to Quinn
- [00:23:10] PQ attestation aggregates: ~2.4 KB signature, ~250 KB proof per aggregator; 16 committees × 4 aggregators = up to 64 proofs to propagate per slot
- [00:41:39] WOOF protocol: segment proof into 64 chunks (~3 KB each), push to 2 peers for first 250 ms, then announce-only every 50 ms; designed on top of Waggle
- [00:46:57] Simulations (4K peers, 32K validators): announce-and-pull used much less bandwidth than WOOF and was not much slower; adversarial/withholding scenarios not yet tested
- [01:03:19] jxs: confusion in PQ calls stems from mixing transport-layer concerns (Waggle vs gossip-sub) with application-level techniques (segmentation, announce-pull); need clearer layering
- [01:23:28] No objections: no gossip-sub for proofs; build new protocols on top of Waggle; proof protocol name is WOOF
- [01:36:29] seacast agenda item deferred; Csaba still wants to present it on a later call
- [01:31:30] Daniel Knopik (chat): the new earlier timeslot drew strong attendance compared to earlier calls

Action items:
- Kamil to open PR in networking specs repo with WOOF spec description for review by CL teams (Kamil Salakhiev)
- Follow-up call tomorrow (same time) to compare simulation data (WOOF vs announce-and-pull vs segmented-announce-pull) and decide WOOF v1 techniques before Friday PQ CL call (Kamil Salakhiev, Csaba, all interested parties)

Targets:
- WOOF v1 technique decision — December 3, 2026 (follow-up call)
- WOOF v1 spec announced to PQ CL call — Friday, December 4, 2026
- PQ devnets with proofs broadcast — start this week, or next week at the latest

## 2026-12-01 — PQ-CL Breakout #6 - December 1, 2026

Folder: `sources/calls/pqcl/2026-12-01_006/` — transcript: yes, summary: yes

Decisions:
- [00:20:36] Adopt rotating committee geometries and common client instrumentation spec for devnet-2; validate on devnet-1 first this week
- [00:57:34] No final decision on XMSS key layers: leaning toward DVT-friendly two-layer; to be settled within 2–3 months, before pre-registrations freeze
- [01:12:26] Target end of January 2027 for PQ Gasper vs. PQDC decision; contingent on devnet-2 measurement results
- [01:18:49] No call tomorrow; next PQ-CL call scheduled Friday; networking also to be discussed on a networking call tomorrow

Highlights:
- [00:05:56] pq-devnet-1 stable; 10,465 validators, 23 nodes; a new vibe-coded client drained the faucet and made deposits — permissioned deposits planned for future devnets
- [00:06:39] devnet-1 running a stable ~200 transactions and 6–10 blobs/block; blobs still use KZG proofs, not hash-based
- [01:28:57] pq-devnet-2 targeting Tuesday, December 8; 65,000 validators, ~200 nodes (80% supernodes/500 keys, 20% home-node style); est. $40K/month — run for 2 days only
- [00:08:15] ethDreamer proposes common client measurement spec (github.com/ethDreamer/pq-measurement-spec) and rotating committee geometries across 4 configurations per devnet to baseline gossipsub before testing Waggle/seacast
- [00:34:51] Rotating committee geometry: 8-epoch intervals per geometry, ~3 rounds/day; hard-coded but could be made configurable; prototyped in Lighthouse
- [00:21:08] Goal: instrument every node via Xatu for precise propagation/proving/merging measurements; Prysm already supports OTLP; other clients asked to implement measurement spec before devnet-2
- [00:35:48] Three protocols under comparison: Announce-and-pull (over Waggle), Woof/segmented broadcast (over Waggle), seacast (over Waggle, with gossipsub bindings); Woof and announce-and-pull may share codebase via config flag
- [00:36:43] Kamil simulation (32K validators/4K nodes): announce-and-pull latency similar to Waggle segmentation with staggering; GossipSub as-is fails in Csaba's simulations at ~800K validators, overflows into next slot
- [00:51:15] Potuz: changing networking stack takes years to test/deploy (Teku example); only justify if measurements prove necessity — ship PQ with GossipSub if feasible, change later
- [00:57:34] Leaning toward DVT-friendly multi-layer XMSS (two-layer approach, EIP-8450 per chat); Potuz formerly opposed, now convinced; two-layer approach makes MPC key-gen tractable (~hours–days vs. weeks for single-layer 2^32)
- [01:01:23] Oisin: MPC hashing costs ~5 Mbps continuous per key; 100+ keys ≈ 500 Mbps sustained; two-layer to 2^16 leaves takes hours to days, single-layer 2^32 weeks or longer per key
- [01:06:07] Tom: single-layer 2^16 DKG ≈ 100 GB bandwidth, lasts ~1 year of attesting; Han notes number excludes additional duties overhead — final cost slightly higher
- [01:09:50] New key derivation ERC (ethereum/ERCs PR 2214) merged; replaces BLS seed for VRF/XMSS derivation; Barnabas targeting inclusion in devnet-2; audit need flagged but cryptographers absent
- [01:23:30] Discussion, no decision: Hegota (next CL fork) to consume PQ pre-registrations alongside Frames on EL; Potuz and Mark prefer shipping the full PQ transition (Gasper or DC) as a fast-follow fork rather than on the regular cadence
- [01:12:26] Decision on PQ Gasper vs. PQDC targeted by end of January 2027; requires devnet-2 measurement data first
- [01:13:41] If PQ Gasper looks infeasible, Justin wants a PQDC devnet before final decision — Barnabas says unrealistic this year; aim for January/early February

Action items:
- All CL client teams: implement measurement spec PRs and rotating committee geometry change before devnet-2 (All CL client teams)
- Networking teams (Kamil, Csaba, Vlad): publish shared spec for all three protocols and cross-check simulations; write-up targeting next call (Friday) (Kamil Salakhiev, Csaba, vlad)
- Merge master into PQ branch, generate tests, and provide to clients before devnet-2 commit selection (Justin Traglia)

Targets:
- pq-devnet-2 launch — Tuesday, December 8, 2026; 65K validators, rotating committee geometries, full instrumentation
- PQ Gasper vs. PQDC decision — end of January 2027

## 2026-12-01 — FOCIL Breakout #48 - December 1, 2026

Folder: `sources/calls/focil/2026-12-01_048/` — transcript: yes, summary: yes

Decisions:
- [00:18:27] FOCIL + frames devnet scope limited to self-paid frames only (no shared paymasters) as the initial milestone
- [00:56:03] Marc to close the EIP-8369 (VOPS Profiles) Profile 2 PR; FOCIL + frames rules folded into EIP-7805 as a dedicated section

Highlights:
- [00:07:08] EIP-7934 size discrepancy fix: EL adds check that missing IL tx won't push payload over size limit; CL unchanged
- [00:11:49] EIP-8279 (CFI for Hegota) would make size check cleaner; current fix is a stopgap but still needed even with 8279
- [00:13:22] Paweł prefers FOCIL reference existing tx validation rather than redefine it; acknowledged as spec style issue only
- [00:16:52] Target: FOCIL + self-paid frames only (Profile 2 subset); removes shared-paymaster invalidation complexity for initial devnet
- [00:32:34] Teku: FOCIL-frames devnet-0 branch running local interop with Nethermind on spec Beta 5 + execution-apis PR #960
- [00:34:53] Lodestar interop with Nethermind working (chat); Lodestar also partially interoping with Teku; Besu merged FOCIL+frames work
- [00:55:14] Goal: stable FOCIL + self-paid frames section in EIP-7805 (closing EIP-8369 PR) before frame specs finalize, to avoid FOCIL blocking Hegota
- [00:38:22] Thomas: FOCIL works independently of the PQ Gasper vs PQDC choice; pseudo-random includer selection and IL bandwidth (~1 blob/slot) are the only CL dependencies
- [00:40:30] Post-aggregation: naive worst case is one recursive proof per IL; mitigations include fewer committee members, 1-slot delayed enforcement, or smoothing bandwidth over slots
- [01:01:54] Speccing FOCIL on PQDC deferred; PQ Gasper spec still too unstable to build on top of

Action items:
- Review EIP PR #12723 (FOCIL size-check fix for EIP-7934) (All FOCIL contributors)
- Compress frames Profile 2 work into a single section of EIP-7805; close EIP-8369 PR (soispoke + Marc)

Targets:
- EIP-7805 self-paid frames section draft ready within ~1 week; review at FOCIL Breakout #49

## 2026-11-30 — ACDT #105 - November 30, 2026

Folder: `sources/calls/acdt/2026-11-30_105/` — transcript: yes, summary: yes

Decisions:
- [00:14:11] Daisugi devnet-0 to be sunset (lacks EIP-8037 and Glamsterdam EIPs)
- [01:10:20] PROOF frame (EIPs PR #12714) selected as the frames design for bogota-devnet-3
- [01:19:12] bogota-devnet-3 takes the breaking SETCODEFROM update (EIP-8298 per EIPs PR #12716): code change deferred to end of transaction or frame, no DELEGATECALL/CALLCODE
- [01:31:32] TCREATE deferred to the top of the list for bogota-devnet-4; ACDE to decide scope on TCREATE and SELFDESTRUCT removal

Highlights:
- [00:07:16] Hoodi Glamsterdam fork scheduled: Dec 15, 2026 at 19:12 UTC (epoch 143616)
- [00:14:11] Daisugi devnet-0 to be sunset; doesn't include EIP-8037 or Glamsterdam EIPs
- [00:11:38] bogota-devnet-3 scope: PROOF frame + updated SETCODEFROM; keep changes slim
- [00:12:50] Stefan: keep aggregation out of the bogota devnet series until its Hegota inclusion is confirmed; separate PQ EL devnet proposed
- [01:31:32] TCREATE deferred to the top of the list for bogota-devnet-4; ACDE to make the scope decision on TCREATE and SELFDESTRUCT removal
- [00:46:11] Four competing proposals (proof frame, signature list, claims list, hybrid) evaluated; converging on proof frame for devnet-3
- [00:49:27] Key concern: arbitrary data type in signature list creates edge cases; proof frame more forward-compatible with leanPCS and future schemes
- [00:56:29] Segregated witness discussed: beneficial for aggregation path and bandwidth, but adds complexity; not required for devnet-3
- [01:02:45] Transaction hash must remain stable after witness stripping/aggregation; signing hash as tx identifier discussed
- [01:13:59] EIP-8298 SETCODEFROM: cannot be called via delegatecall/callcode; code change applied at end of transaction/frame only
- [01:16:27] Specs still changing significantly; only Nethermind and ethrex currently support it; more client eyes needed
- [01:17:50] Interaction with SnapSync identified as open issue; needs paragraph in EIP
- [00:19:57] Felix (Geth) proposing unified EL+CL networking spec repo (ethereum/network-specs); merges devp2p and CL networking specs with version-based (not fork-based) organization
- [00:32:52] No objections to moving repo to Ethereum GitHub org; Felix to post thread in ETH R&D networking channel
- [00:38:47] Proposal to add mempool rule dropping ETH transfers to new accounts with insufficient gas for EIP-2780 state creation cost; no consensus reached, discussed async

Action items:
- Drop client release version links in AllCoreDevs Discord thread for Hoodi blog post (All client teams)
- Post thread in ETH R&D networking channel; move repo to ethereum/network-specs (Felix (Geth))
- Review and provide feedback on EIP-8298 SETCODEFROM spec (PR #12716); flag edge cases (All EL client teams)

Targets:
- Hoodi Glamsterdam fork: Dec 15, 2026 at 19:12 UTC
- One week to solidify SETCODEFROM specs; test release targeting start of next week
- bogota-devnet-3: PROOF frame + updated SETCODEFROM; launch targeting next week pending spec finalization

## 2026-11-27 — PQ-CL Breakout #5 - November 27, 2026

Folder: `sources/calls/pqcl/2026-11-27_005/` — transcript: yes, summary: yes

Decisions:
- [00:23:39] PQ specs considered stable; no changes needed to answer the PQ Gasper vs DC question
- [01:15:26] Friday PQ-CL breakout call removed; moving to 2 calls per week
- [01:22:51] Next devnet will add segmented broadcasting of aggregation proofs on top of the devnet-1 spec, everything else staying on gossipsub; which protocol(s), and whether to run one devnet per track, to be agreed async

Highlights:
- [00:20:06] PQ devnet-0 stable after resolving XMSS key-loading/caching issues; devnet-1 launched just before the call, with all 8 CL clients participating
- [00:21:14] devnet-1 differs from devnet-0 by adding staggered aggregations, expected from every client; monitoring via DORA coming soon
- [00:23:03] Barnabas proposes AB comparison with Waggle at same node count as devnet-1 to measure bandwidth reduction
- [00:24:47] leanVM v0.19 is current release; 16-to-1 recursion on NUC 14 Pro at 4 cores = 2.2s idle, ~3s under EVM load
- [00:26:36] Committee size has <10% impact on 16-to-1 recursion time; proposal to use small committees with 16 of them in future devnets to get representative recursion numbers
- [00:29:06] If leanVM needs a 2x speedup, options are: reduce DVT-friendliness (1.5x gain), add top-layer caching/pre-aggregation, or pivot to DC
- [00:35:49] Pre-registry contract has all pieces in place; open questions on system-contract architecture need EF/Steel input before auditing can begin
- [00:40:58] XMSS spec freeze (end of January) is the main blocker for auditing XMSS verification bytecode; queuing contracts can be audited sooner
- [00:41:26] Estimated 4 months to mainnet deployment of pre-registry contract; LightClient and Steel teams flagged for internal audit review
- [00:44:08] Voluntary exits moving to EL: same message semantics as current voluntary exits, triggered via contract rather than CL P2P
- [00:49:17] Simulations (Csaba, Kamil, Anton) aim to answer: does current spec work on mainnet-realistic conditions via gossip-sub and alternatives?
- [00:55:36] Kamil and Csaba expect the gossipsub baseline to be insufficient, but Anton's numbers were not that bad, so it is not ruled out yet; Kamil's simulations show simpler segmented-broadcast approaches comparable to or better than seacast
- [01:25:55] Two implementation tracks exist: seacast over gossip (Silver + Prysm) and segmented broadcast over Waggle (Lighthouse + Teku); proposal to run separate devnets for each and compare proof propagation
- [01:15:26] Friday PQ-CL call removed; cadence drops from 3 to 2 calls per week; next call Tuesday with Justin Traglia facilitating

Action items:
- Ping LightClient and Steel teams to begin internal audit of pre-registry system contract (non-XMSS portions) (Kevaundray Wedderburn)
- Csaba, Kamil, Anton, and jxs to cross-validate simulation results and publish unified findings by Friday next week (Csaba / Kamil Salakhiev / Anton Nashatyrev)
- Networking teams (Vlad, Kamil, Csaba) to agree async today on which segmented-broadcast protocol to test in next devnet (vlad / Kamil Salakhiev / Csaba)

Targets:
- XMSS spec freeze — end of January 2027
- Pre-registry contract mainnet deployment — ~4 months from now
- Cross-validated networking simulation results — Friday (next week)
- Lighthouse + Teku fast proof-broadcast interop — early next week

## 2026-11-26 — ACDC #192 - November 26, 2026

Folder: `sources/calls/acdc/2026-11-26_192/` — transcript: yes, summary: yes

Decisions:
- [00:34:38] EL green light: Glamsterdam ships as-is with EIP-8037; no spec change
- [00:49:07] CL adopts PR 5770 (RLP payload block-hash verification) for Glamsterdam over PR 5820; a cleaner fix may be revisited in Heze
- [00:53:44] Hoodi Glamsterdam upgrade set for Epoch 143616, December 15, 2026 at 19:12 UTC
- [00:57:06] No decision on FOCIL today; status quo (SFI headliner) holds until next ACDC; Ben would want near-unanimity, including EL teams, to remove it

Highlights:
- [00:34:38] EL rough consensus: ship EIP-8037 as-is; no spec change clears the bar vs. delay cost
- [00:35:15] CL decision: adopt PR 5770 (RLP block-hash check, non-consensus-breaking) over PR 5820; Sepolia compatibility preserved
- [00:53:39] Hoodi Glamsterdam upgrade locked: Epoch 143616, December 15 at 19:12 UTC
- [00:50:53] Jihoon to cut consensus-specs release today/tomorrow once two pending PRs reviewed
- [00:54:28] FOCIL headliner status under review; decision deferred to next call (two weeks)
- [00:58:34] FOCIL champion soispoke: without EIP-8288 aggregation, PQ FOCIL works out-of-box with ~16 PQ txs/slot; preferred path is minimal FOCIL + frames, no aggregation
- [01:35:35] Barnabas's chat tally: Erigon, Nethermind, Vero, Ethlabs, Prysm, EthPandaOps, Geth against FOCIL in Hegota (Nethermind: "at risk" rather than remove); Besu open to a minimal FOCIL; Lodestar for keeping it; ethrex undecided; no decision today
- [01:23:50] Caspar: FOCIL competes for same high-context bottleneck as PQ; governance should respond to changed threat landscape
- [01:36:40] Toni (chat): Hegota as a mainly EL fork with smaller CL features and clean-ups; I* the opposite, with DC
- [01:37:41] EF blog post proposes Keccak-256 as hash function for all PQ hash-based cryptography (leanVM, leanXMSS, leanSPHINCS); EL largely unaffected; CL signature scheme changes
- [01:40:42] Dmitry: duplex sponge construction requires Keccak permutation; SHA-3 alone insufficient; choice is consistent with existing EL usage

Action items:
- Review consensus-specs PRs 5802 and 5803; Jihoon cuts Glamsterdam spec release (CL client teams / Jihoon)
- Review all CFI/SFI items for Hegota ahead of next call; full scope rebalance discussion planned (All client teams)
- Review EF blog post on Keccak-256 as PQ hash function; provide feedback to Kev (All client teams)

Targets:
- Hoodi Glamsterdam upgrade — Epoch 143616, December 15, 2026 at 19:12 UTC
- Glamsterdam consensus-specs release — today or tomorrow (November 26–27)
- Hegota full scope decision — next ACDC call (~December 10, 2026)

## 2026-11-25 — Post Quantum Transaction Signature (PQTS) Breakout #19

Folder: `sources/calls/pqts/2026-11-25_019/` — transcript: yes, summary: yes

Decisions:
- [00:59:23] No aggregation in bogota-devnet-3; ship leanSPHINCS into the next Bogota devnet (not Daisugi). Parameter set not yet fixed: Antonio prefers sphincs.art defaults, Kev said any set works
- [01:12:39] PQTS discussion channel migrated to Discord; Telegram channel to be closed

Highlights:
- [00:19:37] Kev's proposed 3-stage approach: benchmark raw signatures first (no aggregation), then block-builder aggregation, then mempool aggregation
- [00:23:12] Safe Transaction Service signature limit is <5 KB; current sphincs.art default params yield ~8 KB signatures (up from ~4 KB); Nico: at least 15% fewer verification hashes (30–40% with other parameter trades) without changing lifetime
- [00:24:39] lightclient: aggregation unlikely in Hegota; EL blocks in the 2–4 MB range are manageable without it, helped by networking improvements such as not re-propagating signatures already in the mempool
- [00:31:25] lightclient: users must migrate only once; shipping two SPHINCS variants would be a failure (Iván agreed in chat; Justin Florentine was open to two if aggregation proves incompatible)
- [00:47:20] Kev: the group still lacks a process for choosing the mainnet parameter set (sig size, wallet/MPC needs, aggregation speed); the next devnet doesn't need to wait on it
- [00:51:53] Toni: gas prices every byte, so bigger signatures cap throughput (fewer txs per block) rather than worst-case block size
- [01:01:57] Pruning disputed: Matteo called the 4 KB option's tree pruning risky and privacy-losing; Nico said hardware wallet makers strongly prefer pruning as the simplest option
- [00:58:28] Agreed: target bogota-devnet-3 (not Daisugi) with leanSPHINCS and either PROOF frame or sig list — no aggregation
- [01:01:14] PROOF frame vs. sig list still undecided; EL teams need to resolve it before the bogota-devnet-3 spec is finalized
- [00:16:51] Core discussion moved to Discord (pq-el, pq-networking, pq-cl, pq-general channels); Telegram channel to be closed
- [00:17:23] EthPandaOps (Philip) migrated Daisugi testnet to larger infrastructure; Project 11 and Nethermind assisted
- [01:10:53] Nico: deadline is end of January and December holidays reduce capacity; warns against keeping a parameter set the group learns nothing from

Action items:
- Restart Daisugi with the latest Nethermind branch (sphincs.art default parameters) to start benchmarking; Antonio later said Daisugi isn't needed once bogota-devnet-3 carries the PQ changes (Nethermind (via PK, EthPandaOps))
- Share alternative SPHINCS parameter sets (more permutation/aggregation-friendly, no experimental optimizations) for comparison (Nico)
- Resolve PROOF frame vs. sig list to unblock the bogota-devnet-3 spec; discuss in pq-el Discord (EL client teams / lightclient)

Targets:
- bogota-devnet-3 — leanSPHINCS + PROOF frame or sig list; spec to be finalized in Discord before launch
- Nico: parameter and design decisions needed by end of January

## 2026-11-24 — PQ-CL Breakout #4 - November 24, 2026

Folder: `sources/calls/pqcl/2026-11-24_004/` — transcript: yes, summary: yes

Decisions:
- [00:37:29] LeanVM 0.17 adopted for pq-devnet-1; all clients must update simultaneously (breaking change)
- [00:37:57] Separate aggregator role deferred from first PQ fork; revisit only if needed for quick slots or faster finality
- [01:04:51] pq-devnet-1 will NOT include fork transition or system contract deployment; focus on aggregation/timing only
- [01:05:45] Tomorrow's PQ-CL call canceled; cadence reduced to 1–2 calls per week (next call: Friday)

Highlights:
- [00:07:02] pq-devnet-0 stalled: clients generating XMSS keys at different times; some waited until last slot, requiring up to 2h for key gen under 12s constraint
- [00:08:25] 55-slot reorg caused by late attestations; Geth rejected reorgs >32 slots; max reorg depth flag set to unlimited, chain slowly recovering
- [00:14:00] Prysm and Grandine flagged as blockers; Ethlambda had no key-gen issues (cached quickly); Lighthouse pre-generated 256 epochs in advance
- [00:16:31] LeanVM 0.17 released: FFI (not sidecar), 15% faster recursion, single binary with runtime CPU dispatch (AVX2/AVX512/GFNI), breaking change requiring coordinated update
- [00:18:48] Trade-off available: 7.5% faster proving at cost of 15% larger proof size (~200–300 KB today); consensus not to optimize STARK until setup is finalized
- [00:23:30] Staking contract moved to sys-asm repo (PR open); XMSS verifier is Solidity/EVM bytecode (using the Keccak opcode) in a separate contract, called via static call
- [00:31:11] Concern raised: validators reusing BLS mnemonic for PQ keys could be problematic if mnemonic is later destroyed; ERC should allow independent mnemonic
- [00:28:21] ERC PR open (ethereum/ERCs#2214): specifies derivation from mnemonic → seed → XMSS and VRF keys; ERC-2335 (JSON keystore) counterpart not started yet
- [00:37:57] Proposal to define a separate aggregator role (opt-in, balance-weighted selection) discussed; Potuz: adds enough complexity to warrant moving to PQ-DC instead
- [00:44:30] Decision: defer aggregator role; avoid adding it to first PQ fork if possible; revisit when quick slots or faster finality are needed
- [00:48:06] Kamil: Lighthouse branch implements fast-proof broadcast (Merkle-root signed chunks); simulations show 1.7 duplicate messages vs ~7 with gossipsub at 4K peers/32K validators
- [00:52:05] Csaba: Prysm (Go) seacast implementation targeting end-of-day/tomorrow; compatible with Silver (vlad) implementation; single-client Kurtosis testing recommended before multi-client devnet
- [00:58:29] Need for a shared P2P spec (message signing, chunking details) flagged; Kamil and Csaba to align on wire protocol before cross-client testing
- [00:59:09] Mark: initial devnet-0 timing data showed attestations arriving up to 9s; Lighthouse fixes (correct CPU target, per-attestation sending) resolved the worst of it; committee proving starts at 4.5s, within 6s window
- [01:00:50] Proposer/aggregator prover contention identified: if proposing slot S+2 and aggregating S+1, tasks compete for prover; Potuz: just drop the aggregate in that case
- [01:04:51] pq-devnet-1 notes page published; next devnet will NOT include fork transition or system contract testing — focus remains on timing/aggregation
- [01:05:45] Call cadence reduced: tomorrow's call canceled; keeping Friday call; plan to reduce to 1–2 per week going forward

Action items:
- All CL teams: fix XMSS key pre-generation/caching and add key-gen-rate logging so pq-devnet-0 can recover (Prysm, Grandine, and other CL client teams)
- Review the key-derivation ERC (ethereum/ERCs PR 2214; mnemonic → XMSS/VRF derivation) for cryptographic correctness, including mnemonic-reuse safety (Gottfried Herold)
- Review and contribute to Csaba's networking methodology document once published (tomorrow) (Pari (and interested parties))

Targets:
- pq-devnet-0 recovery — within ~1 day (November 25, 2026)
- Csaba networking methodology doc — morning of November 25

## 2026-11-24 — FOCIL Breakout #47 - November 24, 2026

Folder: `sources/calls/focil/2026-11-24_047/` — transcript: yes, summary: yes

Decisions:
- [01:01:44] Next FOCIL Breakout scheduled for December 8, 2026 (two weeks out), before the December 10 ACDC decision on FOCIL scope

Highlights:
- [00:09:03] PQ FOCIL has two distinct problems: (1) PQ transactions in ILs, (2) ILs signed with PQ signatures — these are separable
- [00:10:26] PQ signatures are 5–7 KB; worst case only 1 PQ tx per IL, but 16 ILs per slot = 16 PQ txs per block — deemed acceptable for early adoption
- [00:12:52] Including STARK proofs in ILs (~300 KB each) requires major networking redesign; not feasible until after EIP-8288 + PQCL aggregation land
- [00:14:31] Switching IL signatures from BLS to XMSS adds 2.4 KB per IL; attack surface is low (attacker can only cancel FOCIL for one slot), so not urgent
- [00:26:12] IL committee size and propagation window are tunable knobs; reducing committee weakens censorship resistance but may be necessary for bandwidth
- [00:44:04] Proposal: use n+1 slot inclusion (12-second extra propagation window) to reduce peak bandwidth for STARK-proof ILs; trades off some CR
- [00:48:53] IL equivocation evidence gossip (propagating only IL headers) could save ~308×2 KB, but adds protocol complexity; not needed before STARK-proof ILs
- [00:19:43] EIP-8288 being split into 3 sub-EIPs: (1) leanSPHINCS sigs — possibly H-star; (2) mempool recursive aggregation (leanVM) — not before I-star, ~mid-2028; (3) leanPCS proofs — I-star at best, more likely J-star
- [00:51:02] pq-devnet-0 running PQ Gasper now; networking expected to be the bottleneck — real numbers still needed
- [00:54:12] PQ Gasper vs. PQDC undecided; PQDC spec does not exist yet; if PQ Gasper still questionable in ~2 months (Jan), consider switching to PQDC
- [00:54:47] Mehdi: PQ Gasper not looking great after 3 PQ sessions + devnet-0; PQDC preferred but more expensive; PQ Gasper reserved for catastrophic scenario
- [00:06:54] Proposal to DFI FOCIL from Hegota and go all-in on PQ Consensus being discussed; soft consensus expected at ACDC Thursday (Nov 26); final decision targeted Dec 10
- [00:51:55] Justin: given FOCIL's maturity and uncertainty around PQCL schedule, dropping FOCIL from Hegota unlikely to speed up PQ Consensus delivery
- [01:01:31] Next FOCIL breakout penciled in for Dec 8 (two weeks), before the Dec 10 ACDC decision call; holiday pause possible after that

Action items:
- Separate PQ Gasper work into transferable vs. non-transferable components ahead of potential pivot to PQDC (CL research / PQCL working group)
- Review Jihoon's PQ FOCIL article and soispoke's Eth Magicians post ahead of ACDC Nov 26 (All FOCIL / CL participants)

Targets:
- ACDC call Nov 26 — soft consensus on FOCIL/PQ direction; final decision Dec 10
- FOCIL Breakout #48 — December 8, 2026

## 2026-11-23 — ACDT #104 - November 23, 2026

Folder: `sources/calls/acdt/2026-11-23_104/` — transcript: yes, summary: yes

Decisions:
- [00:35:02] Default position: no spec change to EIP-8037; to be formally locked at ACDC
- [01:08:51] Bogota devnet-3 scope: no-go this week; revisit next ACDT pending frames spec progress
- [00:58:49] Frames breakout calls cancelled; frames spec discussions move to ACDT and async channels

Highlights:
- [00:15:30] Rahul: all highs and most mediums on track to fix by mid-January; feedback is spec-only, not security
- [00:16:13] Uniswap objects to two-branch gas behavior; Cowswap/Safe stressed by gas-left-can-go-up invariant break
- [00:22:33] Recommendation: push app teams to monitor Forkcast; teams already on Forkcast were prepared ahead of outreach
- [00:25:32] Andrew: consider trimming reservoir/controversial bits from EIP-8037 to reduce invariant breaks
- [00:27:08] Maria: removing reservoir kills parallelization benefit of BAL; scaling requires it
- [00:31:19] Toni: explored 7 spec variants; none fixes all invariants without introducing new ones
- [00:35:02] Toni and Maria both conclude: no spec change is the best path; rehashing risks delays and new unknowns
- [00:43:38] Hoodi timing cannot be locked until ACDC this week; no-spec-change default holds until then
- [00:46:43] Bogota devnet-2: 5 ELs live, Erigon missing, finalizing; Heze devnet-3 torn down (quick slots removed)
- [00:47:07] Daisugi devnet-0 launched by PK: Nethermind + Lighthouse, 4000 validators, frames + stark aggregation, finalizing
- [00:50:22] ethrex (Ivan): keep devnet-2 scope; harden frames, mempool, app compat; add minimal leanSPHINCS EIP (EIPs PR 12672)
- [00:52:32] Nethermind (Lukasz): add EIP-8279, EIP-8131, EIP-7907 for scaling; Erigon: add EIP-5920, EIP-7668 + PQ direction
- [01:03:06] jochem: no new non-PQ EIPs; if devnet-3 happens, must resolve EIP-4758 (deactivate self-destruct) paired with TCREATE (EIP-8360)
- [01:07:11] lightclient (Geth): no on devnet-3 until frames spec (8288 forward-compat, leanSPHINCS params) is ready; wasting effort otherwise
- [01:08:51] Overall client poll: only Nethermind and Erigon lean yes; Geth, ethrex no; Besu/Reth/Nimbus-EL unsure — no-go this week
- [01:14:44] lightclient: core open question — use proof/dependency frame or signature list to make frames forward-compatible with EIP-8288/leanPCS
- [01:15:30] With leanPCS, user constructs proof locally; original 8288 had protocol aggregate over on-chain RISC-V code
- [01:33:43] L2 feedback: extending signature list harder than adding a precompile; pushing lightclient toward proof frame approach
- [01:36:04] Unresolved: malleable vs committed signature data in proof frames; needs flag or length-commitment mechanism
- [01:44:03] lightclient leaning toward modifying EIP-8141 to add proof frame machinery; continue async in pq-el channel

Action items:
- Update EIP-8037 rationale section with design decisions and trade-offs not yet publicly documented (Maria Silva / Toni Wahrstaetter)
- Add per-EIP invariant-break summaries to Forkcast for broader app-dev awareness (EF / wolovim)
- Continue frames/8288 proof-frame vs sig-list design discussion async in pq-el Discord channel (All EL teams / lightclient)

Targets:
- Hoodi testnet date to be decided at ACDC (this week)

## 2026-11-20 — PQ-CL Breakout #3 - November 20, 2026

Folder: `sources/calls/pqcl/2026-11-20_003/` — transcript: yes, summary: yes

Decisions:
- [00:09:44] Adopt leanVM PR 802 (Emile's compact key loading) as the approach for XMSS key loading optimization; clients to implement
- [00:11:26] Devnet nodes will start from genesis only; syncing support deferred to a later phase
- [00:36:20] First devnet will use gossip-sub as baseline; Waggle + seacast devnet to follow once at least one client has segmented broadcast ready (targeting ~next week for Lighthouse)
- [01:14:04] Disallowing new 0x01 deposits at H-star depends on EIP-8148 being included; discussion on mechanism (inactive state vs burn) deferred async

Highlights:
- [00:05:26] Devnet blocked by slow key loading; compact key loading (leanVM PR 802) needed before local runs can scale beyond a few validators
- [00:10:13] Nimbus still on old spec (2^20 leaves); Lighthouse and Lodestar working; Prysm in progress; Teku (Paul) not yet interoping; ethlambda pq-devnet-0 branch ready later today
- [01:39:24] Single-client local runs confirmed: Lighthouse+Lodestar interop working with few validators; no aggregation observed yet at 1,000 validators
- [00:31:27] gossip-sub insufficient for PQ aggregates: simulations show 200–300 Mbps bandwidth spikes, 7× more bandwidth than announce-and-pull
- [00:43:16] Anton's simulation (800K validators, 16 subnets, 2 aggregators/subnet, D=4 gossip-sub): attester nodes at capacity, P99 aggregates arrive at 11.7s; local block builder P99 at 8s
- [00:34:28] Path forward: Waggle + seacast (segmented broadcast); Lighthouse has 8411 Waggle implementation; Csaba's seacast-on-Waggle implementation for Prysm running; seacast-rs (Rust) also WIP
- [00:55:57] Cross-checking simulations requested before drawing conclusions; Csaba: newer pull-based protocols give a 2–3× bandwidth reduction vs gossip-sub
- [00:19:40] LeanVM 16-to-1 aggregation ~3.5s on Kev's NUC without the EL (EL adds 10–20%); ~2s when LeanVM gets 6 performance cores with the EL alongside
- [00:21:31] Expected ~1,500 XMSS signatures/subnet at 800K validators / 16 committees; staggered aggregation (500ms apart) got early positive feedback
- [01:03:06] XMSS signature verification added to PQ registration system contract (EIP updated by Justin + Ignacio); working contract in the pq-staking-contracts repo
- [01:07:04] Proposal: disallow new 0x00 and 0x01 validator deposits at H-star fork; would depend on EIP-8148 (custom sweep threshold); Barnabas and Justin both prefer not burning ETH, mechanism deferred
- [01:11:33] Best-case consolidation from 0x02-only: validator set could drop from 800K to ~54K (or under 100K), potentially eliminating recursive aggregation
- [01:19:46] 0x00 validators who forgot to migrate: proposal to move funds to EL contract recoverable by original depositor address; no consensus reached, deferred async
- [00:11:26] Syncing: assume genesis-only start for current devnet phase; checkpoint sync deferred
- [00:12:00] Beacon API PQ branch needed; Manu volunteered to own ERCs for VRF tree spec and ERC-2333/2334/2335 analogues
- [01:44:57] Tuesday call preferred over Friday; 3 weekly calls to continue while aggregation and P2P questions remain open; Justin OOO all next week (Thanksgiving), Kev moderating

Action items:
- All CL client teams: implement compact key loading (leanVM PR 802) to unblock local devnet runs (CL client teams (Lighthouse, Prysm, Lodestar, Teku, ethlambda))
- Manu: open ERCs for VRF tree generation/storage and ERC-2333/2334/2335 PQ analogues (Manu)
- Add configurable subnet count to config.yaml spec so devnets can simulate mainnet-sized committees with fewer validators (Justin Traglia (or next week if not completed))

Targets:
- pq-devnet-0 — ethlambda's branch expected ready later on November 20, 2026; Lighthouse+Lodestar working locally; Prysm and Teku still in progress
- Lighthouse segmented proofs broadcast (Waggle) — targeting approximately next week; Waggle+seacast devnet the week after

## 2026-11-19 — ACDE #249 - November 19, 2026

Folder: `sources/calls/acde/2026-11-19_249/` — transcript: yes, summary: yes

Decisions:
- [00:46:29] Hoodi fork penciled in for week of Dec 14, assuming no Glamsterdam spec changes; go/no-go (locking in the current spec) at next ACDC
- [01:00:15] Hegota scope option 1 (drop frames, enshrine PQ directly) dropped for lack of support; options 2–5 remain open, client team positions due end of next week
- [01:27:13] No cross-layer Hegota devnet until FOCIL decision is made on ACDC; EL devnets remain separate
- [01:36:43] EL devnet scope paused at current level by default; ACDT Monday may greenlight a cleanup EIP

Highlights:
- [00:10:49] EF/ChainSecurity/Dedaub contacted 50+ affected companies; all highs fix by mid-Dec, mediums by Jan 10
- [00:14:44] Glamsterdam mainnet target: mid-Jan earliest (no spec changes); late-Jan/early-Feb more realistic
- [00:44:49] Hoodi fork week of Dec 14 (Dec 16–17) penciled in; go/no-go decision deferred to next ACDC
- [00:17:50] No spec change has majority support; any change restarts full audit/devnet/testnet cycle (~months delay)
- [00:32:19] Marius: removing mid-tx refunds (most-cited candidate change) breaks contracts relying on intra-tx gas return; significant unknown blast radius
- [00:40:09] Client poll: Geth, Nethermind, Reth, ethrex favor current spec + schedule; Erigon prefers spec change; Besu reluctantly accepts current spec
- [00:51:33] Scope options debated (1–5); rough landing zone between option 3 (core frames bundle only) and 4 (frames + select EIPs); option 1 (enshrine PQ, drop frames) has zero support
- [00:57:46] Besu/ethrex lean toward freezing at bogota-devnet-2 scope + adding leanSPHINCS/signature aggregation; Nethermind prefers not reducing unless it accelerates shipping
- [00:58:52] EIP-8151 (Account Code Restricted ecRecover) flagged as high-risk: preliminary scan shows many contracts depend on it; may not make Hegota
- [01:05:54] Greg Colvin: repeated EIP removals/delays cause planning hardship for champions; argues for sliding fork dates rather than dropping EIPs
- [01:21:32] Frames breakout: two open spec changes — (1) forward-compat with EIP-8288 signature list, (2) tree-root hashing scheme; target spec-complete before holiday break
- [01:23:37] ethrex (Iván) proposing minimal leanSPHINCS-on-frames EIP (ethereum/EIPs#12672); 8288-compatible, no prover/aggregation yet; targeting PFI next ACDE
- [01:09:23] ML-DSA/lattice vs. leanSPHINCS debate: EF crypto team holds hash-based is most conservative; ML-DSA verifier costs ~800k (Keccak) to 1.6M (NIST SHAKE) gas with current optimizations
- [01:12:40] lightclient: leanSPHINCS is non-standard and may repeat the K1-curve adoption problem; argues for also supporting ML-DSA, with frames staying scheme-agnostic
- [01:27:13] Decision: no cross-layer devnet until ACDC decides on FOCIL; EL-only devnets remain separate
- [01:36:43] Default: pause at current EL devnet scope; possible exception for cleanup EIPs if strong ACDT consensus Monday

Action items:
- EL devs favoring spec change: produce concrete candidate change with impact analysis before next ACDC (Spec change proponents (Erigon, Besu))
- All client teams: submit one-paragraph Hegota scope position (option 2–5) by end of next week (All EL client teams)
- Spencer: write up a doc on impact numbers for the proposed Glamsterdam spec changes, for next week (Spencer (testing))

Targets:
- Hoodi fork — week of December 14, 2026 (Dec 16–17 likely); confirmed/cancelled at ACDC Nov 26
- Frames spec-complete (all major changes merged) — before holiday break, mid-December 2026

## 2026-11-18 — PQ-CL Breakout #2 - November 18, 2026

Folder: `sources/calls/pqcl/2026-11-18_002/` — transcript: yes, summary: yes

Decisions:
- [00:06:47] Unregistered validators exited immediately at PQ fork with 16,384-epoch withdrawal delay
- [00:34:38] Delayed attestation inclusion adopted: attestations included in slot N+2 instead of N+1
- [01:45:41] Best-aggregate propagation rule reverted from spec; to be reconsidered after delayed inclusion is implemented
- [01:52:22] PQ key registration restricted to 0x02 validators; fork threshold calculated against 0x02 set only
- [02:01:37] BLS deposit/withdrawal execution requests removed for initial PQ devnet; PQ Genesis with static validator set

Highlights:
- [00:27:35] 16-to-1 recursion takes 5s on $1,200 NUC hardware; 15s on cloud VPS — makes same-slot inclusion infeasible
- [00:34:38] Delayed inclusion agreed as path forward: proposer includes attestations from 2 slots prior, removing recursion from hot path
- [01:48:24] Best-aggregate propagation rule reverted; Potuz proposed staggered aggregator send times with self-censorship if not substantially better
- [01:03:07] PQDC advantage: head votes from ~500-validator committee need no aggregation; attestations move off critical path entirely
- [01:10:22] Goal: finish PQ Gasper spec + vibe-code clients to validate feasibility; if aggregation proves untenable, move fully to PQDC
- [00:06:47] Unregistered validators immediately exited at PQ fork with 16,384-epoch (~72 day) withdrawal delay for social-slash window
- [00:18:16] MAX_COMMITTEES_PER_SLOT reduced 64→16 to match ATTESTATION_SUBNET_COUNT; max validators per committee to be 4×'d
- [01:52:22] Restricting PQ key registration to 0x02 validators supported; encourages consolidation; EIP-8148 (CFI) likely needed for Hegota
- [01:10:41] First devnet: PQ Genesis only (no fork transition), no BLS validators; Barnabas to build Kurtosis tooling + pre-generate XMSS keys to S3
- [01:32:50] Spec targeting ~3 hours post-call; devnet target by Monday; live launch demo planned for Friday's PQCL Breakout call
- [01:13:41] Csaba/Kamil to write methodology doc: simulations for parameter-space exploration; small devnets for implementation realism; large-scale not needed
- [01:30:06] Kamil running daily simulations; next task: measure bandwidth gain from large-message broadcast optimizations for 200 KB subnet proofs

Action items:
- Finish PQ Gasper spec with delayed attestation inclusion; share commit on PQCL channel (Justin Traglia)
- Write networking methodology doc: rationale for simulation vs. devnet approach (Csaba + Kamil Salakhiev)
- Benchmark LeanVM: 4 cores aggregation alongside 4 cores EL block execution; publish results (Tom Wambsgans)

Targets:
- PQ Gasper spec ready for implementation — ~3 hours post-call (November 18, 2026)
- pq-devnet-0 Kurtosis tooling + XMSS key pre-generation — ready by Monday
- Live devnet launch — Friday PQCL Breakout call

## 2026-11-18 — P2P Networking #11 - November 18, 2026

Folder: `sources/calls/p2p/2026-11-18_011/` — transcript: yes, summary: yes

Decisions:
- [00:51:30] Felix to share unified networking specs repo in Discord rather than bringing to ACD first; CL team buy-in required before any canonical transition
- [00:14:23] P2P call time moved ~5 hours earlier; Kamil to update protocol calendar invite

Highlights:
- [00:06:29] jxs: researching EIP-8411 integration, exploring Waggle app/network interface boundary
- [00:07:37] Prysm: beginning EIP-8411 prototype; reviewing Daniel's PR for 1-1 Waggle integration
- [00:08:38] Nethermind: P2P improvements in .NET; interested in PQ-related protocols; will review EIP-8411 this week
- [00:09:43] Geth (Felix): mempool improvements; working on post-quantum ENR and Discovery v5 transition plan; to post in Discord
- [00:11:05] Lodestar (cayman): building new Ethereum-tailored networking stack in Zig; js-libp2p moving to maintenance mode
- [00:12:00] Silver (vlad): libp2p-compatible but not libp2p; producing production-ready Rust seacast library
- [00:12:54] Ethlambda: beacon client launched, presented in Cambridge; experimenting with PQ signature sizes vs BLS
- [00:17:36] Felix demoed unified P2P networking spec repo merging devp2p (EL) and consensus-specs (CL) networking into one place
- [00:18:32] Repo introduces legacy/current/experimental versioning; full reified specs per version; EIP-named draft files for in-progress proposals
- [00:23:55] CL networking spec compiled to single up-to-date document (v6 at Gloas); fork-based versioning retained; gossip validation functions stay in consensus-specs
- [00:25:55] Planned additions: Waggle and seacast under new 'broadcast' directory; QUIC transport spec; libp2p adapter spec
- [00:43:51] jxs: drove QUIC adoption but has no plans to deprecate TCP; cayman: QUIC-only vision appealing long-term; Silver is QUIC-only
- [00:53:10] Geth (Bosul): WebTX — new sub-protocol allowing browsers to submit transactions directly to EL P2P network via WebTransport/QUIC, bypassing RPC
- [00:55:14] ENR extended with certificate hash field (QH); two-week rotation with advance announcement; identity proof via signed challenge on session open
- [00:58:20] Browser connections limited: 10s lifetime, disconnect after first message, IP-based rate limiting on invalid transactions
- [01:01:32] Protocol is write-only (transaction submit + result response); peer exchange planned; onion routing considered long-term
- [01:11:12] WebTX merged in Geth; browser→node connections testable on mainnet today; spec PR: ethereum/devp2p#276
- [01:13:05] Kamil ran gossipsub simulations (~3,700 nodes, 32K validators) for XMSS/large-signature attestation propagation
- [01:20:22] Reducing gossipsub mesh degree from 8→4 cuts average duplicates from 4→2.5 with no latency regression
- [01:21:03] Staggered push approach (hash peer IDs + message to assign pusher/waiter role) reduces duplicates to ~1.6; propagation latency unchanged or improved
- [01:28:21] ProbeLab (Mikel): simulations reflect happy path only; adversarial/churn scenarios (eclipse, delayed forwarding) should be included in roadmap
- [01:29:54] cayman: simulations should include EIP-7870 bandwidth-bound nodes; bad numbers justify updating bandwidth assumptions
- [01:34:41] EIP-8411 is CFI for Hegota; scope may be reconsidered pending upcoming ACDC discussions
- [01:34:58] Daniel's PR (EIPs#12671) updates EIP-8411 to use Waggle; Lighthouse implementation PR#10604 available for CL teams to assess complexity
- [01:35:28] Csaba: preparing PR to clarify EIP-8411 chunking descriptor and Reed-Solomon scheme
- [00:14:08] Call time moving ~5 hours earlier to accommodate Europe/Southeast Asia/Australia attendees; invite to be updated

Action items:
- Review unified networking specs repo; provide feedback before Felix presents more broadly (CL client teams (especially active consensus-specs contributors))
- Review Lighthouse EIP-8411 Waggle implementation (PR#10604) to assess integration complexity (CL client teams)

## 2026-11-17 — PQ-CL Breakout #1 - November 17, 2026

Folder: `sources/calls/pqcl/2026-11-17_001/` — transcript: yes, summary: yes

Decisions:
- [00:23:14] Pre-registration signed by withdrawal credentials only; validator private key signing rejected
- [00:40:44] Unregistered BLS validators exited immediately at PQ fork; withdrawal delayed ~8,000 epochs; no on-chain legacy slashing; social consensus only
- [00:56:57] CL-gossipped voluntary exits removed; replaced with EL execution requests
- [01:45:36] RANDAO (not VRF) agreed for aggregator selection; committee/subnet/aggregator counts remain open pending bandwidth benchmarks

Highlights:
- [00:01:49] Pre-registration (EIP-8205-derived): free-of-charge validator key reservation before deposit; prevents race condition without requiring 1 ETH upfront
- [00:14:33] PQ pre-registration spec PR built on Heze; author offered to rebase on Glamsterdam, which today's material already targets (preference stated at Devcon)
- [00:29:32] BLS validators unregistered at fork: immediately exited but withdrawal delayed ~8,000 epochs; slashing handled via social consensus only
- [00:56:57] CL-triggered voluntary exits replaced with EL execution requests to avoid large XMSS signatures on P2P gossip stack
- [01:02:22] Proposal: reduce committees 64→16 (matching subnets); each committee ~4× larger; aggregation cost estimated 2–2.5s to do a 16→1 recursion
- [01:34:05] 64 proofs on global topic (~6.25 MiB/slot) identified as primary bandwidth concern; no clean solution reached; flagged as main open blocker
- [01:44:47] Direction of travel floated as the first thing to try: 16 subnets / 16 committees / 4 aggregators per committee via RANDAO + balance-weighted look-ahead in beacon state; not settled
- [01:50:23] If aggregation timing proves infeasible, preference is to skip long-slot workaround and move directly to Decoupled Consensus (DC)
- [00:15:52] XMSS proof of possession verified on EL side only (not stored on-chain); estimated gas cost small (~20–45k); no CL changes needed
- [00:23:14] Decision: pre-registration authorized by withdrawal credentials only; operator/validator private key signing explicitly rejected
- [01:50:29] Lodestar: LeanVM bindings tested; disposable prototype code exists. ethlambda: LeanVM bindings tested + EIP-8483 on Heze; will rebase on Glamsterdam. Prysm: XMSS signing assembly planned; STARK side TBD

Action items:
- Benchmark aggregation with EL running side by side, on representative validator hardware rather than in isolation (Tom Wambsgans confirmed; Potuz to bring benchmarks from his validating node)
- Stand up a large, globally distributed devnet to validate aggregation viability on real network topology (raised in chat; no owner assigned) (Unassigned)

Targets:
- Goal for breakout week: produce a codeable PQ Gasper spec draft; daily breakouts continuing

## 2026-11-17 — FOCIL Breakout #46 - November 17, 2026

Folder: `sources/calls/focil/2026-11-17_046/` — transcript: yes, summary: yes

Decisions:
- [00:28:26] PR#5769 (GetHead tiebreaker IL compliance check) green-lit; targeting merge at next breakout after detailed review
- [01:01:46] Next FOCIL Breakout in one week, focused exclusively on PQ FOCIL

Highlights:
- [00:07:42] PR#956: relax IL transaction field requirement to tolerate arbitrary bytes (EL teams to verify compliance)
- [00:08:39] PR#957: 'must not' → 'should not' for type-3 (blob) transactions in inclusion lists; EIP-7805 doesn't support blob transactions
- [00:09:21] PR#964: open question — new engine API vs. FCU reuse for updating payload with IL transactions; Besu (Fabio) has no strong preference; decision deferred to Discord
- [00:17:48] PR#5792: clarifies honest validator broadcasts IL after executing payload (not at slot start); also fixes Lighthouse/Lodestar marking early ILs untimely — tentatively good to merge pending broader sign-off
- [00:20:44] PR#5785: IL retention window extended from 2 → 3 slots; ILs broadcast in slot N must survive until slot N+2 enforcement
- [00:23:06] PR#5769: modify GetHead tiebreaker to not return slot N when payload is not IL-compliant; Teku already deployed this on devnet — green-lit, targeting merge next breakout
- [00:28:47] PR#5741: (1) P2P bid propagation only after IL deadline; (2) proposer picks bid only with timely ILs; potential attack if late IL reaches proposer after most attesters — second explicit proposer deadline under discussion
- [00:39:00] Proposal: include IL equivocation proofs (two signed IL headers) in envelope — 352 bytes pre-PQ, ~5 KB post-PQ per equivocation; mixed reception, soispoke strongly against
- [00:49:08] Related: new gossip topic for equivocation proofs to save ~616 KB bandwidth vs. propagating full ILs; complexity vs. rarity trade-off unresolved
- [00:57:43] Proposal: replace IL bit list with signed IL headers/roots in bid (~3 KB pre-PQ, ~38 KB with XMSS) for builder accountability on unseen ILs
- [00:59:24] soispoke: high-level PQ FOCIL design needs discussion before sizing XMSS overhead; write-up publishing today/tomorrow; FOCIL may be low PQ priority (attacker must break 16 sigs in 12s)
- [01:01:46] Dedicated PQ FOCIL breakout scheduled for next week (one week, not two)

Action items:
- EL devs review PR#964 (FCU vs. new engine API for IL payload update) and share opinions in Discord (EL client teams)
- Open GitHub issue for PQ FOCIL breakout; share articles/concerns on PQ FOCIL ahead of next week's call (Jihoon / all attendees)

Targets:
- PQ FOCIL dedicated breakout — one week from November 17, 2026

## 2026-11-17 — Frame Transaction Breakout #8 - Nov 17, 2026

Folder: `sources/calls/aa/2026-11-17_008/` — transcript: yes, summary: yes

Decisions:
- [00:09:15] Direction favoured, not finalized: remove the signature list in favour of a PROOF frame mode forward-compatible with EIP-8288
- [00:37:23] leanSPHINCS-to-signature-list PR (lightclient's DevCon sketch) is not the target path; 8288-compatible PROOF frame mode is preferred
- [00:14:42] Two large spec changes (remove sig list / 8288 compat, and SSZ hashing decision) targeted for resolution within ~one month before end-of-year freeze

Highlights:
- [00:06:13] EIP-8288 (signature and proof aggregation): frames must be forward-compatible; primary change is removing the signature list in favor of a PROOF frame mode
- [00:09:15] Goal: users should not need to change wallets again when aggregation (EIP-8288) ships; forward-compat design is the priority over incremental devnet updates
- [00:18:05] lightclient's sketch: new PROOF frame mode where initial content is a regular signature; protocol interprets it per 8288 shape in future forks
- [00:23:03] PQ sigs without aggregation: even several hundred PQ sigs/block is only a few MB; aggregation is for efficiency, not security — don't block shipping
- [00:30:51] Proposal: exclude calldata cost from the 100K verify gas mempool limit; large leanSPHINCS sigs would otherwise consume most of the budget
- [00:34:03] leanSPHINCS precompile debated; Nico/Sanso prefer EVM execution if leanPCS makes it cheap enough — avoid precompile if possible
- [00:46:09] EIP-8141 PR #12644 proposes raising MAX_VERIFY_GAS from 100K to 300K; Nethermind benchmarked this as balanced for PQ + DoS safety (initial target was 500K)
- [00:47:32] Toni cautions: MAX_VERIFY_GAS also sets builder critical-path work for FOCIL inclusion-list checks — final number depends on whether FOCIL is in Hegota
- [00:43:38] Guru: immediate focus should be frames spec + EIP-8151 (restricted ecrecover) + EIP-8298 (SETCODEFROM); harden PQ readiness before adding more EIPs
- [00:45:47] EIP-8141 PR #12506 (set code from as default in SENDER mode) + EIP-8151 together form the full K1 retirement path alongside 7702
- [00:14:04] SSZ serialization/hashing for frame transactions raised at DevCon; lightclient considers it better in isolation but acknowledges large scope; no decision yet
- [00:50:10] Mario proposes a new mempool-validation reference test format for clients to regression-test MAX_VERIFY_GAS rules; lukewarm yes from Nethermind, ethrex, Besu
- [00:57:33] Daniil raises FOCIL + frames interaction as a risk; spencer and others deferring until ACDE/ACDC clarify whether FOCIL stays in Hegota

Action items:
- Post LeanPCS resources/writeup to ETH R&D so teams can evaluate fit with frames PROOF mode (Nico)
- Open draft PR with 8288-forward-compatible dependency frame proposal for async discussion (Iván | ethrex)
- Switch leanSPHINCS implementations to new PQ bindings (breaking change in lean-pq-bindings PR #45) (All teams using leanSPHINCS)

Targets:
- Major frame spec changes (8288 compat + SSZ decision) — finalize before end-of-year holidays (~mid December 2026)
- leanSPHINCS parameter set finalized — January 2027 deadline (likely earlier per Nico)

## 2026-11-16 — RPC Standards #38 - November 16, 2026

Folder: `sources/calls/rpc/2026-11-16_038/` — transcript: yes, summary: yes

Decisions:
- [00:10:50] All agenda PRs to be merged end-of-day Nov 16 unless objections raised in Discord; more controversial new PRs deferred to next call

Highlights:
- [00:06:26] Batch of execution-apis PRs (docs/fixes/typos: PR966, PR968, PR899, PR923; eth_simulate cleanup: PR973, PR972; eth_simulate V1: PR931, PR933, PR914; getProof/op-tracer: PR947, PR952, PR954; PR885) to be merged end-of-day if no objections
- [00:09:29] Reth and Besu fail some eth_simulate and createAccessList tests; fixes exist but not yet merged by maintainers; not treated as blockers (3 clients already passing)

Action items:
- Follow up with Besu and Reth maintainers to merge outstanding test-fix PRs (Boma and Chase Wright)

## 2026-11-16 — ACDT #103 - November 16, 2026

Folder: `sources/calls/acdt/2026-11-16_103/` — transcript: yes, summary: yes

Decisions:
- [01:30:30] No decision on EIP-8037 today; formal path-forward decision deferred to ACDE on Thursday
- [01:17:50] Glamsterdam delay was justified to prioritize app-layer mitigation time before mainnet

Highlights:
- [00:17:49] EIP-8037 and EIP-8038 break smart contract invariants; central topic of call
- [00:20:51] EIPs enable 3.3x gas scaling (60M → 200M gas/block) but break hard-coded gas patterns
- [00:21:45] Delays in audits and outreach caused by EF reorgs and budget cuts; Marius accepts responsibility
- [00:30:31] Combined search: 200 total findings (152 ChainSecurity + EF internal); coverage not complete
- [00:31:04] Majority of findings from Invariants 4 and 7: hard-coded gas budgets insufficient post-Glamsterdam
- [00:28:45] ChainSecurity: 152 findings across mainnet; reservoir/refill mechanism is minority of breakage
- [00:40:45] Dedaub: 12 high + 70 medium confirmed findings from ~25K contracts with non-trivial gas patterns
- [00:46:52] EF internal: 3 highs (1 fixed, 2 fixing within a month); at least 25 confirmed mediums; 16 actively triaging
- [00:48:25] OP Stack chains independently affected; OP has fixed invariants, live on OP Sepolia
- [00:50:07] Jango (Juicebox): EIP-8037 allows users to tune gas and trigger catch blocks, breaking composability
- [01:01:38] Daniel (Uniswap): reservoir mechanism introduces implicit user-controlled branching; fundamentally breaks try-catch
- [01:43:51] Neville (Dedaub): no reliable way for callers to distinguish OOG revert from logical revert
- [01:14:27] Barnabas: Ethereum cannot honestly promise true immutability given known upcoming PQ/state changes
- [00:54:33] ~10–15K contracts affected out of ~90M on Ethereum; immutable broken contracts hold ~$300–500K
- [01:43:07] No silver bullet: any 2D gas version breaks something; removing 8037 also blocks large contract deployment
- [01:33:29] Affected protocols signaling willingness to fix indicate a January Glamsterdam date is acceptable
- [01:46:59] Glamsterdam is a precondition for Hegota (PQ); removing it delays post-quantum accounts by ~4 months
- [00:59:00] Toni: core devs must clearly define which invariants are guaranteed vs. likely to change
- [01:20:21] Marius: proposal to publish EIP documenting stable vs. expected-to-change protocol invariants
- [01:22:57] Specs team: two open PRs adding deployed-idiom invariant corpus and chain invariant checks
- [01:39:41] EF/Ethlabs agent-swarm analysis was largely automatable; will be run systematically for future EIPs
- [01:16:18] EF Access Layer (Rahul): builder enablement team surveyed 50+ teams; direct contacts for 3,000+ L1 devs
- [01:50:42] jochem-brouwer: large influx of AI-generated EIPs; EIPIP call Wednesday Nov 18 16:00 UTC to discuss AI integration into review process

Action items:
- Review and merge specs PRs #3948 and #3982 (deployed-idiom invariant corpus and chain invariant checks) (EF specs team)
- Decide on Glamsterdam path forward (ship 8037 as-is vs. changes) and agree on Hoodi date (All core devs (ACDE Thursday))
- Coordinate outreach to remaining affected L2/app teams not yet triaging; use direct security contacts (Rahul (EF Access Layer))

Targets:
- Glamsterdam mainnet targeting January 2027 (per protocol signals from affected teams)
- EIPIP call: Wednesday November 18, 16:00 UTC — AI integration into EIP review process

## 2026-11-12 — ACDC #191 - November 12, 2026

Folder: `sources/calls/acdc/2026-11-12_191/` — transcript: yes, summary: yes

Decisions:
- [00:18:16] consensus-specs PR#5770 (block hash gossip check) deferred; decision to follow ACDT Monday and Sepolia/8037 resolution
- [01:09:31] BLS decoupled Consensus is dead; DC work must proceed as PQ-DC only
- [01:20:34] PFI for Hegota: EIP-8483 (Post-Quantum material registration for validators and builders)
- [01:23:25] EIP-8198 (Quick Slots) moved from CFI to DFI; champion Caspar Schwarz-Schilling (Ethlabs) withdrawing it to prioritize PQ
- [01:29:31] ACDC #192 to proceed on November 26 (Thanksgiving) as scheduled; no irrevocable decisions if key attendees absent

Highlights:
- [00:08:10] EL repricing EIPs 8037/8038 ongoing; ACDT Monday will cover audit findings
- [00:08:45] Toni tested malicious ePBS payloads on devnet 8: oversized/invalid payloads can cause up to 12s EL execution time; Besu issue already fixed; cross-layer discussion flagged for Monday ACDT
- [00:11:41] consensus-specs PR#5770 (align execution payload gossip validation with fork choice) deferred pending EL clarity on 8037/8038 and Sepolia status; cayman to open payload-root-in-bid PR as alternative
- [00:27:22] Rough consensus: threat level is DEFCON 2–3; Cambridge experts moved Q-Day estimate from 2032 (2025) to 2029 (2026); AI math capabilities accelerating
- [00:46:52] Justin Drake: EF investigating whether cryptographic breaks may already be withheld; will publish findings (positive or negative) within weeks
- [01:09:31] BLS decoupled Consensus declared dead; any DC work must target PQ-DC directly
- [01:10:08] LeanVM production-readiness target: January 2027; formal audits to begin February 1; LeanXMSS and LeanSPHINCS trusted codebase already minimal
- [00:51:16] FOCIL status contested: CL complexity manageable but PQ interaction and DC compatibility unclear; decision deferred to future call
- [00:57:07] PQ Gasper explored as faster path; feasibility uncertain — aggregation, bandwidth, and non-finality handling all require deep investigation before committing
- [01:03:15] Potuz: top priority is committing to a PQ signature scheme publicly so ecosystem (staking pools, hardware wallets, users) can begin migration planning
- [01:17:02] Post-quantum TLS: ~80% of CL network already uses hybrid key exchange via go-libp2p; EL networking (node identity, discovery) needs additional work — Felix (Geth) to present soon
- [01:20:34] EIP-8483 (PQ material registration): allows validators/builders to register PQ keys pre-fork via execution requests; system contract deployable immediately once scheme is finalized; hard fork only needed to copy data to beacon state; PFI'd out of band

Action items:
- Join interop channel and discuss oversized/invalid ePBS payload handling; bring findings to Monday ACDT (EL and CL client teams)
- cayman to open PR adding payload root to bid as clean alternative to CL-side RLP/block-hash check (cayman (Lodestar))
- Commit to PQ signature scheme publicly and communicate to ecosystem (validators, hardware wallet makers, staking pools) (EF / core devs)

Targets:
- LeanVM production-ready — January 2027; formal audits begin February 1, 2027
- ACDC #192 — November 26, 2026

## 2026-11-11 — Post Quantum Transaction Signatures (PQTS) Breakout #18 - November 11, 2026

Folder: `sources/calls/pqts/2026-11-11_018/` — transcript: yes, summary: yes

Decisions:
- [00:08:30] No final decision on Lean SPHINCS lifetime parameter; both 2^24 and 2^30 remain under consideration pending benchmarks
- [00:29:29] Ethereum L1 PQTS remains committed to hash-based signatures; Falcon tracked for ecosystem awareness only

Highlights:
- [00:08:12] Lean SPHINCS lifetime debate still open: 2^30 (Antonio, who would accept starting at 2^24) vs. 2^24 (Matteo Vena / Project 11); Emile stated no strong opinion this call. Antonio: 2^24 = ~16M signatures, enough, but small enough that he doesn't want the anxiety of counting
- [00:09:30] Matteo warns larger lifetime hurts performance on constrained hardware (MPC, hardware signers); benchmarks and alternative solutions to be published in the coming days or next week
- [00:12:52] Daisugi testnet live with an intermediate Lean SPHINCS parameter set chosen by Project 11; next deployment will use the sphincs.art parameters agreed 2 weeks ago
- [00:14:30] Amit presented fixed-point Falcon on Cortex-M4: eliminates floating-point dependency, only 2-bit security loss, ~9.1M cycles for Falcon-512 and ~19.3M for Falcon-1024 (2x Dilithium gap, down from 4x)
- [00:28:40] Paper submitted to CHES 2027 in mid-October; not yet peer-reviewed; preprint at https://eprint.iacr.org/2026/2431
- [00:29:29] Group reaffirmed: Ethereum L1 committed to hash-based signatures; Falcon tracked for ecosystem awareness (L2s, account abstraction). Emile noted EIP-8288 would allow Falcon on L1 in future; Solana has committed to Falcon

Action items:
- Coordinate with EthPandaOps to expand Daisugi testnet and deploy sphincs.art parameters with traffic generation (Antonio Sanso / EthPandaOps)
- Publish benchmarks and alternative solutions for Lean SPHINCS parameter set trade-offs (Matteo Vena's team)

Targets:
- Daisugi expanded testnet with sphincs.art parameters — ~2 weeks (next call)

## 2026-11-11 — Encrypt The Mempool #12 - November 11, 2026

Folder: `sources/calls/etm/2026-11-11_012/` — transcript: yes, summary: yes

Decisions:
- [00:07:57] Optionality problem decoupled from EIP-8184; to be addressed in a separate follow-on EIP
- [00:29:39] No schedule pressure on encrypted mempool; prototype in background, cadence remains monthly check-ins

Highlights:
- [00:07:57] Optionality problem factored out of EIP-8184 (Lucid) into a separate EIP to reduce cognitive overhead
- [00:22:38] EIP-8491 (key publisher priority list) published by Jannik; technically same proposal as prior patch to Lucid, with added rationale
- [00:15:38] Key publisher priority list addresses probabilistic front-running but not proposer-latency optionality abuse (spam risk remains)
- [00:17:10] Blind sandwich paper methodology questioned: no null hypothesis baseline; Ethereum findings described as a 'nothing burger'; findings on other chains more damning
- [00:21:01] Paper may evidence trust violations in private mempools (relay leakage), which indirectly strengthens the encrypted mempool case
- [00:09:28] consensus-specs#5403 stalled awaiting CL dev review; DOMAIN_SEALED_TRANSACTION_KEY_TIMELINESS and key publisher suffix are open to-do items needing EIP author input
- [00:29:25] Encrypted mempool inclusion before I-Star deemed completely unrealistic; realistic target is J-Star at earliest
- [00:28:43] Post-quantum timeline expected to accelerate significantly (raised in the Hegota context); next ACD calls anticipated to be contentious

Action items:
- Update consensus-specs#5403 to reflect EIP-8491 changes (commitments, signature fields, validity check) (Boma (Mercy))
- Add note to consensus-specs#5403 requesting CL dev input on DOMAIN_SEALED_TRANSACTION_KEY_TIMELINESS (Justin Florentine)

