# ERC-8568: Swarm Entropy Framework

https://ethereum-magicians.org/t/30836 , fetched 2026-12-19, 5 posts

garyyang-finchip | 2026-12-19 17:59:07 UTC | #1

**Swarm Entropy Framework (SEF)** defines a registry and a measurement format for comparing how swarms allocate work, maintain diversity and propagate information. Each observation binds a versioned measurement rule to a specific scope, time window and evidence set. Comparisons identify which quantities can be compared directly, which require a declared adjustment and which lack sufficient evidence. Changes in entropy, related interventions and task outcomes are reported separately.

- Draft text and reference implementation: https://github.com/garyyang-finchip/swarm-entropy-framework
- ethereum/ERCs PR: https://github.com/ethereum/ERCs/pull/2399
- Requires: ERC-165, ERC-8447. ERC-8490 maintenance cycles and ERC-8489 information-flow records are reached through typed evidence references; they are not dependencies.

**Why a measurement layer.** The same organizational entropy reading can correspond to completely different divisions of labour and propagation outcomes. Eight items split four to one role and four to another have the same role entropy whether every item went to the right role or every item went to the wrong one; a swarm in which one agent does everything has zero allocation entropy; a group whose task mix shifted toward routine work shows a lower conditional entropy without having organized anything better. SEF lets two mutually distrusting implementations recover the observed objects and their joint distribution, decide item by item whether two observations support a stated conclusion, and recognize an apparent entropy decrease that is really a change of task composition.

**Four records, three attachments.**

| Record | Holds |
| --- | --- |
| Measure | an immutable, content-addressed measurement rule: metrics, algorithms, units on-chain; axes, classification, strata, exclusions, evidence requirements in a descriptor committed by hash |
| Series | one controller's plan over one subject (an ERC-8447 swarm, checked, or an external reference, unverified), one measure, one scope rule; child series record a restriction and its basis |
| Observation | one window: committed integer joint tables, evidence and results; per-metric values with validity; the issuer's standing toward the swarm at submission (`EXTERNAL`, `SWARM_ACCOUNT`, `REPRESENTATIVE`, `MEMBER`, read from the ERC-8447 ledger); declared flow coverage per direction |
| Comparison | two observations, a question, a policy, and per metric `DIRECT`, `ADJUSTED`, `INCOMPARABLE` or `INSUFFICIENT`, with a difference only under the first two |
| Recomputation / Association / Annotation | what a third party found when it recomputed; a typed reference to a seat change, a maintenance cycle, an information flow, a selection, a resource change; a note or objection — none of them changes any record |

**Rules the registry enforces.** Only the controller writes to its series. Every observation is bound to one measure, one scope rule, one window and three commitments. A difference is recorded only where the verdict admits one. A `DIRECT` verdict needs the same scope rule on both sides, so a restriction never answers "did the parent improve" directly; the permitted route is a replay of the same retained group. A `DIRECT` difference must also agree with the two stored readings — both `VALID`, within one unit for microbits and ppm, exact for counts — and every reason code must belong to its verdict's class (revision 1). A correction supersedes the reading it names, so each window's corrections form one chain, also after the series is sealed. A withdrawn or superseded observation makes every comparison over it `STALE` at read time. Identity is checked at submission and never remembered.

**Two sentences from the specification.** An implementation MUST NOT infer task improvement solely from a decrease in an entropy metric. An intervention reference alone MUST NOT be treated as evidence of the magnitude, direction or causal effect of a change.

**Mathematics.** Discrete Shannon entropy in base 2 over integer counts; normalization by the pre-declared category count; values quantized once to microbits / ppm with ties to even; differences formed before rounding. Two optional, exact decompositions: the Kitagawa symmetric decomposition of a stratified conditional entropy into within-stratum and composition change, and the paired-state decomposition `H(X1|C) − H(X0|C) = H(X1|X0,C) − H(X0|X1,C)`. Worked case: two swarms with the same measure and scope rule where the raw H(role | task) falls by 0.25 bit while the within-task term rises by 0.50 bit and task composition accounts for −0.75 bit — the standardized comparison is `ADJUSTED`, the raw difference is descriptive, and no efficiency claim follows.

**What is not claimed.** No closed-boundary law of monotone entropy, no universal diversity bound, no five-term entropy balance, no organicity or efficiency score. The design notes in the repository list the statements removed from the first draft and why.

**Reference package.** Two registries (Solidity 0.8.28); two independent recomputation clients (Python, decimal arithmetic; TypeScript, doubles) that agree on 90 arithmetic checks and on every byte of the encoding vectors; 32 tests that run cases A–F against the vendored ERC-8447 and ERC-8490 reference registries rather than mocks; JSON schemas for the descriptor, manifest and policy. Sepolia evidence (2026-12-19, revision 0 contracts): `SEFMeasureRegistry` `0x0a8453DE4807cD9Ca6e7D3bbc7f7ea8f00D01095` and `SwarmEntropyRegistry` `0xD8307D6e2473Ff12Fa6aDb67E0e06cd0f664922E`, over the vendored ERC-8447 and ERC-8490 reference registries; cases A–F run end to end in 56 transactions (blocks 12366158–12366197) and every expected result is met. Case E reads `ADJUSTED` `0x0301` with +500000 microbits against the other swarm and `INSUFFICIENT` `0x0202` against the swarm with a missing stratum; the cross-scope `DIRECT` probe reverts with `SEF_DirectNeedsSameScopeRule`; the Case F comparison reads `STALE` after the withdrawal. A block-exact local replay reproduces every log and read-back. Transactions and values: [docs/sepolia-evidence.md](https://github.com/garyyang-finchip/swarm-entropy-framework/blob/main/docs/sepolia-evidence.md).

**Review focus.** (1) Case E — does the protocol identify the direction reversal caused by task composition? (2) Case B — can a maintenance registration be mistaken for an improvement? (3) Case F — does a withdrawn reading leave any usable stale comparison? Comments on the per-metric verdict table, the reason codes and the evidence-reference kinds are welcome.

-------------------------

ted0x | 2026-12-19 05:46:09 UTC | #2

@garyyang-finchip I ran the two recomputation clients against each other on about 8,000 random and power-of-two tables, including 40 built to land exactly on a half-microbit tie. They agree on every quantity, so the "different arithmetic, same quantized values" claim holds.

One gap in `recordComparison`: the registry holds both readings and their validity but doesn't check a DIRECT entry against them. Three tests at 91d9269 (unchanged at 6a5faf8):

- On the case E readings (H(A|T) 1 500 000 → 1 250 000), a stranger records DIRECT with delta +5 000 000, and +7 on the COUNT metric where both sides are 15. The comparison reads CURRENT.
- DIRECT with a delta is accepted where the left side's U is UNDEFINED (§8.1 says INSUFFICIENT, 0x0207).
- Reason codes aren't checked against the verdict's class: DIRECT with 0x0101, ADJUSTED with 0 and INCOMPARABLE with 0x0301 all pass.

Each stored MICROBIT or PPM value is within 0.5 of the unrounded one, so a DIRECT delta has to satisfy |delta − (right − left)| ≤ 1, and be exact for COUNT, BYTES and SECONDS. Checking that, plus VALID on both sides, is a few lines in the loop. I tried it locally and cases A–F still pass; the test in 04 that records −5 between identical readings would need a different value. ADJUSTED deltas can't be checked this way, which is what `adjustmentHash` is for.

Tests: https://github.com/garyyang-finchip/swarm-entropy-framework/pull/1

-------------------------

Zealynx | 2026-12-19 09:33:38 UTC | #3

Looked through SwarmEntropyRegistry.sol.

In record(), the SeriesStatus.SEALED check only runs in the else branch when input.revises == bytes32(0), and prev.status is never changed from RECORDED.

That means a controller can keep appending multiple competing revisions to the same observation even after sealSeries(). Is post-seal errata/branching intentional in the spec, or should sealing freeze revisions too?

-------------------------

garyyang-finchip | 2026-12-19 17:58:16 UTC | #4

@ted0x — Confirmed, and fixed along the lines proposed. `recordComparison` now checks every `DIRECT` entry against the two readings the registry holds: both must be `VALID` (otherwise `SEF_DirectNeedsValidReadings`; the entry for an undefined side is `INSUFFICIENT` `0x0207`), the difference must be present, and |delta − (right − left)| ≤ 1 for `MICROBIT` and `PPM`, = 0 for `COUNT`, `BYTES` and `SECONDS` (`SEF_DirectDeltaMismatch(index, storedDifference, delta)`). Reason codes are checked against the verdict's class: zero only with `DIRECT`, `0x01xx` / `0x02xx` / `0x03xx` with `INCOMPARABLE` / `INSUFFICIENT` / `ADJUSTED`; codes at or above `0x1000` stay implementation-defined and are never valid with `DIRECT` (`SEF_ReasonClassMismatch`). The three tests are in [`test/05-direct-deltas-against-stored-values.spec.ts`](https://github.com/garyyang-finchip/swarm-entropy-framework/blob/main/test/05-direct-deltas-against-stored-values.spec.ts), now as refusals, together with the tolerance edges (−249 999 and −250 001 accepted, −250 002 refused); the −5 case in 04 now expects the refusal. `ADJUSTED` differences remain unchecked against the readings, as noted; `adjustmentHash` is what a recomputation uses. Sections 4.4, 8.1, 8.3, 14 and a new Security Considerations paragraph ("Comparisons by anyone") carry the rule. Function signatures, events and interface identifiers are unchanged. The cross-check of the two clients on 8,000 tables, ties included, is appreciated.

Sepolia evidence (2026-12-19, revision 1): `SwarmEntropyRegistry` `0x780dcB5BDb41E489A6552D0A41Bc58eDC40CD90d` (Sourcify exact match), over the same measure registry, swarms and ERC-8490 cycle. Cases A–F run again in 43 transactions (blocks 12370969–12370973) with every result as in revision 0, and every `DIRECT` entry computed by the reference client passes the new checks. On the Case E readings, the revision-1 registry refuses +5000000 on H(role | task) with `SEF_DirectDeltaMismatch(2, -250000, 5000000)`, +7 on the entry count with `SEF_DirectDeltaMismatch(13, 0, 7)`, a `DIRECT` entry over gamma's undefined U with `SEF_DirectNeedsValidReadings(5)` and reason code `0x0101` on a `DIRECT` entry with `SEF_ReasonClassMismatch(0, 257)`; the revision-0 registry `0xD8307D6e2473Ff12Fa6aDb67E0e06cd0f664922E` accepts all four on its own Case E readings. A block-exact local replay of both runs reproduces every log, read-back and probe. Transactions and values: [docs/sepolia-evidence.md](https://github.com/garyyang-finchip/swarm-entropy-framework/blob/main/docs/sepolia-evidence.md#revision-1).

-------------------------

garyyang-finchip | 2026-12-19 17:58:26 UTC | #5

@Zealynx — Post-seal corrections are intended, and they cannot branch. `record` does change the named observation: after storing the correction it sets the previous one to `SUPERSEDED`, records `supersededBy` and emits `ObservationSuperseded`. Since a correction may only name a `RECORDED` observation, a second correction of the same observation reverts with `SEF_BadRevision`; each window has one chain whose head is the current reading, and every comparison over a replaced reading turns `STALE`. Sealing closes a series to new windows (Section 10) but keeps correction and withdrawal open, so that a known error in a sealed series is fixed in the open rather than frozen. Section 4.3 now states this, and [`test/06-corrections-form-one-chain.spec.ts`](https://github.com/garyyang-finchip/swarm-entropy-framework/blob/main/test/06-corrections-form-one-chain.spec.ts) pins it on a sealed series: correction accepted, competing correction refused, chain continued from its head, withdrawal of the head ends it.

Sepolia evidence (2026-12-19, revision-1 registry `0x780dcB5BDb41E489A6552D0A41Bc58eDC40CD90d`): a series was sealed and its window then corrected twice. Read back: the series is `SEALED` with three observations; the first reading is `SUPERSEDED` by correction 1, correction 1 is `SUPERSEDED` by correction 2, and correction 2 is `RECORDED`. A second correction of the first reading reverts with `SEF_BadRevision`, and a new window on the sealed series with `SEF_SeriesSealed`. Details: [docs/sepolia-evidence.md](https://github.com/garyyang-finchip/swarm-entropy-framework/blob/main/docs/sepolia-evidence.md#revision-1).

-------------------------

