# leanSPHINCS, explained simply

*As of 2026-12-16. Built from ETHBEAT's [seven-level guide](https://ethbeat.org/pqai/leansphincs) (Dec 16, read in full) and [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs). The numbers here are the set EIP-8141 uses today: 5,646 bytes. The repo moved to a larger set on Dec 14; see [the last section](#the-two-sets). Exact numbers: [tech](tech.md#leansphincs-as-of-dec-14) and [implementations](implementations.md).*

## One sentence

**You make a huge pile of secret numbers, publish one hash that covers all of them, and sign by showing the few secrets your message picks.**

Anyone can hash what you showed and check it leads to your public hash. Nobody can go backward from a hash to a secret.

## The tree picture

Austin's way to hold it (Dec 16):

- You have a seed. Plant it and a tree grows. The same seed grows the same tree every time.
- The trunk is your public key.
- To sign, you point at a leaf and show the path from that leaf down to the trunk.

Two places the picture bends:

- You don't choose the leaf. The message does, at random.
- A leaf is not used up. It can be picked a few times. The whole tree wears out slowly, after about 340,000 signatures.

## Why hashes

- Today's keys (ECDSA) rest on elliptic-curve math. A quantum computer, or a math breakthrough, can turn a public key into the private key.
- A hash has no such structure to attack. The best known quantum attack only halves its strength.
- So leanSPHINCS uses one tool: Keccak, the hash Ethereum already uses.
- The price is size. A signature is 5,646 bytes. ECDSA is 65.

## Step 1: sign one thing, once

Start with a chain.

- Pick a secret. Hash it 15 times in a row. Publish the last value.
- That chain can sign one number from 0 to 15. To sign 9, show the value after 9 hashes.
- The checker hashes it 6 more times and sees it reach the published end.

A one-time key is 36 of these chains. Together they sign one 18-byte value.

The catch: once you show step 9, anyone can hash forward to step 10. So the 36 numbers must add up to exactly 340. To raise one number a forger must lower another, and lowering means hashing backward. That can't be done.

The signer retries a small counter until the numbers add up to 340, about 1,700 tries. The checker does it once.

**This key can sign only one value.** Sign two and a forger can mix them.

## Step 2: many one-time keys under one hash

One signature per key is useless. So make many one-time keys and put them in a Merkle tree.

- Each leaf is one one-time key.
- Pairs hash together, level by level, down to one root.
- The root is your public key.
- To sign, use one leaf and show the hashes needed to climb from that leaf to the root.

leanSPHINCS has 2^28 leaves, about 268 million.

## Step 3: three small trees, not one giant one

Building 268 million keys just to make an account would take hours on a laptop and months on a hardware wallet.

So the tree is cut into three layers:

- The **top** tree's root is your public key. Each of its keys signs the root of one middle tree.
- Each **middle** key signs the root of one bottom tree.
- Each **bottom** key signs your message (through step 4).

Only the top tree is built at key creation. Signing builds the single middle tree and single bottom tree it needs, 32 leaves each.

Cost: two more one-time signatures in every signature, 1,304 bytes.

**Pruning.** A normal user builds only 1/256 of the top tree and fills the rest with stand-in hashes. Making a key drops to under a minute on a hardware wallet. The cost is fewer signatures per key. A server (a paymaster, say) builds the whole top tree and gets about 100 times more. The checker can't tell which kind it is.

## Step 4: the part that signs your message

The wallet does not remember which leaves it has used. It hashes the message with a random value and lets the hash pick the leaf. So two messages can land on the same leaf, and a one-time key can't survive that.

So each bottom leaf holds a **few-time** key, called FORS:

- 16 trees, 1,024 secrets each. 16,384 secrets in all.
- The message hash picks one secret from each tree. You show those 16.
- One signature leaks 16 of 16,384. Landing there a few more times still leaves almost everything hidden.

This is why leanSPHINCS is **stateless**. There is no counter to lose. You can restore a backup or sign from two devices with the same seed. leanXMSS, which validators will use, is smaller but breaks if a leaf is ever used twice.

## What is in a signature

| Part | Bytes | What it does |
|---|---|---|
| Random value | 18 | Mixed with the message to pick the leaf |
| FORS: 16 secrets and their tree paths | 3,168 | Signs the message |
| Bottom one-time signature and path | 742 | Signs the FORS key |
| Middle one-time signature and path | 742 | Signs the bottom tree's root |
| Top one-time signature and path | 976 | Signs the middle tree's root, and climbs to your public key |
| **Total** | **5,646** | |

To check: hash the message, rebuild the FORS key from the 16 secrets, then climb bottom, middle, top. If you land on the public key, it's valid. That is 829 Keccak rounds, the same for every signature. EIP-8141 charges 21,200 gas for it.

The check is cheap. The bytes are not: a plain PQ send is about 385K gas, almost all of it for carrying the signature.

## Keys

- Secret key: one 32-byte seed. Everything else is derived from it.
- Public key: 36 bytes. An 18-byte public seed plus the 18-byte top root.

## The signature limit

Each signature leaks a little of some FORS key. Leak enough and a forger can find a message that only needs secrets already shown.

- Normal key: 340,000 signatures. At 10 a day that is 93 years.
- Server key: 32.6 million. At one a second that is one year.
- Nothing on chain counts. The wallet has to.
- Going over does not break the key at once. Security wears down.
- Signing the same message again gives the same signature and uses nothing.

## What is proved, and what isn't

The spec is written in Lean 4, with machine-checked proofs.

**Proved:** an attacker gets at most a 1 in 2^143 chance per try, up to the signature limits. An honest signature always checks. The costs above are worst cases.

**Not proved:**

- Anything about quantum attackers. The proofs cover classical attackers only.
- That Keccak itself has no flaw. The proofs treat it as ideal.
- That the Solidity verifier, the Python signer and client code match the spec. They are tied to it by test vectors, not proofs.
- Side channels when signing, such as timing.

The repo is under audit and says not to use it in production yet.

## The two sets

| | In EIP-8141 (this page) | In the repo since Dec 14 |
|---|---|---|
| Security target | 144 bits | 160 bits |
| Signature | 5,646 bytes | 6,772 bytes |
| Public key | 36 bytes | 40 bytes |
| Chains per one-time key, target sum | 36, sum 340 | 40, sum 375 |
| Tree heights (top, middle, bottom) | 18, 5, 5 | 20, 5, 5 |
| FORS trees | 16 | 17 |
| Signatures per key, normal / server | 340,000 / 32.6M | 130,687 / about 34M |

The steps are the same in both. Only the sizes change. EIP-8141 had not followed the repo as of Dec 14.

## Where the name comes from

- **SPHINCS** is a 2015 scheme by Daniel Bernstein, Andreas Hülsing and seven others (EUROCRYPT 2015). The authors' own slides spell it out: "Stateless, practical, hash-based, incredibly nice cryptographic signatures" ([slides, April 2015](https://sphincs.cr.yp.to/slides-sphincs-20150421.pdf), page 14). It is a pun on "sphinx". Before it, hash-based signatures had to remember which keys were used. SPHINCS was the first practical one that didn't.
- **SPHINCS+** is the improved version. NIST made it a standard in 2024 as SLH-DSA (FIPS 205).
- **lean** is the prefix on Ethereum's trimmed-down post-quantum parts: leanSPHINCS, leanXMSS, leanVM.

## How it differs from the standard

leanSPHINCS is SPHINCS+ with every size chosen for Ethereum. Numbers from [Symbolic Software's write-up](https://symbolic.software/blog/2026-12-10-leansphincs/) (Dec 10, 2026), against the smallest standard set, SLH-DSA-128s:

| | SLH-DSA-128s | leanSPHINCS (EIP-8141 set) |
|---|---|---|
| Signature | 7,856 bytes | 5,646 bytes |
| Signatures per key | 2^64 | 340,000 or 32.6M |
| Tree layers | 7 | 3 |
| Hash | SHA-2 or SHAKE256 | Keccak-256, which the EVM already has |
| Work to check | varies | always 829 Keccak rounds |

The main trade: no account signs 2^64 times, so give that up and get a smaller signature. Two borrowed ideas do the rest: the "sum to 340" rule in place of checksum chains ([SPHINCS+C, 2022](https://eprint.iacr.org/2022/778)) and pruning ([Conduition](https://github.com/conduition/hypertree-pruning-paper)).

The repo `ethereum/lean-sphincs` was created Dec 7, 2026. Its README names no designer. Most commits are by Tom Wambsgans (GitHub contributor list, Dec 16).

## Go deeper

- [ETHBEAT's guide](https://ethbeat.org/pqai/leansphincs) — interactive diagrams, a live signer in the browser, a quiz per level. [Markdown version](https://ethbeat.org/pqai/leansphincs.md).
- [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs) — the spec, proofs and EVM verifier.
- [Conduition's hypertree pruning paper](https://github.com/conduition/hypertree-pruning-paper) — where pruning comes from.
