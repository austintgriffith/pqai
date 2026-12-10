# The forks

*As of 2026-12-10. Hegotá's final scope is due Dec 17 (ACDE #251). Everything after Hegotá is a rough estimate.*

Main source: [pq.ethereum.org/plan](https://pq.ethereum.org/plan/) (updated Dec 9), which follows strawmap.org (Nov 27 revision) and the EF's PQAI #2 post (Dec 8).

## Summary

| Fork | When | PQ content | Status |
|---|---|---|---|
| **Glamsterdam** | Penciled in Jan 26, 2027 | None | On Sepolia since Oct 6. Hoodi on Dec 15. |
| **Hegotá** | Q1 2027 (EF's preference) | PQ accounts via Frames + leanSPHINCS. Validators pre-register PQ keys. | Scope being cut down. Final scope Dec 17. |
| **I\*** | H1 2027 (target) | Validators sign with leanXMSS. PQ blobs. Signature aggregation. | Design open |
| **J\*** | No date | ECDSA retired. Hash-based L1. | Far out |
| K\* and later | No date | Blob transaction removal, maybe more | Uncertain |

Austin's guess going in: three forks in 2027 — Glamsterdam for scaling, Hegotá for Frames with everything non-PQAI stripped out, then I\* for the consensus layer (validators, BLS). **That matches the current plan.** Two things to add: there is a push to get post-quantum consensus live in Q1 too (pq-orbit, below), and the "ECDSA is gone" step is a fourth fork, J\*.

## Glamsterdam

Scaling, already in motion. No PQ content.

- Headliners: ePBS (EIP-7732) and block-level access lists (EIP-7928).
- Running on Sepolia at a 200M gas limit since Oct 6, 2026.
- Hoodi testnet fork: Dec 15, 2026. An earlier October Hoodi date was pulled.
- Mainnet: pq.ethereum.org says "penciled in for 26 Jan 2027". Other sources say no date until Hoodi goes cleanly. Treat Jan 26 as soft.
- Ethlabs' position: ship it as planned. Its scaling is the capacity "pqai-ready" runs on.

## Hegotá — post-quantum execution

The fork got rescoped in about four weeks, from a normal feature fork to a minimal PQ fork.

**In:**

- **Frame transactions (EIP-8141).** The headliner. Accounts define their own signature check. See [tech](tech.md).
- **leanSPHINCS frame.** A hash-based signature accounts can use inside a frame transaction. Opt-in.
- **A way to retire the old ECDSA key.** Candidate is SETSELFDELEGATE (EIP-7851), picked over SETCODEFROM (EIP-8298) on Dec 8. Plus restricted `ecRecover` (EIP-8151), which is contested.
- **Validator PQ key registration (EIP-8483).** Validators register a leanXMSS key next to their BLS key. "Registering is additive and activates nothing on its own." Still only *proposed*.
- **No new BLS withdrawal credentials (EIP-8365).** Considered. Existing validators untouched.

**Out:**

- **FOCIL (EIP-7805).** Was the consensus headliner. Its own champions withdrew it Dec 3. All six execution clients back removal. Formal decision was due at ACDC #193 on Dec 10 — outcome not yet checked.
- **Quick Slots (EIP-8198).** Ethlabs withdrew it Nov 11 to free up engineers. Declined.
- **ML-DSA precompiles (EIP-8355).** Declined. The bet is on hash-based, not lattice.

**What it gives you:** the EF says Hegotá "effectively provides full in-protocol PQAI security on the Execution Layer." But only for accounts that opt in. Nobody is migrated automatically.

**What it does not give you:** post-quantum consensus or post-quantum blobs. If curves broke between Hegotá and I\*, rollups could fall back to calldata at higher cost.

**Devnets:** Daisugi (PQ user transactions, EIP-8288 on Frames), hegota-devnet-0 (first joint devnet, target Dec 11).

**Timing:** EF favors Q1 2027 mainnet. Other proposals run to May or June.

## The consensus question — who gets there first

Replacing BLS is the hard part. BLS squeezes thousands of votes into 96 bytes. Hash-based signatures are about 2.2–3 KB each and can't be combined natively. Three paths:

| Path | What | Needs | When |
|---|---|---|---|
| **pq-orbit** | Today's Gasper, swap BLS for leanXMSS, no aggregation. Cap attesters at ~8k–16k per epoch and rotate. | Nothing new | ~Q1 2027 |
| **pq-gasper** | Gasper with leanVM aggregation. All validators attest. | leanVM (one implementation, the bottleneck) | ~H1 2027, "very uncertain" |
| **pq-dc** | Decoupled consensus. Full Gasper replacement. | leanVM + new protocol | H2 2027 |

**pq-orbit** (Ethlabs, Dec 10) is the new proposal to watch:

- 8,192 attester seats per epoch. 7/8 go to the top validators by stake ("core", attest every epoch). 1/8 are sampled from everyone else ("orbit").
- Proposers are still picked from the whole validator set. Entry stays at 32 ETH.
- MaxEB goes from 2,048 to 8,192 ETH to push consolidation.
- Cost: lower economic security until stake consolidates. Ethlabs expects 60–80% of today's.
- Small stakers attest rarely, with rewards and penalties scaled up. More variance.
- It is a stepping stone. Full participation comes back with leanVM.

The EF plan page still lists decoupled consensus as the I\* headliner. A related idea, "FastPath" (ship the first PQ fork without leanVM aggregation), was heard at PQ-CL #8 on Dec 8. Which fork a no-aggregation consensus switch lands in is undecided.

## I\* — full PQAI

Target H1 2027. All of it depends on leanVM.

- **leanXMSS attestations.** Validators sign with hash-based signatures, aggregated by leanVM proofs. Replaces BLS. Validators without a registered PQ key are exited at the fork (PQ-CL #2, Nov 18).
- **leanDA sampling.** Hash-based commitments replace KZG for blobs (EIP-8479).
- **leanSPHINCS aggregation.** Many transaction signatures proven in one leanVM proof (EIP-8288). This is what makes PQ transactions cheap and gets capacity back.
- **Decoupled consensus.** The redesigned consensus the above runs on.
- Possibly FOCIL comes back here.

This is Ethlabs' "pqai-scaled".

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
| Jan 2027 | Timeline review | EF |
