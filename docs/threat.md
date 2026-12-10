# The threat

*As of 2026-12-10.*

Three separate threats. You don't have to believe in any single one. The argument is that AI progress makes all of them hard to date.

## 1. Quantum computers

- Shor's algorithm turns a public key into a private key for ECDSA and BLS.
- A 2026 estimate: breaking 256-bit elliptic curves takes about 1,200–1,450 logical qubits, under 500,000 physical qubits. Far beyond today's machines. ([EF FAQ](https://pq.ethereum.org/faq/))
- Most roadmaps say early-to-mid 2030s. Dates keep moving earlier: the US government moved its target from 2035 to 2030, Google aims for 2029.
- It will likely show up gradually and hit the biggest keys first.

**What is exposed:** an address is a hash of the public key. The public key only becomes visible when the account sends its first transaction. So any account that has ever sent a transaction is exposed. Accounts that only received are not.

**What is not at risk:** past transactions and finalized history stay valid. "Harvest now, decrypt later" is about encrypted data, not about funds.

## 2. AI doing math

This is the new one, and it is why everything sped up.

What is known:

- **Nov 30 / Dec 1** — Anthropic released lattice cryptography research. Reported as "no practical threat today." (One outlet says this was about a quantum attack on structured lattices, not elliptic curves.)
- **Dec 2** — The Office of the National Cyber Director, NSA and CISA jointly told organizations to speed up post-quantum moves. They said the advances are not an "immediate and widespread threat."
- **Dec 3** — Cloudflare's CEO tweeted "This is no longer a drill." Bitcoin fell below $51,000.
- **Dec 3** — Justin Drake posted that "frontier mathematical superintelligence has found an improved classical attack on elliptic curve discrete log. No quantum computer required." He said secp256k1 "can no longer be considered unconditionally safe" and that BLS12-381 and BN254 are "even more exposed" because of their pairing structure.
- **Dec 5** — Anthropic and OpenAI put out a joint statement: their researchers separately found weaknesses in widely used cryptography. No methods published. NIST's post-quantum standards are not affected.
- **Dec 7** — New York Times, unnamed sources: the finding involves elliptic curves. Anthropic found it in October, OpenAI's models got there in November.
- **Dec 10** — One report puts the attack cost at hundreds of millions to billions of dollars. Nation-state money, not hacker money.

What is **not** known:

- The attack itself. Nothing is published.
- Which curves. No lab has named secp256k1.
- How fast it is. Drake said outright that his numbers are "speculative best guesses." His guesses: a 2^(n/3) attack (would cut secp256k1 to about 85 bits of security), a weak subexponential attack, or something else. His read: "a significant hit, though not necessarily an existential one."

The practical takeaway Drake draws: assume cracking a key went from "physically impossible" to "extremely costly." The biggest targets are at risk first. And open-weight models trail frontier models by months, so the window is short.

Sources: [The Block, Dec 3](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707), [Unchained on the NYT report](https://unchainedcrypto.com/anthropic-and-openais-encryption-finding-involves-elliptic-curves-new-york-times-reports/), [Digital Today, Dec 10](https://www.digitaltoday.co.kr/en/view/137690/anthropic-ai-may-break-ecc-without-quantum-computers-attack-cost-seen-at-billions-of-dollars).

## 3. AI finding bugs

- Ethlabs cites OpenAI finding and patching about 1,000 Linux vulnerabilities with an internal model.
- Every client, contract and wallet gets the same scrutiny.
- The answer is formal verification (EthLib in Lean 4, the EF's $20M three-year zkEVM verification project) and client diversity.
- This cuts against rushing: every new line of code shipped in a hurry is new attack surface.

## Why this matters more for Ethereum than a normal chain

ETH is pitched as a store of value. That needs the strictest security posture, and it needs it before the attack, not after.

Dormant funds: the EF estimates about 0.1% of ETH supply is long-dormant with exposed keys. Bitcoin's figure is about 5%, including Satoshi's ~1M BTC. That makes "do nothing about dormant coins" a much easier option for Ethereum.
