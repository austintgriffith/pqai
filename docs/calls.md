# The core dev calls

*As of 2026-12-12. Covers Nov 16 – Dec 11, 2026. Older calls are stale.*

Ethereum decides things on public calls. Every call gets an official transcript, chat log and AI-written summary within hours. This doc is the last month of those calls, boiled down to what matters for PQAI.

**Where this comes from:** the summaries (`tldr.json`, `key_decisions.json`) on [forkcast.org](https://forkcast.org/calls/). On Dec 10 every line here was checked against the stored transcripts and chats. Words in quote marks are the speaker's own. Still check the transcript before repeating something in public.

## The calls

| Call | When | Decides |
|---|---|---|
| **ACDE** (execution) | Thursdays, every other week | Execution-layer fork scope: transactions, EVM, accounts |
| **ACDC** (consensus) | Thursdays, the other weeks | Consensus-layer fork scope: validators, attestations |
| **ACDT** (testing) | Mondays | Devnets and whether a fork is on schedule |
| **PQ-EL breakout** | Tuesdays, new Dec 8 | Post-quantum accounts and the Hegotá execution scope |
| **PQ-CL breakout** | 1–3 a week since Nov 17 | Post-quantum validators |
| **PQTS** | Every two weeks | The account signature scheme (leanSPHINCS) |
| Frames, FOCIL, P2P | Varies | Feed into the above |

Breakouts work things out. ACDE and ACDC make it official.

## Where things stand after these calls

**Official (ACDE or ACDC):**

- Glamsterdam ships as-is. Hoodi testnet Dec 15, 19:12 UTC. Mainnet **Jan 26, 2027** (epoch 505600) if Hoodi is clean. (ACDC #192, ACDE #250, ACDC #193)
- Frames (EIP-8141) is the vehicle for PQ accounts. A built-in PQ transaction type had "absolutely zero support". (ACDE #249)
- **FOCIL (EIP-7805) is out of Hegotá.** Its champions withdrew it and six of six execution clients agreed (ACDE #250). Declined at ACDC #193. So were EIP-8334, 8383 and 8411.
- **Hegotá consensus side:** EIP-8483 key registration, EIP-8365 no new `0x00` validators, EIP-8015. All scheduled. (ACDC #193)

**Agreed in a breakout or testing call, not ratified:**

- The PQ signature rides in a **PROOF frame**. Four designs were compared; the call converged on this one and froze it for the next devnet. (ACDT #105)
- No signature aggregation in the first PQ devnets. "Let's go for no aggregation, and let's do some benchmark." (PQTS #19)
- Validators register PQ keys using their **withdrawal credentials**. People spoke for it at PQ-CL #1; nobody called a decision. It is how EIP-8483 works.
- Validators that don't register are **exited at the PQ fork**, with a 16,384-epoch (about 73 days) withdrawal delay. In the spec; "we can discuss this more later". (PQ-CL #2)
- leanXMSS is a **single-layer** tree with a 2^32 lifetime. Two-layer dropped. (PQ-CL #7)
- Post-quantum proofs won't travel over gossipsub. New protocols on top of Waggle; the proof one is called WOOF. (P2P #12)
- **SETSELFDELEGATE (EIP-7851) instead of SETCODEFROM (EIP-8298)** as the "candidate path" for retiring an account's old key. No veto at PQ-EL #1. Needs its September decline reversed.
- **Hegotá is PQ-only.** Execution for hegota-devnet-0: 8141, 8151, and 7851 (ACDT #106 said 8298; PQ-EL #1 swapped it a day later). Consensus: 8483, 8365, 8015.

**Open:**

- **Hegotá date.** March, April, or May–June. No agreement. (ACDT #106)
- **Final Hegotá scope.** ACDE #251, Dec 17.
- **Whether EIP-8151 ships.** It may lock funds in old contracts.
- **How validators go post-quantum:** pq-gasper or pq-orbit (was "FastPath"). The Izar headliner is decided in January. (ACDC #193)
- **Who can register a PQ validator key.** Only 0x02 validators, or everyone.

## ACDC #193 (Dec 10)

Source: [Forkcast](https://forkcast.org/artifacts/acdc/2026-12-10_193/tldr.json). Checked against the transcript.

**Decided**

- **Glamsterdam mainnet stays Jan 26, 2027.** Lido's request for Feb 2 was declined.
- **Out of Hegotá (declined):** FOCIL (EIP-7805), EIP-8334, EIP-8383, EIP-8411.
- **In Hegotá (scheduled):** EIP-8483 validator PQ key registration (straight from proposed to scheduled), EIP-8365 no new 0x00 validators (deposits after the fork are burned; scheduled "without Barnabas' changes"), EIP-8015. Potuz called 8483 "just a shell" with changes still coming.
- **The I\* consensus upgrade is named Izar.** The execution half has no name yet.
- **Next ACDC:** Dec 22, a Tuesday. The agenda issue said Dec 24 for a few days, then moved back ([pm #2346](https://github.com/ethereum/pm/issues/2346), read Dec 14). ACDC and ACDE may each decide things for the other layer.

**Agreed in principle**

- Limit or disable attester slashings, shipped with Glamsterdam as a soft fork. The cap (0, 512 or other) is not set; it should be "before the end of the year". An EIP still has to be written.

**Not decided**

- **The consensus path.** Francesco D'Amato, presenting: pq-dc is "not really an option" for the first step. That is his view, not a ruling. The choice is pq-gasper (needs leanVM) or pq-orbit (no dependency, smaller attester set). Both stay open. Ben Edgington: Izar's headliner gets decided in January.
- EIP-8148 stays "considered" until the fate of 0x01 validators is decided. Potuz: "pencil in that it's not going to be included by default".
- Retiring 0x00 validators (EIP-8433): not taken further. Ben Edgington: "we will not PFI this". Others said Izar is a better place. Nothing was moved.
- The Hegotá timeline was taken offline. The consolidation speed-up that ACDT #106 sent here does not appear in the transcript.
- "Urgent mode" for ACD was proposed, not switched on.

**Said on the call**

- leanXMSS signatures are now 1.8 KiB, down from 2.2.
- Without leanVM aggregation, block size caps attesters at about 4K–16K.
- By Jan 31: "extreme confidence that the spec is correct and secure" for leanVM. The Rust prover (~10K lines) is the main risk.
- hegota-devnet-0 launches Dec 11.

**Not on this call:** EIP-7851 (SETSELFDELEGATE). It is not in the transcript or chat. That is an execution-layer item; watch ACDE #251 on Dec 17.

## Call by call, newest first

### Dec 14 — ACDT #107: devnet-0 is live, 160 bits lands

Checked against the transcript (`sources/calls/acdt/2026-12-14_107/`).

- **hegota-devnet-0 launched Dec 14.** 100% participation. Frame transactions and frame fuzzers are running. consensus-specs v1.7.0-beta.6, leanVM 0.23.0-beta3 (Barnabas).
- **160-bit security.** Kev: "we're moving from 144 to 160 bits of security, and this will sort of be the new standard for the Ethereum protocol." Vitalik: "almost even tentative soft consensus on the 160 thing." Nobody objected. No formal decision was recorded. This reverses ACDT #106's pick of 144.
- New sizes (Kev): leanSPHINCS about 6.7 KB with a 40-byte key; leanXMSS about 2,200 bytes with a 40-byte key. Checking a leanSPHINCS signature onchain is about 92,000 gas without calldata. Ledger Nano S+: about 15 seconds to sign, 1.8 minutes to make a key.
- devnet-0 runs the old sets, so it is "not the last version of the signature scheme" (Barnabas). A new leanVM release is needed. The validator registration contract must go from 36-byte to 40-byte keys.
- leanVM, leanSPHINCS and leanXMSS now live in three separate repos.
- **hegota-devnet-1:** aimed at Friday Dec 18, after this week's workshop. Barnabas: "devnet 1 should be the spec that we are targeting on mainnet... at least that's my hope." A hope, not a decision.
- **hegota-devnet-2** is expected for final gas values, after clients are benchmarked on devnet-1 (Maria Silva).
- **How a frame transaction is hashed: open.** Three options (Vitalik): RLP as today; SSZ with SHA-256; SSZ with Keccak/SHAKE and 40-byte words. The third could be "plausibly a final form". lightclient is wary. Etan: "hash function is open." To be worked out at the workshop.
- A 40-byte hash does not fit one EVM word. Short-term plan for the frame message hash: an opcode that pushes it in two parts, or pass it in calldata (Vitalik). Longer term is parked.
- **EIP-8151 is the top benchmarking item.** It adds state reads to ecRecover, so the price would rise and break contracts. Jochem's proposal: base cost 3,000 to 2,800, so a warm address still costs 3,000. Not decided.
- EIP-8483 fields or EIP-8148: sent to PQ-CL #10 (Dec 15).
- Glamsterdam: Hoodi Dec 15, 19:12 UTC. Mainnet Jan 26, 2027, 14:40 UTC. Prysm had two shadow-fork bugs; fixes exist, a release was asked for.

### Dec 11 — PQ-CL #9: the registration contract

From the summary; the quoted lines are checked against the transcript.

- **pq-orbit:** Francesco D'Amato cleaned up the spec and wants reviewers. It sets 6,144 core seats and 2,048 orbit seats, about 8K attesters. No aggregation; signatures are just concatenated.
- **When to choose:** Justin Traglia: "I would like to make a decision on it on ACDC on December 22nd." Barnabas pushed back; Traglia: "It would be pretty rushed, 11 days." Not settled.
- **The open fight: how validators consolidate.** Option A: add a target pubkey and a sweep threshold to the EIP-8483 registration contract (Potuz). Option B: put EIP-8148 in Hegotá and keep the contract simple (Lido, Barnabas). Barnabé Monnot writes up both by Monday. **Decision Tuesday Dec 15.**
- **Potuz:** "the API of the contract should be frozen next week." Pools and key tooling are blocked until it is.
- **Devnets:** pq-devnet-2 ran gossipsub on 186 nodes; pq-devnet-3 runs WOOF. A new pq-gasper devnet and a pq-orbit devnet are both aimed for next week. leanXMSS: "it was 2.2 kilobytes, and now it's 1.8".
- **Distributed validators:** Obol says MPC for XMSS now looks workable. Not on the critical path.

### Dec 8 — PQ-CL #8: FastPath arrives

- pq-devnet-2 launched.
- **Francesco's FastPath:** drop leanVM aggregation. Only the top ~16,000 validators by stake attest. Everyone else still proposes and gets "some portion" of rewards until leanVM ships. Deposits outside the top 16,000 would be refunded. Nobody is exited except validators that never registered.
- Why 16,000: at ~2 KB a signature, 16,000 attestations is already a 1 MB block.
- **Potuz** supports forking without leanVM but sees problems. Healing a fork needs 3–4 attestations per validator in a block, not one, so he doubts more than ~5,000 validators works without deep networking changes. His biggest worry is the staking landscape: small Lido CSM operators "will just be gone."
- **Oisin:** the top 30 operators run 66% of validators and 73% of stake. 7,252 small operators hold 3.4%.
- **Lido (Greg K):** registration was planned for 0x02 validators only, but CSM validators are 0x01.
- **Barnabé:** FastPath reaches mainnet at least a quarter sooner than waiting for leanVM.
- **Ben Edgington:** give the community a real choice with timelines attached. Don't gut the validator set so far that Ethereum isn't worth defending.
- **"danny":** assume the threats are real and compounding. Move extremely fast.
- No decision. PQ Gasper stays the default while FastPath gets its own spec branch. A decision was floated for Dec 15 or a special ACDC on Dec 22; ACDC #193 then moved it to January.

### Dec 8 — PQ-EL #1: how accounts retire their old key

- **SETSELFDELEGATE chosen over SETCODEFROM** because of SETCODEFROM's "unknown unknowns." No veto.
  - Why, from the transcript (27:00 to 58:00):
    - Toni Wahrstaetter: with SETCODEFROM, frames "would have to scan contracts" for the opcode "because they could cause mass invalidation" in the mempool. That was "just one" unknown. SETSELFDELEGATE is "the less risky option" on a fast timeline. Without those side effects he "would have also been for SETCODEFROM".
    - lightclient: "in general, preferred" SETCODEFROM but switched, given "the unknown unknowns, and the timeline". A self-delegation can be converted to a code hash in a later fork.
    - Vitalik: neither is "fatal". Each adds a different debt; SETCODEFROM "will require something else to handle BALs".
    - CPerezz: fine with whichever is easier, so the fork is not delayed. His warning: without SETCODEFROM "it will be much harder to reason about the protocol in future upgrades".
    - Ben Adams was the main holdout for SETCODEFROM: if it comes later, SETSELFDELEGATE becomes a dead opcode.
    - Set-key was already off the table: flagged the day before as something that "might not be natively offered" (Toni). A chat question asking why got no recorded answer I found.
- leanSPHINCS parameters: final freeze Friday Dec 11. After it, "core devs should be able to just start assuming that this is not gonna change" (Kev).
- **EIP-8151 is riskier than it looked.** About 1,000 multisigs could lock funds if a signer migrates and `ecRecover` stops working for them. Also hits Optimism fault proofs and contracts with hardcoded gas. Findings: [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis).
- Toni's fix (PR 12862): a migrated account can vouch for one signature. Accepted into hegota-devnet-0 "for now", unless there was major protest within 24 hours.
- Not in devnet-0: a DELEGATECALL restriction, the SELFDESTRUCT refund, TCREATE. SSZ for frames goes to Discord. devnet-0 is not the final shape; devnet-1 takes ecosystem feedback.
- bogota-devnet-3 skipped. Next is the cross-layer hegota-devnet-0.
- Verify-frame gas stays at 100k for now; the decision was taken offline.
- Next PQ-EL: Tuesday Dec 15.

### Dec 7 — ACDT #106: PQ-only

- Broad support for stripping every non-PQ EIP from the next devnet.
- Signature specs soft-frozen: ~5.7 KB, 144-bit security (chosen over 160). It was 8 KB at 128-bit before. (Dec 14: the repo went to 160 anyway; see [tech](tech.md#leansphincs-as-of-dec-14).)
- A Solidity verifier costs ~400K gas if deployed before the fork.
- Ledger Nano S: key generation ~50 seconds, signing ~20 seconds.
- Timing: Kev says April is reasonable. Potuz wants to aim for March so mainnet lands in April. Ansgar says end of Q1 only works with 2–3 tiny EIPs, otherwise May–June.
- Proposals to speed consolidation and to disable slashing, both sent to ACDC.

### Dec 4 — PQ-CL #7

- Single-layer XMSS adopted.
- Potuz: the signature scheme must be final within about a week, because the contract to be deployed needs an audit before Hegotá. He calls it "the bottleneck".
- DVT operators can use any leaf counter. The protocol won't enforce slot order.

### Dec 3 — ACDE #250: the pivot

- FOCIL champions withdraw it, citing "more concrete threats and classical attacks to cryptography from the Frontier AI labs" (soispoke).
- Justin Drake on the call: a "classical attack, so no quantum computer required on elliptic curves". Announcement "in the coming hours".
- The PQ-EL breakout was created here. Three more EIPs were let in as proposed.
- All six execution clients: remove FOCIL.
- Glamsterdam mainnet penciled for Jan 26.
- EIP-8151 contentious: could lock funds, too last-minute for March.

### Dec 1 — PQ-CL #6

- pq-devnet-1 stable at 10,465 validators. Blobs still use KZG.
- pq-devnet-2 costs about $40K a month, so it runs for two days.
- Justin Traglia: the PQ Gasper vs decoupled consensus deadline "should be end of January".
- Potuz and Mark want the full PQ consensus switch as a fast-follow fork, not on the normal schedule.

### Nov 30 — ACDT #105

- PROOF frame: "everyone's kind of agreed" to freeze it for the next devnet (Guru).
- Shutting down the Daisugi devnet was suggested (Stefan), no objection. It lacks the Glamsterdam changes.

### Nov 26 — ACDC #192

- Glamsterdam ships with EIP-8037 unchanged. Hoodi date locked.
- FOCIL, per Barnabas's chat tally: against for Hegotá: Erigon, Nethermind, Vero, Ethlabs, Prysm, ethPandaOps, Toni, Geth. For a lite version: Besu, ethrex. For: the two champions and Lodestar. No decision.
- Keccak-256 proposed as the one hash (Kev).

### Nov 25 — PQTS #19

- Three stages: raw signatures first, then block-builder aggregation, then mempool aggregation.
- lightclient: users should not "have to migrate again. I think that that's, like, a failure."
- Safe's transaction service caps signatures under 5 KB.
- Hardware wallet makers want tree pruning. Others call it risky.

### Nov 17–27 — PQ-CL #1–#5: can Gasper go post-quantum?

- Aggregation is the bottleneck. Combining 16 proofs into 1 took 5 seconds on a $1,200 home machine and 15 on a cloud VPS. Later builds got it to 2–3 seconds.
- So attestations get included two slots late instead of one.
- Gossipsub can't carry the proofs: 200–300 Mbps spikes in simulation.
- If 0x02-only pushes consolidation, the validator set could drop from 800K to under 100K, which might remove the need for recursive aggregation.
- The pre-registration contract is about 4 months from mainnet (said Nov 27, before the rush).

### Nov 16–23 — Glamsterdam's gas problem (ACDT #103, #104, ACDE #249)

Not PQ, but it sets the Hegotá clock.

- EIP-8037 breaks contracts with hardcoded gas amounts. About 10–15K contracts out of 90M in "the highest estimates" (Marius). Immutable broken ones hold roughly $300–500K.
- About 200 findings from ChainSecurity (152) and the EF; Dedaub's are separate. At least 50 companies contacted.
- Cowswap and Safe were "a bit stressed out" (Rahul).
- Decision: no spec change. Any change restarts months of audits.
- "Glam is a precondition" (danceratopz). Changing or postponing it "would mean 4 months later for [post] quantum accounts with Hegota" (Ansgar, chat).

### Side calls (from the AI summaries only, not checked against transcripts)

- **FOCIL #48 (Dec 1), two days before FOCIL was withdrawn:** FOCIL works with either consensus path. After aggregation the worst case is one recursive proof per inclusion list. Writing FOCIL for decoupled consensus was put off.
- **Encrypt The Mempool #13 (Dec 9):** low attendance, "most regular participants focused on PQ work". The encrypted-mempool design (Lucid) is called broadly PQ-safe; its ticket signatures need to switch to Ethereum's PQ scheme once that is final.

## What to watch next

| Date | Call | What |
|---|---|---|
| Dec 15 | PQ-CL #10 ([pm #2344](https://github.com/ethereum/pm/issues/2344)) | How validators consolidate: contract fields or EIP-8148. Registration contract API freeze. |
| Dec 14 | ACDT #107 ([pm #2342](https://github.com/ethereum/pm/issues/2342)) | Done. See above. |
| Dec 15 | PQAI Community Call: App and Wallet Impact | 14:00 UTC. One-time call, posted Dec 10 ([pm #2343](https://github.com/ethereum/pm/issues/2343)). Overview of the migration EIPs, EIP-8151 breaking changes, frames' ecosystem impact, Q&A. No PQ-EL #2 agenda is posted as of Dec 10. Glamsterdam on Hoodi the same day. |
| Dec 15 | PQ-EL #2 | Set at PQ-EL #1 for this Tuesday. No agenda posted as of Dec 10. |
| Dec 17 | ACDE #251 | **Final Hegotá scope** |
| Dec 22 | ACDC #194 ([pm #2346](https://github.com/ethereum/pm/issues/2346)) | Slashing cap. The Izar headliner is not expected here; that is January. |

## How to refresh this

Run `python3 tools/sync_calls.py`. It downloads any new call files from Forkcast into `sources/calls/` and rebuilds [`sources/calls/INDEX.md`](../sources/calls/INDEX.md), which lists every call with its decisions. Then update this page from the new entries.

Raw endpoints, if needed: `https://forkcast.org/api/calls.json` and `https://forkcast.org/artifacts/{series}/{date}_{number}/{tldr.json,key_decisions.json,transcript_corrected.vtt,chat.txt}`. Agendas: `gh issue list --repo ethereum/pm`.
