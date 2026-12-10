# The core dev calls

*As of 2026-12-10. Covers Nov 16 – Dec 10, 2026. Older calls are stale.*

Ethereum decides things on public calls. Every call gets an official transcript, chat log and AI-written summary within hours. This doc is the last month of those calls, boiled down to what matters for PQAI.

**Where this comes from:** the summaries (`tldr.json`, `key_decisions.json`) on [forkcast.org](https://forkcast.org/calls/). I spot-checked three claims against the transcripts and they held. I did not check every line. Anything you plan to repeat in public, check the transcript first.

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

**Decided:**

- Glamsterdam ships as-is. Hoodi testnet Dec 15, 19:12 UTC. Mainnet **Jan 26, 2027** (epoch 505600) if Hoodi is clean. (ACDC #192, ACDE #250)
- Frames (EIP-8141) is the vehicle for PQ accounts. A built-in PQ transaction type had zero support. (ACDE #249)
- The PQ signature rides in a **PROOF frame**. Picked over three other designs. (ACDT #105)
- No signature aggregation in the first PQ devnets. (PQTS #19)
- Validators register PQ keys using their **withdrawal credentials**, not their validator key. (PQ-CL #1)
- Validators that don't register are **exited at the PQ fork**, with a 16,384-epoch (~72 day) withdrawal delay. (PQ-CL #2)
- leanXMSS is a **single-layer** tree with a 2^32 lifetime. Two-layer dropped. (PQ-CL #7)
- Post-quantum proofs won't travel over gossipsub. New protocols on top of Waggle; the proof one is called WOOF. (P2P #12)

**Agreed in a breakout, not yet official:**

- **FOCIL out of Hegotá.** Its champions withdrew it and all six execution clients agreed (ACDE #250). Formal removal was for ACDC #193 today.
- **SETSELFDELEGATE (EIP-7851) instead of SETCODEFROM (EIP-8298)** for retiring an account's old key. No veto at PQ-EL #1. Needs its September decline reversed.
- **Hegotá is PQ-only.** Execution: 8141, 7851, 8151. Consensus: key pre-registration (8483), no new 0x00 credentials, eth1 data removal (8015). That is hegota-devnet-0. (ACDT #106)

**Open:**

- **Hegotá date.** March, April, or May–June. No agreement. (ACDT #106)
- **Final Hegotá scope.** ACDE #251, Dec 17.
- **Whether EIP-8151 ships.** It may lock funds in old contracts.
- **How validators go post-quantum:** PQ Gasper, decoupled consensus, or FastPath. Was due end of January. FastPath may force it sooner.
- **Who can register a PQ validator key.** Only 0x02 validators, or everyone.

## Today: ACDC #193 (Dec 10)

**No transcript or summary yet.** From the [agenda](https://github.com/ethereum/pm/issues/2322), it was set to cover:

- Formal FOCIL removal from Hegotá.
- EIP-7851 back from declined to considered.
- **pq-fast** as the way to get consensus post-quantum (Caspar).
- **Glamsterdam date:** Lido says Jan 26 is "very challenging" and asks for Feb 2.
- **0x02-only registration.** eth2353 is "strongly against": it would lose "a ton of Rocket Pool, Lido CSM home node operators."
- Retire 0x00 validators at the fork (EIP-8433).
- Cap attester slashings at 512 keys per block as a soft fork (Potuz). Disable slashing (Ansgar).
- Faster consolidation churn.
- "Urgent mode" for shipping faster (Barnabas).
- A name for the I\* consensus upgrade. Izar leads.
- A Teku dev asks: if pq-fast exists only because leanVM is late, why not finish a smaller leanVM?

## Call by call, newest first

### Dec 8 — PQ-CL #8: FastPath arrives

- pq-devnet-2 launched. 65,536 validators.
- **Francesco's FastPath:** drop leanVM aggregation. Only the top ~16,000 validators by stake attest. Everyone else still proposes and keeps most of their rewards until leanVM ships. Nobody is exited except validators that never registered.
- Why 16,000: at ~2 KB a signature, 16,000 attestations is already a 1 MB block.
- **Potuz** supports forking without leanVM but sees problems. Healing a fork needs 3–4 attestations per validator in a block, not one, so he doubts more than ~5,000 validators works without deep networking changes. His biggest worry is the staking landscape: small Lido CSM operators "would be gone."
- **Oisin:** the top 30 operators run 66% of validators and 73% of stake. 7,252 small operators hold 3.4%.
- **Lido:** registration was planned for 0x02 validators only, but CSM validators are 0x01.
- **Barnabé:** FastPath reaches mainnet at least a quarter sooner than waiting for leanVM.
- **Ben Edgington:** give the community a real choice with timelines attached. Don't gut the validator set so far that Ethereum isn't worth defending.
- **Danny Ryan:** assume the threats are real and compounding. Move extremely fast.
- No decision. PQ Gasper stays the default while FastPath gets its own spec branch. Next decision point: PQ-CL on Dec 15, or a special ACDC on Dec 22.

### Dec 8 — PQ-EL #1: how accounts retire their old key

- **SETSELFDELEGATE chosen over SETCODEFROM** because of SETCODEFROM's "unknown unknowns." No veto.
- leanSPHINCS parameters: final freeze Friday Dec 11. "Core devs can assume no further changes."
- **EIP-8151 is riskier than it looked.** About 1,000 multisigs could lock funds if a signer migrates and `ecRecover` stops working for them. Also hits Optimism fault proofs and contracts with hardcoded gas. Findings: [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis).
- Toni's fix (PR 12862): a migrated account can vouch for one signature. Accepted into hegota-devnet-0.
- bogota-devnet-3 skipped. Next is the cross-layer hegota-devnet-0.
- Verify-frame gas stays at 100k for now.

### Dec 7 — ACDT #106: PQ-only

- Broad support for stripping every non-PQ EIP from the next devnet.
- Signature specs soft-frozen: ~5.7 KB, 144-bit security. It was 8 KB at 128-bit before.
- A Solidity verifier costs ~400K gas if deployed before the fork.
- Ledger Nano S: key generation ~50 seconds, signing ~20 seconds.
- Timing: Kev says April is reasonable. Potuz wants to aim for March so mainnet lands in April. Ansgar says end of Q1 only works with 2–3 tiny EIPs, otherwise May–June.
- Proposals to speed consolidation and to disable slashing, both sent to ACDC.

### Dec 4 — PQ-CL #7

- Single-layer XMSS adopted.
- Potuz: the signature scheme must be final within about a week, because the deposit contract needs an audit before Hegotá. "The critical bottleneck."
- DVT operators can use any leaf counter. The protocol won't enforce slot order.

### Dec 3 — ACDE #250: the pivot

- FOCIL champions withdraw it, "citing concrete classical cryptography threats from frontier AI labs."
- Justin Drake on the call: a credible classical attack on elliptic curves. EF announcement within hours.
- All six execution clients: remove FOCIL.
- Glamsterdam mainnet penciled for Jan 26.
- EIP-8151 contentious: could lock funds, too last-minute for March.

### Dec 1 — PQ-CL #6

- pq-devnet-1 stable at 10,465 validators. Blobs still use KZG.
- pq-devnet-2 costs about $40K a month, so it runs for two days.
- Decision on PQ Gasper vs decoupled consensus targeted for end of January.
- Potuz and Mark want the full PQ consensus switch as a fast-follow fork, not on the normal schedule.

### Nov 30 — ACDT #105

- PROOF frame selected.
- Daisugi devnet to be shut down. It lacks the Glamsterdam changes.

### Nov 26 — ACDC #192

- Glamsterdam ships with EIP-8037 unchanged. Hoodi date locked.
- FOCIL: seven teams against keeping it, one for, no decision.
- Keccak-256 presented as the one hash.

### Nov 25 — PQTS #19

- Three stages: raw signatures first, then block-builder aggregation, then mempool aggregation.
- "Users must migrate only once." Shipping two SPHINCS variants would be a failure.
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

- EIP-8037 breaks contracts with hardcoded gas amounts. About 10–15K contracts out of 90M. Immutable broken ones hold roughly $300–500K.
- 200+ findings from ChainSecurity, Dedaub and the EF. 50+ teams contacted.
- Uniswap, Cowswap, Safe and Juicebox raised concerns.
- Decision: no spec change. Any change restarts months of audits.
- "Glamsterdam is a precondition for Hegota; removing it delays post-quantum accounts by ~4 months."

## What to watch next

| Date | Call | What |
|---|---|---|
| Dec 10 | ACDC #193 | Transcript due within hours |
| Dec 11 | PQ-CL #9 | FastPath. hegota-devnet-0 launches. leanSPHINCS freeze. |
| Dec 14 | ACDT #107 | Devnet status |
| Dec 15 | PQ-EL #2 | Glamsterdam on Hoodi the same day |
| Dec 15 | PQ-CL | Maybe the consensus-path choice |
| Dec 17 | ACDE #251 | **Final Hegotá scope** |
| Dec 22 | ACDC (special, maybe) | Consensus-path decision |

## How to refresh this

No login needed.

```sh
# every call
curl -s https://forkcast.org/api/calls.json
# one call's files: tldr.json, key_decisions.json, transcript_corrected.vtt, chat.txt
curl -s https://forkcast.org/artifacts/acde/2026-12-03_250/tldr.json
# upcoming agendas
gh issue list --repo ethereum/pm --state open
```

The page at forkcast.org is JavaScript, so fetch these files, not the page. Backup copies live in `ethereum/pm` under `.github/ACDbot/artifacts/`.
