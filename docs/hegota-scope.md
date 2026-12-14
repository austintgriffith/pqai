# Hegotá final scope: what gets decided on Dec 17

*Written 2026-12-10. **ACDE #251 has not happened yet.** It is on Thursday Dec 17, 14:00 UTC ([agenda](https://github.com/ethereum/pm/issues/2336), [stream](https://youtube.com/watch?v=5zvvIdZe5fw)). This page is the state going in. I will rewrite it from the transcript after the call.*

*Sources: all 29 stored calls (`sources/calls/`, synced Dec 10, nothing newer exists), [Forkcast's EIP data](https://forkcast.org/api/eips.json), the [hegota-devnet-0 spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-0), and the EIPs repo.*

## Short version

- The consensus side is settled (ACDC #193, Dec 10). The execution side is not.
- ACDE #250 set the rule: on Dec 17 every EIP still "considered" is looked at one by one, and **the default is to drop it**.
- Going in: 4 EIPs scheduled, 19 considered, 3 proposed, 1 that must be un-declined (EIP-7851).
- The real fights are EIP-8151 (`ecRecover`) and timing.

## How a decision gets made

| Term on calls | Forkcast word | Meaning |
|---|---|---|
| PFI | Proposed | Someone asked |
| CFI | Considered | Clients will look at it |
| SFI | Scheduled | In the fork unless something breaks |
| DFI | Declined | Out of this fork |

- ACDC #193 agreed that ACDE and ACDC "may each take cross-layer decisions". So Dec 17 can settle both layers.
- Ben Edgington (ACDC #193): "I don't think we resurrect things from DFI." EIP-7851 needs exactly that.
- The official list, meta-EIP [8081](https://eips.ethereum.org/EIPS/eip-8081), is out of date. It still shows FOCIL scheduled. Use Forkcast.

## Settled: consensus side (ACDC #193)

| EIP | What | Status |
|---|---|---|
| 8483 | Register a PQ validator key | Scheduled, straight from proposed |
| 8365 | No new `0x00` validators; such deposits are burned | Scheduled |
| 8015 | Remove old deposit fields | Scheduled |
| 8148 | Custom sweep threshold | Parked as considered. Greg K: "99.9%" not in Hegotá. Waits on what happens to `0x01` validators. |
| 7805, 8334, 8383, 8411 | FOCIL and three others | Declined |
| 8433 | Exit remaining `0x00` validators | Not taken further at ACDC #193. Its text targets Izar. |

Still loose on this side: whether to block new `0x01` deposits, a credential-change contract, and the consolidation speed-up. All were sent to ACDC #193. None appears in that call's recorded decisions.

## To decide: execution side

**The core set.** This is what hegota-devnet-0 runs.

| EIP | What | Status going in | What has to happen |
|---|---|---|---|
| 8141 | Frame transactions, leanSPHINCS in PROOF frames | Scheduled, headliner | Stays. Sub-decisions below. |
| 7851 | SETSELFDELEGATE, retire the old key | **Declined** (ACDE #245, Sept 10) | Reverse the decline and schedule it. Picked at PQ-EL #1 with no veto. |
| 8151 | `ecRecover` stops working for migrated accounts | Considered | **Contested.** On the devnet "to be tried", which is not a decision for the fork. |
| 8298 | SETCODEFROM | Considered | Expected to be dropped. It lost to 7851 at PQ-EL #1. |

**Frame add-ons.** Not needed for PQ. Marc (ACDE #250 chat): they "shouldn't be prioritised over the others being DFI'd, since they are not needed for pq".

| EIP | What | Going in |
|---|---|---|
| 8250 | Keyed nonces | Out of the devnet. An empty `nonce_keys` field is kept in the transaction so it can be added later without a new format. |
| 8272 | Recent roots | Out of the devnet |
| 7906 | Transaction assertions | Out of the devnet |

Both 8250 and 8272 matter to privacy apps. Dropping them is a cost to that group ([forks](forks.md)).

**Everything else considered.** Default is drop.

| EIP | What | Note |
|---|---|---|
| 4758 | Deactivate SELFDESTRUCT | Was in earlier devnets, now removed |
| 8360 | TCREATE | Paired with 4758. Out of devnet-0; clients to look at it for devnet-1 (PQ-EL #1). |
| 8163 | Reserve EXTENSION opcode | Champion asked to be spared: it is a no-op for clients. Sent to ACDE. |
| 7709 | BLOCKHASH from storage | Withdrawal requested at ACDT #106 |
| 8253 | Bump nonce of zero-nonce storage accounts | |
| 7979 | Call and return opcodes | |
| 5920 | PAY opcode | |
| 3298 | Remove storage-clear refund | |
| 7668 | Remove bloom filters | |
| 8077 | Announce transactions with nonce | |
| 8116 | Replace cumulative receipt fields | |
| 8131 | Unified transaction content floor | |
| 8279 | Block access list byte floor | |

**Proposed at ACDE #250, from Glamsterdam feedback:** 1930 (strict-gas calls), 8455 (RESERVOIR), 8456 (CALLSTATUS). Also new on Dec 10: a pull request to propose a state-gas refill on SELFDESTRUCT ([EIPs #12894](https://github.com/ethereum/EIPs/pull/12894)), after a report of about 3,000 short-lived contracts a day self-destructing on mainnet.

**Open question nobody has answered:** do dropped EIPs start again from zero for the next fork, or carry over? Greg Colvin objected to starting over. Ansgar Dietrichs called auto-carry "a plausible proposal" and took no side (ACDE #250).

## Sub-decisions inside the core set

| Question | State on Dec 10 | Source |
|---|---|---|
| Which leanSPHINCS | Open again. EIP-8141 has the 5,646-byte set (Dec 11). The repo moved to 160-bit, 6,772 bytes on Dec 14. | EIPs #12912, lean-sphincs #90 |
| Transaction encoding | Switch frames to SSZ with tree hashes? Open. Besu skeptical; Nethermind and ethrex in favour. Was due as an async decision on Dec 9; not decided. | [EIPs #12845](https://github.com/ethereum/EIPs/pull/12845), PQ-EL #1 |
| `ecRecover` gas | Lower the new cost so contracts that hardcode gas keep working? Draft, undecided. | [EIPs #12854](https://github.com/ethereum/EIPs/pull/12854) |
| `ecRecover` vouching | A migrated account can approve one old-style signature per transaction. **Merged Dec 9.** | [EIPs #12862](https://github.com/ethereum/EIPs/pull/12862) |
| DELEGATECALL into SETSELFDELEGATE | A ban was proposed, declined for devnet-0, and the pull request is now closed. "Revisit for devnet-1." | EIPs #12858 |
| Migration in the default account | Add a set-delegate step to the code every plain account gets. Draft. | EIPs #12853 |
| Code check in `HASCLAIM` | Draft. | EIPs #12860 |
| Verify gas cap | Stays 100,000. Raising to 200–300K waits on worst-case mempool tests. | PQ-EL #1 |
| Opcode number | 7851 uses `0xA7` "provisional". 8298 claims the same one. | devnet spec |

## The EIP-8151 fight

*The numbers behind both sides: [what the `ecRecover` change breaks](ecrecover-impact.md).*

- **Against shipping it now:** it breaks contracts that can't be upgraded. Hardcoded gas on `ecrecover` calls fails. About 1,000 multisigs could lock funds if a signer migrates. Fault proofs can disagree between L1 and L2. "Too last-minute for March" (CPerezz and Maria, ACDE #250). Findings: [pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis).
- **For:** without it, a migrated account's old key still works everywhere a contract calls `ecrecover`: 359 of 406 permit tokens ([census](https://ethresear.ch/t/in-place-account-migration-leaves-ecdsa-authority-alive-in-tokens-seaport-and-safe-a-behavioral-census/26358)). Nico and Mislav pushed back on dropping it.
- **Middle paths on the table:** the vouching fix (merged), a lower gas cost (draft), an opt-in variant (raised at ACDE #250).
- The Dec 15 community call is where apps and wallets get to say what breaks ([agenda](https://github.com/ethereum/pm/issues/2343)). Its outcome feeds Dec 17.

## Timing

No agreement. Positions as stated on calls:

| Who | View | Call |
|---|---|---|
| ethrex; Nethermind if the fork is minimal | End of Q1 2027 | ACDE #250 |
| Potuz | Aim for March testnets so mainnet is April | ACDT #106 |
| Kev | April is reasonable | ACDT #106 |
| Ansgar Dietrichs | End of Q1 only with 2–3 tiny EIPs; otherwise May–June | ACDT #106 |
| lightclient, Erigon | May or June | ACDE #250 |
| Forkcast | June 16, 2027 (its own planning estimate, not a date anyone announced) | upgrades.json |

Scope and date are one decision. Every EIP kept beyond the core set moves the date right.

## What I expect (my guess, not a source)

- Scheduled: 8141, 7851 (after reversing the decline), 8483, 8365, 8015.
- Dropped: almost everything in the "everything else" table, plus 8298.
- Undecided on the day or shipped with changes: 8151.
- Possible survivors because they cost nothing: 8163.
- No mainnet date set. Maybe a target month.

## Between now and then

| Date | What | Why it matters for Dec 17 |
|---|---|---|
| Dec 11 | PQ-CL #9. hegota-devnet-0 launches. | First joint test of the core set |
| Dec 14 | ACDT #107 | Devnet results, client readiness |
| Dec 15 | Glamsterdam on Hoodi | A bad fork eats attention and time |
| Dec 15 | PQAI Community Call | App and wallet objections to 8151 and frames |
| Dec 17 | **ACDE #251** | Final scope |
| Dec 22 | ACDC #194 | Consensus follow-ups, cross-layer leftovers |

## After the call: what to check

1. Each row of the tables above: scheduled, dropped, or left open.
2. Was the 7851 decline reversed, and how did they handle the process?
3. What happened to 8151, and with which changes.
4. Any date or target month.
5. Do dropped EIPs carry to the next fork.
6. Whether keyed nonces and recent roots got a promise for later.
7. Forkcast's stage changes: `https://forkcast.org/api/eip-stage-changes.json`.
