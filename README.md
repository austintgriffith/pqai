# pqai

Notes on Ethereum's **PQAI** transition: what it is, what Ethereum is shipping, and what it means for everyone who touches the chain.

**Status as of 2026-12-10.** This moves weekly. Check the dates.

## The short version

- **PQAI = post-quantum + post-AI.** Ethereum's signatures (ECDSA for accounts, BLS for validators, KZG for blobs) all rest on elliptic curves. A quantum computer breaks them. As of this month, AI-found math may also weaken them, with no quantum computer needed. PQAI means moving everything to hash-based cryptography and hardening client code against AI bug-hunting.
- **The deadline moved up more than two years in three months.** Dec 2029 (EF, Sept) → Dec 2028 (Justin Drake, Devcon, Nov) → 2027 (Ethlabs "pqai27", Nov 11) → **H1 2027** (EF plan site), with the EF "in favor of targeting" Hegotá on mainnet in Q1 2027 (Dec 8). The EF says it is in "war mode" until mainnet is post-quantum.
- **Why the rush:** in early December, Anthropic and OpenAI said their models found weaknesses in widely used cryptography. Details are not public. Reporting says elliptic curves. US agencies told everyone to speed up their post-quantum moves. Nobody has shown a working attack.
- **Three forks, roughly:**
  - **Glamsterdam** (Jan 26, 2027, confirmed again Dec 10) — scaling. No PQ content.
  - **Hegotá** (no date; views run from end of Q1 2027 to June) — Frame transactions (EIP-8141) plus a hash-based signature (leanSPHINCS) so accounts can go post-quantum. Validators pre-register post-quantum keys. FOCIL is out. The rest of the scope is decided Dec 17 ([Hegotá scope](docs/hegota-scope.md)).
  - **I\***, consensus half now named **Izar** (H1 2027 target) — validators switch from BLS to hash-based signatures (leanXMSS), post-quantum blobs, signature aggregation.
  - **J\*** (no date) — ECDSA retired. Fully hash-based L1.
- **Most people do nothing today.** Justin Drake: under ~$10M, no action. The EF: "For most individual holders, there is nothing you need to do today." Your wallet will ship the upgrade. Anyone asking you to "migrate" or "register" keys right now is a scammer.
- **Big custodians act now.** Drake's advice: get funds off addresses with exposed public keys within 8–12 weeks.
- **Tornado Cash users: withdraw.** The EF says to treat the BN254 curve as insecure (Dec 6). No break has been made public. See [apps on BN254](docs/bn254.md). Ethereum L1 is not affected by that.

## Docs

| Doc | What's in it |
|---|---|
| [What is PQAI](docs/what-is-pqai.md) | The term, the two goals, the milestones |
| [The threat](docs/threat.md) | Quantum, AI math, AI bug-finding, and the December 2026 scare |
| [The forks](docs/forks.md) | Glamsterdam, Hegotá, I\*, J\* and what is in each |
| [Frames, explained simply](docs/frames.md) | What a frame transaction is, step by step, in plain English |
| [leanSPHINCS, explained simply](docs/leansphincs.md) | How the account signature works, step by step, in plain English |
| [Hegotá scope](docs/hegota-scope.md) | Every EIP on the table and what the Dec 17 call decides |
| [The tech](docs/tech.md) | Frames, leanSPHINCS, leanXMSS, leanVM, the EIP list, glossary |
| [Facts](FACTS.md) | The key numbers and dates in one place |
| [docs/bn254.md](docs/bn254.md) | Apps on the BN254 curve: who is exposed and what replaces it |
| [docs/custody.md](docs/custody.md) | Exchanges, custodians and stablecoin issuers |
| [docs/wallets.md](docs/wallets.md) | Wallet standards and which wallets are ready |
| [docs/l2s-bridges.md](docs/l2s-bridges.md) | L2s, bridges, light clients, blobs |
| [docs/other-chains.md](docs/other-chains.md) | How Bitcoin, Solana and others compare |
| [docs/implementations.md](docs/implementations.md) | Code you can read today: leanSPHINCS and the Bunker Mode Account |
| [Who has to do what](docs/who-does-what.md) | Users, whales, wallets, exchanges, validators, app devs, L2s, core devs |
| [The core dev calls](docs/calls.md) | What the last month of calls decided, and what's still open |
| [Research posts](docs/research.md) | What researchers posted on ethresear.ch in the last month |
| [Timeline](docs/timeline.md) | What happened when |
| [Open questions](docs/open-questions.md) | What is undecided, and what I have not verified |
| [Resources](RESOURCES.md) | The running list of good sources |

## How this repo works

- `docs/` is the public understanding. Every claim should have a source and a date.
- `RESOURCES.md` is the running list of good sources.
- `sources/` holds saved public material (tweets, posts).
- `private/` is gitignored. Private chats and files stay there.
