# What is PQAI

*As of 2026-12-10.*

**PQAI = post-quantum + post-AI.** It is the name for Ethereum's push to stop depending on cryptography and code that quantum computers or frontier AI could break.

The term comes from Ethlabs' "pqai27" post by Caspar Schwarz-Schilling (Nov 11, 2026). The EF picked it up: its announcement series is "PQAI #0, #1, #2" and its post-quantum team signs as "PQAI27". ([Ethlabs](https://ethlabs.org/writings/pqai27.html), [pq.ethereum.org](https://pq.ethereum.org/))

## The two halves

**Post-quantum (pq).** A big enough quantum computer runs Shor's algorithm and gets a private key from a public key. That breaks three things Ethereum uses:

| What | Used for | Layer |
|---|---|---|
| ECDSA (secp256k1) | Every account and transaction signature | Execution |
| BLS (BLS12-381) | Validator votes | Consensus |
| KZG commitments | Blob data for rollups | Data |

The fix is hash-based cryptography. Hashes are not broken by Shor.

**Post-AI (pai).** Two parts:

1. **Math.** AI is now solving open math problems. Cryptographic security is an open math problem. So use cryptography that needs as few assumptions as possible. Hash-based signatures only need the hash to be good. Ethlabs calls this "plausibly" post-AI, because nobody knows how good AI math gets.
2. **Code.** AI finds bugs faster than people fix them. So: formal verification, client diversity, and findings that are independently reproduced.

The EF FAQ is careful here: post-AI is a "resilience ambition", not a certificate, and "this site treats no AI cryptanalysis claim as an established break."

## The two milestones (Ethlabs)

- **pqai-ready.** Consensus is post-quantum and every user has a post-quantum route for their account. Ethereum still runs at Glamsterdam capacity. If old cryptography breaks early, Ethereum switches over and keeps running at reduced capacity.
- **pqai-scaled.** Full capacity with post-quantum transactions and blobs. This needs signature aggregation and post-quantum data availability.

## The EF's own framing

- Mission: "To carry Ethereum safely into the age of quantum computing and AI."
- "The Merge changed Ethereum's engine mid-flight. This time, we'll change the locks."
- Target: H1 2027, per the EF's plan site. No fork has a hard date. (The site listed a January 2027 timeline review until Dec 11, then removed it.)

## Not everyone agrees on the framing

Mike Neuder (Nov 15) argues post-quantum and post-AI are separate goals that can conflict. Rushing a rewrite adds new code, and new code is exactly what AI bug-hunters attack. Picking a signature scheme now also closes options. See [open questions](open-questions.md).
