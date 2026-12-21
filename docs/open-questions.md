# Open questions

*As of 2026-12-10; marked answers and the Dec 19 additions are later.*

## Undecided in the protocol

1. **Is EIP-7851 ratified?** FOCIL formally left Hegotá at ACDC #193 (Dec 10). EIP-7851 did not come up there. **Answered Dec 17:** ACDE #251 scheduled it ([scope](hegota-scope.md)).
2. **Final Hegotá scope.** Mostly settled at ACDE #251 (Dec 17). Still open: a second signature scheme, a Keccak-f[1600] opcode, SELFDESTRUCT in frames, RLP or SSZ. I have only my own transcript; check Forkcast's record.
3. **Which consensus path.** pq-orbit (no aggregation, Q1), pq-gasper (leanVM, H1), or decoupled consensus (H2). And which fork it rides in.
4. **Is pq-orbit's security cut acceptable?** 60–80% of today's economic security until stake consolidates (60–90% in the post's own table). The post's own finality numbers don't agree with each other (8.8M ETH in the text, ~4M in the table).
5. **How old accounts lose their ECDSA key.** SETSELFDELEGATE is the candidate. EIP-8151 (ecRecover) is contested and may fall out. **Answered Dec 17:** both scheduled (ACDE #251).
6. **Parameters.** leanSPHINCS and leanXMSS freeze was promised "in the coming days" on Dec 8.
7. **leanVM.** One implementation. Everything in I\* depends on it.
8. **Lost PQ keys.** No recovery path yet.
9. **Dormant coins.** Freeze them or leave them? A governance question. ~0.1% of supply.
10. **Mempool exposure.** A key is visible between broadcast and inclusion.
11. **Is H1 2027 real?** The EF itself calls it a target. Its site dropped the "timeline review in January" line on Dec 11. Three forks in six months would be far faster than Ethereum has ever shipped.

12. **What is the EF's actual target?** pq.ethereum.org says H1 2027. pqtracker reads it as: H1 2027 is Ethlabs' target, the EF's goal is end of 2027, and the January review is of the old Dec 2029 deadline. The fork path for PQ accounts (Q1, Q2 or Q3) is due around Dec 19.
13. **Bridges and light clients.** Sync-committee light clients stop working under EIP-8530. No plan yet.
14. **Apps on BN254.** Some have no upgrade path.
15. **Hardware wallets.** 14 seconds to sign on a Ledger Nano S+.

16. **What is the threat model for consensus?** Ben Edgington: nobody has weighed how bad a BLS break actually is. It may be much less urgent than accounts.
17. **Will big stakers consolidate?** The fast consensus path depends on it.
18. **Does EIP-8151 break old contracts?** Contracts that forward exactly 3,000 gas to `ecrecover` would fail. A gas fix (PR 12854) is undecided. **Answered Dec 15:** merged; a warm signer costs 3,000 again.
19. **Network cost.** 5.6 KB on every transaction until aggregation ships.

20. ~~0x02-only registration.~~ The draft now lets `0x01` register (Dec 14, EIPs #12861).
21. **How many attesters can the fast path really carry?** 16,000 (Francesco), 8,000 with slack (Ben), maybe 5,000 (Potuz).
22. ~~Glamsterdam date.~~ Settled: Jan 26, 2027 (ACDC #193, Dec 10). Lido's Feb 2 request was declined.

23. **No seed-phrase standard for PQ accounts.** Validators have ERC-8517. Wallets have nothing yet. See [tech](tech.md).

24. **leanVM's quantum security.** 62 bits claimed, no proof found, ~58 bits proven by an outside researcher. Draft, not yet reviewed.

25. **EIP-7851 and EIP-8298 both claim opcode `0xA7`.** Only one can have it.
26. **EIP-8288 and EIP-8141 are not merged.** 8141 says its proof frames carry the same triple 8288 aggregates and that a later EIP will strip proofs. 8288 still defines its own frame mode 5 and never mentions proof frames. 8288 also leaves the STARK scheme disabled, so privacy apps get nothing from this draft yet.
27. **Which leanSPHINCS.** Open again Dec 14. The repo moved to 160-bit (6,772 bytes, 40-byte key, 130,687 signatures). EIP-8141 still has the Dec 11 set (5,646 bytes). No call has confirmed 160 over the 144 picked at ACDT #106.
28. **Old ECDSA claims after migration.** `HASCLAIM` ignores account code, so contracts testing a secp256k1 claim keep accepting a retired key.

29. **Will wallets adopt the leanSPHINCS seed-phrase recipe?** The lean-sphincs repo merged one on Dec 18 (SLIP-0010 path). ERC-8499 and SLIP-0027 still differ. No wallet has said it uses it.
30. **What replaces sync-committee light clients?** The proposed answer covers execution, not consensus.
31. **Will L2s use the same account scheme as L1?** Base and Polygon start with NIST schemes.
32. **How do MPC custodians sign hash-based signatures?** Interim answer: multisig contracts or HSMs.
33. **What happens to the BN254 precompiles?** No proposal.

Asked ahead of the Dec 15 community call ([pm #2343](https://github.com/ethereum/pm/issues/2343), read Dec 13). No answers yet:

- **Stealth addresses.** A user holds many one-time accounts, most never used. Must the wallet sweep each one before ECDSA is switched off, or will one frame transaction be able to migrate many accounts?
- **Permits signed before migrating.** A relayer submits an ERC-2612 or ERC-3009 signature after the signer has migrated. Under EIP-8151 it checks out off-chain and fails on-chain. Signing again with the old key does not help. Relayers should simulate the exact call first.

## The disagreement

"Everyone agrees on the goal. The debate is about order and risk."

- **Go fast** (Ethlabs, Drake, EF as of Dec 8): commit now, cut everything else.
- **Minimal fork** (Potuz): start from specs, real performance limits and operator prep, not a feature list.
- **Harden first** (Mike Neuder): post-quantum and post-AI can conflict. Rushed new code is what AI attacks. Don't lock in a scheme early.
- **Keep forks slim** (Toni Wahrstätter): every extra feature adds hardening work.
- **Don't drop everything** (Thomas Thiery, until Dec 3): bounded Frames and FOCIL can run in parallel. He then withdrew FOCIL himself, citing the reported elliptic-curve attack.

## What I have not verified

This first pass came from web search and page summaries on Dec 10, 2026. Weak spots:

- **Call summaries.** `docs/calls.md` is built from AI-written summaries. I spot-checked three claims against transcripts. Four more checked for ACDC #193.
- **EIP texts.** Read on Dec 10: 8141, 7851, 8151, 8298, 8483, 8530, 8288, 8365, 8433, 8015, 8310, 7819 and part of 8148 (copies in `sources/eips/`). Others still from summaries. The key tweets (Drake, Vitalik, EF, Ethlabs) I have now read in full; they are in `sources/tweets/`. PQAI #2 I have as a close paraphrase.
- **The AI attack.** Nothing technical is public. Everything about its strength is someone's guess.
- **Who Ethlabs is.** Described as a nonprofit R&D group. I don't know its people beyond the post authors (Caspar Schwarz-Schilling, Francesco, Barnabé, Mislav Javor) or how it relates to the EF.
- **leanSPHINCS signature limit.** The `ethereum/lean-sphincs` README says 130,687 / 33,981,680 (Dec 14). EIP-8141 says 340,000 / 32,610,000. The EF site says 2^30.
- **EIP statuses** change call to call. The Hegotá meta-EIP itself is out of date.

## Things I'd like from Austin

- What he hears about how real the H1 2027 date is.
- Anything on what the AI labs actually found.

## Added Dec 19

- **Which hash is the transaction ID?** The interop log and the devnet-1 draft say the 32-byte signing hash. The EIP text still mixes in the signatures, and the pull request to change it ([EIPs #12974](https://github.com/ethereum/EIPs/pull/12974)) was closed unmerged.
- **SHAKE256 breaks tools.** Since Dec 17 the signing hash is SHAKE256, and its first 32 bytes are not the Keccak hash. Which wallets, signers and explorers rebuild it today?
- **Does slashing come back on time?** Attester slashings are off from Glamsterdam until Izar (PQ-CL #11). If Izar slips, they stay off. Nothing says what happens then.
- **Does the Izar deposit contract hold up Hegotá?** Feeding Hegotá's registered keys into it (EIP-8394) was opposed by Potuz on Dec 18. Lido says a partial registry is not safe for delegated stakers.
- **Two seed-phrase roads.** The lean-sphincs recipe (SLIP-0010) and the ERC-8499 rewrite (SLIP-0027/0028) are both live drafts. Which will wallets take?

## Added Dec 14

- **160 bits everywhere.** Vitalik's proposal ([post](https://ethereum-magicians.org/t/why-160-bits-should-be-ethereums-long-term-security-level/30775)). Who decides, and when? What does leanXMSS grow to at 160? What happens to 32-byte hashes in the state tree?
- **Address collision resistance.** 160-bit security with 20-byte addresses gives it up. Which apps break?
- **leanVM on a 192-bit field.** Does that move its Jan 31 spec-confidence date?

- **Who can migrate an account after ECDSA breaks?** (Dec 21) The migration is authorized by the old key. Once that key can be forged, an attacker can migrate any unmigrated account to their own PQ key. Raised by TMerlini under [Toni's post](https://ethresear.ch/t/26495); suggests a cutoff and ERC-8373 key bindings made in advance. No answer yet.
- **Keystore or account storage?** (Dec 21) The merged EIP-8141 text keeps the key at `KEY_SLOT` in the account. Toni's post puts it in the shared Keystore. The wallet group's keystore answer was due in 1–2 weeks from Dec 17.
- **Does the default account answer ERC-1271?** (Dec 21) Not in the merged text. Planned in Toni's post. Forshtat's two drafts take opposite sides.
