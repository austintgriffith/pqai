# Open questions

*As of 2026-12-10.*

## Undecided in the protocol

1. **Is EIP-7851 ratified?** FOCIL formally left Hegotá at ACDC #193 (Dec 10). EIP-7851 did not come up there. Watch ACDE #251, Dec 17.
2. **Final Hegotá scope.** Due Dec 17 at ACDE #251.
3. **Which consensus path.** pq-orbit (no aggregation, Q1), pq-gasper (leanVM, H1), or decoupled consensus (H2). And which fork it rides in.
4. **Is pq-orbit's security cut acceptable?** 60–80% of today's economic security until stake consolidates. The post's own finality numbers don't agree with each other (8.8M ETH in the text, ~4M in the table).
5. **How old accounts lose their ECDSA key.** SETSELFDELEGATE is the candidate. EIP-8151 (ecRecover) is contested and may fall out.
6. **Parameters.** leanSPHINCS and leanXMSS freeze was promised "in the coming days" on Dec 8.
7. **leanVM.** One implementation. Everything in I\* depends on it.
8. **Lost PQ keys.** No recovery path yet.
9. **Dormant coins.** Freeze them or leave them? A governance question. ~0.1% of supply.
10. **Mempool exposure.** A key is visible between broadcast and inclusion.
11. **Is H1 2027 real?** The EF itself calls it a target, with a review in January. Three forks in six months would be far faster than Ethereum has ever shipped.

12. **What is the EF's actual target?** pq.ethereum.org says H1 2027. pqtracker reads it as: H1 2027 is Ethlabs' target, the EF's goal is end of 2027, and the January review is of the old Dec 2029 deadline. The fork path for PQ accounts (Q1, Q2 or Q3) is due around Dec 19.
13. **Bridges and light clients.** Sync-committee light clients stop working under EIP-8530. No plan yet.
14. **Apps on BN254.** Some have no upgrade path.
15. **Hardware wallets.** 14 seconds to sign on a Ledger Nano S+.

16. **What is the threat model for consensus?** Ben Edgington: nobody has weighed how bad a BLS break actually is. It may be much less urgent than accounts.
17. **Will big stakers consolidate?** The fast consensus path depends on it.
18. **Does EIP-8151 break old contracts?** Contracts that forward exactly 3,000 gas to `ecrecover` would fail. A gas fix (PR 12854) is undecided.
19. **Network cost.** 5.6 KB on every transaction until aggregation ships.

20. **0x02-only registration.** Push consolidation, or keep home stakers?
21. **How many attesters can the fast path really carry?** 16,000 (Francesco), 8,000 with slack (Ben), maybe 5,000 (Potuz).
22. **Glamsterdam date.** Jan 26 or Feb 2.

23. **No seed-phrase standard for PQ accounts.** Validators have ERC-8517. Wallets have nothing yet. See [tech](tech.md).

24. **leanVM's quantum security.** 62 bits claimed, no proof found, ~58 bits proven by an outside researcher. Draft, not yet reviewed.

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
- **EIP texts.** Still only from summaries. The key tweets (Drake, Vitalik, EF, Ethlabs) I have now read in full; they are in `sources/tweets/`. PQAI #2 I have as a close paraphrase.
- **The AI attack.** Nothing technical is public. Everything about its strength is someone's guess.
- **Glamsterdam's Jan 26 date.** Only pq.ethereum.org/plan says it. Other sources say no date.
- **Who Ethlabs is.** Described as a nonprofit R&D group. I don't know its people beyond the post authors (Caspar Schwarz-Schilling, Francesco, Barnabé, Mislav Javor) or how it relates to the EF.
- **Forkcast audience views.** I read the main page. I have not clicked through the five per-audience views.
- **leanSPHINCS signature limit.** The `ethereum/lean-sphincs` README says 340,000 / 32,610,000 (Dec 10). The EF site said 2^30. The repo is newer.
- **EIP statuses** change call to call. The Hegotá meta-EIP itself is out of date.

## Things I'd like from Austin

- What he hears about how real the H1 2027 date is.
- Anything on what the AI labs actually found.
