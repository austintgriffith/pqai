# The forks

*As of 2026-12-17; Dec 18–19 updates added. Hegotá's execution scope was mostly settled on Dec 17 (ACDE #251, see [scope](hegota-scope.md)). Everything after Hegotá is a rough estimate.*

Main source: [pq.ethereum.org/plan](https://pq.ethereum.org/plan/) (updated Dec 10), which follows strawmap.org (Nov 27 revision) and the EF's PQAI #2 post (Dec 8).

## Summary

| Fork | When | PQ content | Status |
|---|---|---|---|
| **Glamsterdam** | Jan 26, 2027 (kept at ACDC #193, Dec 10) | None | On Sepolia since Oct 6. Hoodi on Dec 15. |
| **Hegotá** | Q1 2027 (EF's preference) | PQ accounts via Frames + leanSPHINCS. Validators pre-register PQ keys. | Execution scope mostly settled Dec 17 ([scope](hegota-scope.md)). Spec freeze aimed for Dec 29. |
| **I\*** (consensus half named **Izar**, Dec 10) | H1 2027 (target). EF calendar, Dec 18: April 2027 if pq-orbit, August 2027 if pq-gasper. | Validators sign with leanXMSS. PQ blobs. Signature aggregation. | Design open |
| **J\*** | No date | ECDSA retired. Hash-based L1. | Far out |
| K\* and later | No date | Blob transaction removal, maybe more | Uncertain |

Austin's guess going in: three forks in 2027 — Glamsterdam for scaling, Hegotá for Frames with everything non-PQAI stripped out, then I\* for the consensus layer (validators, BLS). **That matches the current plan.** Two things to add: there is a push to get post-quantum consensus live in Q1 too (pq-orbit, below), and the "ECDSA is gone" step is a fourth fork, J\*.

## Glamsterdam

Scaling, already in motion. No PQ content.

- Headliners: ePBS (EIP-7732) and block-level access lists (EIP-7928).
- On Sepolia since Oct 6, 2026. The gas limit was raised to 200M after the fork (Forkcast summary of ACDE #247).
- Hoodi testnet fork: Dec 15, 2026. An earlier October Hoodi date was pulled (Forkcast summary of ACDE #248).
- Mainnet: Jan 26, 2027 (epoch 505600) if Hoodi goes well (ACDE #250). Lido asked for Feb 2; ACDC #193 declined on Dec 10 and kept Jan 26.
- Glamsterdam's gas change (EIP-8037) breaks up to about 10–15K contracts with hardcoded gas (the highest estimate, ACDT #103). Core devs chose to ship it unchanged. Changing or postponing Glamsterdam would put PQ accounts about 4 months later (Ansgar Dietrichs, ACDT #103 chat). See [calls](calls.md).
- Ethlabs' position: ship it as planned. Its scaling is the capacity "pqai-ready" runs on.

## Hegotá — post-quantum execution

The fork got rescoped in about four weeks, from a normal feature fork to a PQAI-only fork. Josh Rudolf (Ethlabs), Dec 7: "Ethereum's upcoming upgrade (Hegota) will be PQAI-only, and targeting March/April release at the latest."

Status letters below are from [Forkcast](https://forkcast.org/pqai/) (Dec 10): SFI = scheduled, CFI = considered, DFI = declined (7851's September decline has to be reverted).

**In:**

- **Frame transactions (EIP-8141).** The headliner. Accounts define their own signature check. See [tech](tech.md).
- **leanSPHINCS in a PROOF frame.** The signature rides in its own frame and is verified outside the EVM. Picked from four designs at ACDT #105. Each transaction carries the full 5,646-byte signature and the 36-byte key (the EIP moved to this set on Dec 11; the repo went to 6,772 bytes on Dec 14 and the EIP has not followed; [tech](tech.md)). Opt-in.
- **A way to retire the old ECDSA key.** Candidate is SETSELFDELEGATE (EIP-7851), picked over SETCODEFROM (EIP-8298) on Dec 8. Plus restricted `ecRecover` (EIP-8151), which is contested.
- **Validator PQ key registration (EIP-8483).** Validators register a leanXMSS key next to their BLS key. "Registering is additive and activates nothing on its own." Scheduled at ACDC #193 (Dec 10), straight from proposed. Toni Wahrstätter says it "doesn't even need to wait for the fork and will likely happen before."
- **No new BLS withdrawal credentials (EIP-8365).** Scheduled (ACDC #193). Existing validators untouched. A deposit that would create a new `0x00` validator is skipped and the ETH is lost.

**Out:**

- **FOCIL (EIP-7805).** Was the consensus headliner. Its own champions withdrew it Dec 3. All six execution clients back removal. ACDC #193 declined it formally on Dec 10.
- **EIP-8334, EIP-8383, EIP-8411.** Declined at ACDC #193.
- **Quick Slots (EIP-8198).** Ethlabs withdrew it Nov 11 to free up engineers. Declined.
- **ML-DSA precompiles (EIP-8355).** Declined. The bet is on hash-based, not lattice. Adding a NIST scheme was raised again at ACDT #106 and met pushback.
- **Signature aggregation (EIP-8288).** Not expected for Hegotá (ACDT #105).
- **A single built-in PQ transaction type** instead of Frames. Dropped at ACDE #249 for lack of support.

**What it gives you:** the EF says Hegotá "effectively provides full in-protocol PQAI security on the Execution Layer." But only for accounts that opt in. Nobody is migrated automatically.

**What it does not give you:** post-quantum consensus or post-quantum blobs. If curves broke between Hegotá and I\*, rollups could fall back to calldata at higher cost.

**Consensus side of Hegotá** (ACDT #106): key pre-registration (8483), no new 0x00 withdrawal credentials, and removing eth1 data (8015). Small on purpose.

**Devnets:** hegota-devnet-0 (first joint devnet). Target was Dec 11; it launched Dec 14 with 100% participation, running frame transactions and frame fuzzers (ACDT #107). It runs the old 144-bit signature sets. hegota-devnet-1 is cut Dec 21 and launches Dec 21–23 with the 160-bit sets ([draft spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-1), Dec 19; it was aimed at Dec 18); Barnabas hopes it is the mainnet spec. The draft calls the two halves Bogota (execution) and Heze (consensus). A devnet-2 is expected for final gas values. Daisugi (PQ user transactions with aggregation): shutting it down was suggested at ACDT #105; the EF site still listed it as live on Dec 10. bogota-devnet-3 was skipped.

**Timing:** EF favors Q1 2027 mainnet. Ethlabs says March/April at the latest. At ACDT #106 the range debated was end of Q1 to May or June, with no agreement.

**Before the fork:** Josh Rudolf (Ethlabs) says users will be able to upgrade to full PQAI accounts "on the order of weeks (no hard fork necessary)" through smart accounts.

## The consensus question — who gets there first

Replacing BLS is the hard part. BLS squeezes thousands of votes into 96 bytes. Hash-based signatures are about 2.2 KB each (2,264 bytes at 160-bit, EIP-8483 on Dec 17; 1,894 at 144-bit) and can't be combined natively. Three paths:

| Path | What | Needs | When |
|---|---|---|---|
| **pq-orbit** | Today's Gasper, swap BLS for leanXMSS, no aggregation. Cap attesters at ~8k–16k per epoch and rotate (4K–16K as said at ACDC #193). | Nothing new | ~Q1 2027 |
| **pq-gasper** | Gasper with leanVM aggregation. All validators attest. | leanVM (one implementation, the bottleneck) | ~H1 2027, "very uncertain" |
| **pq-dc** | Decoupled consensus. Full Gasper replacement. | leanVM + new protocol | H2 2027 |

**pq-orbit** (Ethlabs, Dec 10) is the new proposal to watch:

- 8,192 attester seats per epoch. 7/8 go to the top validators by stake ("core", attest every epoch). 1/8 are sampled from everyone else ("orbit").
- Proposers are still picked from the whole validator set. Entry stays at 32 ETH.
- MaxEB goes from 2,048 to 8,192 ETH to push consolidation.
- Cost: lower economic security until stake consolidates. Ethlabs expects 60–80% of today's (the post's text; its comparison table and the [slides](https://x.com/ethlabs_org/status/2131100134620434789) say 60–90%).
- Ethlabs' own schedule: a devnet in 1–2 weeks, a testnet in 2 months. It puts leanVM at "ready Mar–Jul 2027, then audits + testnets".
- Small stakers attest rarely, with rewards and penalties scaled up. More variance.
- It is a stepping stone. Full participation comes back with leanVM.
- With today's 2,048 ETH cap, a 6,000-seat core can hold at most ~12.6M ETH, about 29% of stake. At 8,192 ETH it could hold ~50M, more than all stake today. That is why the cap goes up.
- First simulations suggest even 32,000 attesters could work if blocks travel in chunks.

First replies on the [forum thread](https://ethereum-magicians.org/t/the-fastest-path-to-pqai-consensus-pq-orbit/30718) (Dec 10):

- **Anders Elowsson:** an operator who stays outside the core earns the same per ETH while exposing less stake to accidental slashing. So why consolidate? He suggests a consolidation incentive.
- **Dschawid:** the numbers imply the rotating seats add almost no weight to finality. In the low scenario, finality rests on ~7,000 seats holding ~60% of stake. He also asks how the 8.8M and ~4M revert-cost figures fit together. No answer yet.
- **Jerome de Tychey:** "censorship resistance stays as high as today" is a stretch. More exact: proposer-level censorship resistance is unchanged; fork-choice resistance is weaker while the core is concentrated. On the Dec 5 validator set, about 70% of blocks would come from outside the core. He built a [simulator on today's validators](https://curve.detychey.tech/pqorbit/).
- **Pavlo Tvardovskyi:** leanXMSS keys are stateful. What stops a key reusing a leaf after a backup restore, a migration, a failover or two signers running at once? He wants that written into the transition plan.

**Why a fixed core is acceptable, per one of the authors.** Francesco D'Amato's [Day 6 note](https://x.com/fradamt/status/2131170183687401652) (Dec 10) gives the argument. It is his case for the proposal, not a decision:

- Small stakers do two jobs. One is censorship resistance through proposing, and later FOCIL. The other is being a "reserve army in high state of alert": if the largest stakers collude to hard fork, the small ones already run nodes and already stake, so a minority fork has a base.
- pq-orbit keeps both. Everyone proposes as today, with no core/orbit difference. Orbit validators get about the same incentives, with more variance.
- The cap is "few thousands" of attesters per epoch. Everyone votes every epoch again "a few months later", once leanVM aggregation is ready.
- His timing: a fully PQAI Ethereum, execution and consensus, "maybe even in Q1".

**How the consensus-call chair sees it.** Ben Edgington chairs ACDC. His [personal post](https://hackmd.io/@benjaminion/view-from-the-chair-0) (Dec 9) is the most sober read:

- No consensus approach is chosen yet. "In under a month we have completely reworked the roadmap," from about three years to maybe three or four months.
- Decoupled consensus is "undoubtedly the right long-term solution," maybe late 2027.
- PQ Gasper is "more complex than it first appears." Around mid-2027.
- The no-aggregation path is "the DEFCON 1 scenario." About 500 signatures fit in a block, so about 16,000 validators can vote on finality. There are over 730,000 today. "Above all, this would be strictly temporary."
- He wants a real threat model for consensus. A few broken validator keys do little damage, unlike broken account keys. Forged mass slashing could be averted by turning slashing down for a while. Right now "there is just a sense of maximum doom."
- "I worry about moving fast and breaking things." "I worry about moving too slowly and getting broken."

**What the calls add** (details in [calls](calls.md)):

- "FastPath" and pq-orbit are the same family of idea. FastPath was first shown at PQ-CL #8 on Dec 8 as: take the top 16,000 or so validators by stake. pq-orbit (Dec 10) is the written-up version, with rotating seats for small validators.
- The choice between PQ Gasper and decoupled consensus was due end of January. At ACDC #193 (Dec 10) no choice was made. The Izar headliner is decided in January, and likely not at the next ACDC (now Dec 22). Decoupled consensus was called "out of the picture at this point" for the first step (Francesco D'Amato).
- Potuz doubts more than ~5,000 attesters works without deep networking changes, because healing a fork needs several attestations per validator in one block.
- Validators that don't register a PQ key are exited at the PQ fork, with a withdrawal delay of about 73 days.
- Settled in the draft on Dec 14: `0x01` validators can register too ([EIPs #12861](https://github.com/ethereum/EIPs/pull/12861)). The argument before that: should only 0x02 (compounding) validators be allowed to register? It pushes consolidation. It also risks losing Lido CSM home operators, who run 0x01 validators (PQ-CL #8). Rocket Pool "possibly" too, per one chat line at PQ-CL #3.
- Proposals to disable or cap attester slashing during the transition, so forged signatures can't mass-slash.

**Other signals (Dec 9–10):**

- "After today's ACDC, Ethereum is planning to be PQ on the EL and CL in H1 2027. Please help correct anybody that's still using 'by end of 2027'." (quoted by [lex_node](https://x.com/lex_node/status/2130687680245600745); the original is by @hanni_abu, Dec 9)
- Lido's gusakov: "Some say April-May is real" for the consensus layer.
- Big stakers consolidating makes the no-aggregation path much easier. There is a public push for Coinbase to consolidate its validators.
- Rocket Pool says it is in touch with the EF and Ethlabs. I have no saved statement from Lido.
- **Potuz (Prysm), Dec 14, asks operators to get ready** ([tweet](../sources/tweets/2026-12-14-potuz_eth-were-aiming-not-only.md)): the aim is PQ on the consensus layer by Q1 2027 too, and "three forks in the first few months of the year". Under 2,048 ETH per key: consolidate now, the normal way. Large providers: the PQ registration contract will let them say they want to go up to 256 × 32 = 8,192 ETH per validator. He warns of "a short window between the tooling being ready and the final delivery of the fork". This is one core dev's call to action, not a decision: the Izar path is still open, and how consolidation works is on the PQ-CL #10 agenda for Dec 15. His contract-field mechanism is option A there.
- Pushback in the replies, same day: Oisín Kyne (Obol) says 4x on the cap is too small to change behavior and big operators will fill core seats instead of merging; he suggests a far higher cap. Rémy Roy doubts large operators consolidate by Q1, given how slowly today's consolidation was taken up.

The EF plan page (Dec 10) names decoupled consensus the leading candidate for I\*, but expects it to follow the first PQ consensus (PQ Gasper or PQ Orbit), not be the first step. A related idea, "FastPath" (ship the first PQ fork without leanVM aggregation), was heard at PQ-CL #8 on Dec 8. Which fork a no-aggregation consensus switch lands in is undecided.

## I\* (Izar) — full PQAI

ACDC #193 named the consensus upgrade Izar on Dec 10. The execution half has no name yet. Its headliner gets decided in January.

**Dec 16–19:**

- The consensus specs added Izar as a shared base for both pq-gasper and pq-orbit ([commit](https://github.com/ethereum/consensus-specs/commit/16d41698f890079bacc7e7f8e3b37661b4c55e67), EF plan page Dec 16). The choice is still open.
- orb-devnet-0, testing pq-orbit from genesis, launched Dec 17 and finalizes ([explorer](https://dora.orb-devnet-0.ethpandaops.io/), EF plan page).
- The EF calendar (Dec 18) pencils Izar at April 2027 if pq-orbit wins, August 2027 if pq-gasper. Targets, not decisions.
- **Attester slashings are off from Glamsterdam until Izar** (PQ-CL #11, Dec 18; EIP-8560). Izar turns them back on, once validators sign with leanXMSS. Ratification is due on the next consensus call.
- A new deposit contract for Izar (EIP-8394) is being designed against front-running by staking pool operators. Feeding it keys from Hegotá's registration was opposed by Potuz as a risk to Hegotá's date ([calls](calls.md)).

Target H1 2027. Aggregation depends on leanVM. Under pq-orbit, validator signatures would ship without it.

- **leanXMSS attestations.** Validators sign with hash-based signatures, aggregated by leanVM proofs. Replaces BLS. Validators without a registered PQ key are exited at the fork (PQ-CL #2, Nov 18).
- **leanDA sampling.** Hash-based commitments replace KZG for blobs (EIP-8479).
- **leanSPHINCS aggregation.** Many transaction signatures proven in one leanVM proof (EIP-8288). This is what makes PQ transactions cheap and gets capacity back.
- **Decoupled consensus.** A redesigned consensus. Now expected after the first PQ consensus step, about H2 2027.
- Possibly FOCIL comes back here.

This is Ethlabs' "pqai-scaled".

**Vitalik wants a small, fast I\*.** "We should sprint an I\* containing just EIP-8288 with leanPCS and maybe one or two other tiny things and get that on mainnet by June." His reason is privacy protocols, which just lost BN254. leanPCS makes post-quantum ZK proofs cheap to verify onchain. Toni Wahrstätter (Dec 8) called keyed nonces (EIP-8250) and recent roots (EIP-8272) "lined up" for privacy apps. Both were declined for Hegotá on Dec 17 ([Hegotá scope](hegota-scope.md)).

## J\* — post-quantum by default

- PQ accounts are the default. ECDSA is retired.
- Consensus, data and execution all hash-based.
- How existing accounts lose their ECDSA key is an open question.

## The fallback

**MV-PQ**: the original 2029 plan included a minimum viable contingency to keep Ethereum running through Q-day with reduced guarantees. It is "a fallback if the full path is not ready in time, not a step on it." There is also EIP-8425 (Quantum Freeze), an emergency measure.

## How the target moved

| Date | Target | Who |
|---|---|---|
| Sep 7, 2026 | Dec 2029 | EF Protocol |
| Nov 3 | Dec 2028 | Justin Drake, Devcon 8 |
| Nov 11 | 2027 | Ethlabs, pqai27 |
| Dec 2–8 | H1 2027, Hegotá Q1 2027 | EF |
