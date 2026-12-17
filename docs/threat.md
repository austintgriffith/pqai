# The threat

*As of 2026-12-10. One addition from Dec 17, below.*

**Dec 17:** at ACDE #251 Justin Drake said seven cryptanalysts are working on the curves, that some results "beat the public state of the art", and that Ethereum may have to fix the consensus layer first. In the call chat Vitalik gave the order of attackability as "bn128 > bls12_381 > secp256k1 > r1". No method was shown. See [calls](calls.md).

Three separate threats. You don't have to believe in any single one. The argument is that AI progress makes all of them hard to date.

## 1. Quantum computers

- Shor's algorithm turns a public key into a private key for ECDSA and BLS.
- A 2026 estimate: breaking 256-bit elliptic curves takes about 1,200–1,450 logical qubits, under 500,000 physical qubits. Far beyond today's machines. ([EF FAQ](https://pq.ethereum.org/faq/))
- Most roadmaps say early-to-mid 2030s. Dates keep moving earlier: per [Ethlabs](https://ethlabs.org/writings/pqai27.html), the US government moved its target from 2035 to 2030 and Google aims for 2029.
- It will likely show up gradually and hit the biggest keys first.

**What is exposed:** an address is a hash of the public key. The public key only becomes visible when the account sends its first transaction. So any account that has ever sent a transaction is exposed. Accounts that only received are not.

**What is not at risk:** past transactions and finalized history stay valid. "Harvest now, decrypt later" is about encrypted data, not about funds.

## 2. AI doing math

This is the new one, and it is why everything sped up.

What is known:

- **Nov 30** — Anthropic published lattice research: a quantum algorithm that is asymptotically faster against some problems behind ML-KEM and ML-DSA (the NIST lattice schemes). It only wins at key sizes far bigger than anything deployed. Anthropic says it lowers "long-term confidence in structured lattices"; three other papers the same day raise confidence in unstructured ones. Safe reads it as a push toward hash-based ([Safe's article](https://x.com/safe/status/2129947381273612686)). This is separate from the elliptic-curve finding.
- **Dec 2** — The Office of the National Cyber Director, NSA and CISA jointly told organizations to speed up post-quantum moves. They said the advances are not an "immediate and widespread threat."
- **Dec 3** — Cloudflare's CEO tweeted "this is no longer a drill." Bitcoin fell below $51,000 (The Block).
- **Dec 3** — Justin Drake posted that "frontier mathematical superintelligence has found an improved classical attack on elliptic curve discrete log. No quantum computer required." He said secp256k1 "can no longer be considered unconditionally safe" and that BLS12-381 and BN254 are "even more exposed" because of their pairing structure.
- **Dec 5** — Anthropic and OpenAI put out a joint statement: their researchers separately found weaknesses in widely used cryptography. No methods published. NIST's post-quantum standards are not affected.
- **Dec 7** — New York Times, unnamed sources: the finding involves elliptic curves. Anthropic found it in October, OpenAI's models got there in November. One source said only a weaker form of elliptic-curve cryptography appeared to be exposed. (NYT as reported by Unchained; I have not read the NYT piece.)
- **Dec 10** — Third-hand, from the NYT: Anthropic researchers put the attack cost at hundreds of millions to several billion dollars. Nation-state money, not hacker money.

What the Ethereum side says about how real it is:

- Josh Rudolf (Ethlabs), Dec 5: "Ethereum is safe today, and no evidence (from either public or private information) points to any immediate breaks."
- An EF security operator (@aerugoettinea), Dec 6: "Our work is not constrained by how these threats are publicly characterized. We are actively investigating and developing defenses against a range of threat models, including those not reflected in public disclosures. In accelerating this transition, we must not introduce new risks in response to poorly understood ones."
- soispoke (Thomas Thiery), Dec 8: "all the vague posting, rumors, leaks and whisper networks are terrible ways to disclose sensitive information."
- There is a "Cryptography Incident Review Group" of 21 cryptographers. 17 of them have contributed to Ethereum R&D, per a Cointelegraph tweet quoting the EF (Dec 2). I found no EF original.

What is **not** known:

- The attack itself. Nothing is published.
- Which curves. No lab has named secp256k1.
- How fast it is. Drake said outright that his numbers are "speculative best guesses." His guesses: a 2^(n/3) attack (would cut secp256k1 to about 85 bits of security), a weak subexponential attack, or something else. His read: "a significant hit, though not necessarily an existential one."

The practical takeaway Drake draws: assume cracking a key went from "physically impossible to merely extremely economically costly." The biggest targets are at risk first. And open-weight models trail frontier models by months, so the window is short.

Sources: [The Block, Dec 3](https://www.theblock.co/news/ecosystems/2026-12-03-solana-ethereum-major-blockchains-advance-post-quantum-roadmaps-fresh-cryptography-scares-449707), [Unchained on the NYT report](https://unchainedcrypto.com/anthropic-and-openais-encryption-finding-involves-elliptic-curves-new-york-times-reports/), [Digital Today, Dec 10](https://www.digitaltoday.co.kr/en/view/137690/anthropic-ai-may-break-ecc-without-quantum-computers-attack-cost-seen-at-billions-of-dollars).

## 3. AI finding bugs

- Ethlabs cites OpenAI finding and patching about 1,000 Linux vulnerabilities with an internal model.
- Every client, contract and wallet gets the same scrutiny.
- The answer is formal verification (EthLib in Lean 4, the EF's $20M three-year zkEVM verification project) and client diversity.
- This cuts against rushing: every new line of code shipped in a hurry is new attack surface.

## How much ETH is exposed

Three numbers, three definitions:

| Number | Who | What it counts |
|---|---|---|
| ~0.1% of supply | EF | Long-dormant, likely abandoned ETH with exposed keys. The coins nobody will ever migrate. |
| 41.98M ETH (54.4% of execution-layer ETH) | Castle Labs, Dec 8, via [pqtracker](https://pqtracker.xyz/chains/ethereum/) | ETH in accounts whose public key is exposed. Excludes staked ETH. |
| 88.2M ETH (72% of supply) | [Project Eleven](https://eth.risqlist.org) | Everything: signed EOAs, staked ETH, and contracts controlled by exposed keys (Lido's vault, WETH, bridges). |

The small number is "what can't be saved." The big ones are "what has to move."

## BN254 is the first real casualty

*Per-app detail: [apps on BN254](bn254.md).*

On Dec 6 Justin Drake posted a call to action, and the EF published a BN254 security warning the same day. BN254 is the curve behind most SNARK apps on Ethereum since the pairing precompile shipped in 2017. ([Drake's full post](../sources/tweets/2026-12-06-drakefjustin-dear-ethereum-communitythis-is.md))

- "The BN254 curve can no longer be trusted. It should be considered cryptographically insecure even against a classical (non-quantum) attacker."
- **Tornado Cash:** the curve is hardcoded and can't be upgraded. Drake: there is "a material chance" that draining it with one forged proof costs far less than the hundreds of millions it holds. Users should withdraw over the coming weeks, spread across fresh addresses.
- **RAILGUN:** also at risk. Smaller (~$100M per Drake on Dec 6; $82.2M on Dec 10, see [bn254](bn254.md)) and it has a 7-day governance path to upgrade.
- **Rollups:** many use BN254 proofs, but Drake found none that rely on the curve alone. They have permissioned proving, settlement delays, security councils, TEE multi-proving.
- **Ethereum L1 is not at risk** from this.
- Drake expects open-weight models to rediscover the attack "within months" and says to plan for leaks "within weeks."
- The fix for privacy apps is hash-based SNARKs. **leanPCS** is the planned upgrade for that.
- pqtracker lists Privacy Pools v1 with no upgrade path, and RAILGUN and Privacy Pools v2 as assessing.

## Why this matters more for Ethereum than a normal chain

ETH is pitched as a store of value. That needs the strictest security posture, and it needs it before the attack, not after.

Dormant funds: the EF estimates about 0.1% of ETH supply is long-dormant with exposed keys. Bitcoin's figure is about 5%, including Satoshi's ~1M BTC. That makes "do nothing about dormant coins" a much easier option for Ethereum.
