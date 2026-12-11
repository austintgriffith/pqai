# Ethlabs (@ethlabs_org), 2026-12-10

https://x.com/ethlabs_org/status/2131100134620434789

Saved 2026-12-10. 10K views, 50 reposts, 164 likes at that time.

---

It's time to go pqai.

Ten slides, a plain-language explainer of pq-orbit. The text of each slide, typed out from the images:

**01 —** Ethereum can go pqai in Q1 2027. pq-orbit is the fastest path to Ethereum consensus becoming pqai.

**02 — The catch: quantum-safe votes are big.** Hundreds of thousands of validators vote every ~6 minutes. Today their signatures squash into one. Quantum-safe ones are ~23x bigger and can't be squashed on their own.

**03 — One missing piece: leanVM.** leanVM is a piece of cryptographic magic that squashes thousands of quantum-safe signatures into one small proof. It's coming, but not ready just yet. (Diagram: quantum-safe votes, ~2.2 KB each → leanVM → one small proof.)

**04 —** But what if we can go pqai without waiting for leanVM? This is pq-orbit.

**05 — The fix: take turns voting.** Until leanVM, each round only fits ~8,000–16,000 votes. So the biggest validators vote every round, and everyone else takes turns.

**06 — What stays the same.** Only how often smaller validators vote changes. Everything else works like it does today.
- Everyone still proposes blocks. One proposer per slot, drawn from all validators. Censorship-resistance stays as high as today.
- Every validator still votes. Smaller validators just vote less often.
- Anyone can still join. Same 32 ETH minimum deposit.
- Same rewards on average. Big and small validators expect to earn what they earn today. Proposer rewards and MEV remain unchanged.
- Same consensus protocol. Gasper, as today, now with quantum-safe signatures.

**07 — When leanVM ships, everyone always votes.** Taking turns is a temporary bridge. leanVM squashes the votes, so everyone fits again, just like today.

**08 —** comparison table:

| | pq-orbit (Ethlabs supports) | pq-gasper (alternative) | pq-dc (later step) |
|---|---|---|---|
| Idea | Gasper with pq signatures, validators take turns voting | Gasper with pq signatures + leanVM for votes | Jump to final-form decoupled consensus |
| Waits on | Nothing | leanVM + network upgrades | leanVM + dc protocol |
| Finality | 12.8 min | 12.8 min | 16–64 sec |
| Security | 60–90% of today, rising with consolidations | Same as today | Same as today |
| Status | Specs and implementations in progress | Timeline very uncertain: recent crypto, needs formal verification + audit | Later upgrade, not as first step to pqai |
| Timeline | Q1 2027. Devnet in 1 week | H1 2027. leanVM dependency: ready Mar–Jul 2027, then audits + testnets | H2 2027. After leanVM + dc protocol readiness |

**09 — Why it's worth it.** The destination doesn't change, pq-orbit just gets Ethereum there sooner.
1. Safe sooner. Quantum-safe consensus a quarter or more earlier (~Q1 2027).
2. Less risk. A small change to today's proven protocol.
3. No waiting. Doesn't depend on things that are still in development, uses what we have today.

**10 —** Every major system that holds value will need to upgrade its cryptography. Ethereum can go pqai in Q1 2027.
