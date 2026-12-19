# Reference benchmark and worst-case vectors for PQ signature precompiles (EIP-8051, EIP-8355, EIP-8538)

https://ethereum-magicians.org/t/30829 , fetched 2026-12-19, 6 posts

andreolf | 2026-12-17 18:06:43 UTC | #1

Three EIPs propose precompiles for NIST post-quantum signatures, and each sets its gas from a ratio to ECRECOVER. I have been posting measurements in each thread. This topic puts the method, the numbers and the test vectors in one place, so the EIP threads can stay about the EIPs.

Repo (MIT, everything reproducible): https://github.com/andreolf/mldsa-gas-bench

## Method

- Implied gas = 3000 × t(verify) / t(ECRECOVER), with both timed on the same machine. ECRECOVER is C libsecp256k1, the one geth and revm use.
- The timed job is the whole precompile call on raw bytes: decode key and signature, verify. Nothing is cached between calls.
- Every library must accept all valid vectors and reject tampered ones before anything is timed.
- Medians; a figure is reported only if a second run agrees within about 10%.
- Machines: Apple M5 Max; Intel Sapphire Rapids (SHA-NI); Intel Skylake (no SHA-NI); Google Axion arm64 (Go only). The three servers are 4-vCPU cloud VMs.

## ML-DSA (EIP-8051: 17,000 / 27,000; EIP-8355: 9,000 / 13,500)

Implied gas for ML-DSA-65 / ML-DSA-87:

| Library | M5 Max | Sapphire Rapids | Skylake | Axion |
|---|---|---|---|---|
| libcrux-ml-dsa (SIMD) | ~6,000 / ~9,700 | ~6,100 / ~10,000 | ~5,500 / ~8,900 | not run |
| RustCrypto ml-dsa | ~11,000 / ~17,400 | ~10,300 / ~16,300 | ~10,500 / ~16,300 | not run |
| fips204 | ~15,000 / ~24,000 | ~13,000 / ~21,400 | ~14,700 / ~24,200 | not run |
| circl v1.6.5 (Go) | ~15,300 / ~25,500 | ~7,700 / ~12,500 | ~5,100 / ~8,200 | ~9,300 / ~15,300 |
| Go `crypto/mldsa` (1.27.4) | ~15,500 / ~24,800 | ~14,300 / ~23,200 | ~14,200 / ~22,900 | ~12,000 / ~19,400 |

- 17,000 / 27,000 hold on all three servers for every library. On the M5 Max the Go libraries sit within 10% of the limit, and single rounds cross it.
- Against EIP-8355's 9,000 / 13,500, the SIMD and assembly builds are under and the Go standard library is at about 1.6 to 1.7 times.
- The spread comes from the anchor as much as from ML-DSA: ECRECOVER takes about 15 µs on the M5 Max, 38 µs on Sapphire Rapids, 40 µs on Axion and 54 µs on Skylake.
- Tampered signatures cost the same as valid ones within 1%, in either timing order.

## SLH-DSA (EIP-8538)

Implied gas with the fastest library (RustCrypto slh-dsa 0.2.0): median over valid signatures, then invalid signatures built to cost more.

| Set | M5 Max | Sapphire Rapids (SHA-NI) | Skylake (no SHA-NI) |
|---|---|---|---|
| SHA2-128s | ~10,800 → ~15,500 | ~14,900 → ~21,600 | ~52,200 → ~75,000 |
| SHA2-192s | ~20,200 → ~26,500 | ~27,800 → ~36,400 | ~75,600 → ~102,000 |
| SHA2-256s | ~28,600 → ~36,900 | ~40,000 → ~51,400 | ~112,000 → ~146,000 |
| SHAKE-128s | ~57,000 → ~76,300 | ~60,100 → ~86,700 | ~46,200 → ~65,900 |

- The price of the SHA2 sets depends on SHA-2 instructions in the CPU: a 5 times spread for 128s across three machines.
- Cost varies by signature. For SHA2-128s a verifier makes 2,130 hash calls at the median, about 3,090 on the built invalid signatures, and 3,825 at the structural ceiling (the ceiling is bernalli's bound from the ethresear.ch discussion; no signature I built reaches it).
- All twelve FIPS 205 sets, other libraries and hash counts are in the README.

## Vectors anyone can reuse

- `vectors/*_32.rsp`: valid vectors for ML-DSA-44/65/87 and the twelve SLH-DSA sets.
- `vectors/*_worst.rsp`: 60 invalid SLH-DSA signatures, five per set, built to maximise verifier work, each with its counted hash calls. Three verifiers reject all of them. The generator is deterministic.

## Questions I think are open

1. Which machine is the reference for the ratio? The same library is priced 2 to 5 times differently depending on the CPU, mostly through ECRECOVER and SHA-2 instructions.
2. Should a precompile's base gas cover the built worst case or the structural ceiling, and should the EIP say which?
3. Should each EIP's test corpus include built-to-cost invalid inputs with their work counts, so every client benchmarks the same worst case?

Not measured: in-client precompile calls (these are library timings), AMD, bare metal, more than one VM per type, Rust libraries on arm64 servers.

Earlier posts with detail: [EIP-8051 #20](https://ethereum-magicians.org/t/25857/20), [EIP-8355 #25](https://ethereum-magicians.org/t/29211/25), [EIP-8538 #15](https://ethereum-magicians.org/t/30620/15), and the SLH-DSA write-up at https://ethresear.ch/t/26443.

Disclosure: I work at MetaMask. This is my own measurement, not a company position.

-------------------------

Zealynx | 2026-12-18 11:57:29 UTC | #2

Useful numbers in the mldsa-gas-bench README, especially timing the full raw-byte decode and matrix A expansion.

Given the ~2x gap between libcrux-ml-dsa SIMD (5.5k to 6.1k gas) and portable (9.9k to 10.4k), should the gas schedule anchor to portable so non-AVX2 validators aren't DoS-exposed?

Also curious if variable-length messages shift the ratio once SHAKE256 hashing dominates.

-------------------------

andreolf | 2026-12-18 14:14:43 UTC | #3

Thanks. One answer is measured and one is an estimate.

On the anchor: I would not anchor to one library's portable path, because that is not the slowest thing a client can ship. For ML-DSA-65 the portable libcrux build is 8,100 to 10,400, but fips204 is 11,800 to 15,000, and Go without assembly is 15,500 to 16,600 on the M5 Max (circl, and Go's own `crypto/mldsa` at about 15,500). So the price that protects every validator is set by the slowest library on the slowest CPU a client supports. In my runs that is just under 17,000, which is what EIP-8051 proposes; the 9,000 in EIP-8355 covers only the vectorised builds. Whether x86 without AVX2 counts depends on what EIP-7870 ends up requiring (ethereum/EIPs pull request 12886 is adding instruction sets to it), but the arm64 and Go cases remain either way.

On message length: not measured. All my vectors are 32-byte messages, which is what the precompile and proof-frame designs pass. As an estimate: ML-DSA absorbs the message with SHAKE256, one Keccak permutation per 136 bytes, and I measured a permutation at about 20 to 35 implied gas on servers with the faster libraries. A 1 kB message adds about 8 permutations, a few hundred gas on top of roughly 10,000. Hashing would equal the verification itself only at around 50 kB.

Disclosure: I work at MetaMask (Consensys). This is my own measurement, not a company position.

-------------------------

pipavlo82 | 2026-12-19 00:25:24 UTC | #4

Thanks @andreolf for adding `paired-alt`!

I independently recomputed the counts from the eight `paired-alt` files at [e87d6fc1](https://github.com/andreolf/mldsa-gas-bench/tree/e87d6fc1d6be73bd41035428fe2d854bfa430c9d/results). Across the three M5 Max ML-DSA-87 configurations in [your EIP-8051 reply](https://ethereum-magicians.org/t/25857/27), I confirmed 62 rounds where only the second batch exceeded 27,000 implied gas, compared with 28 where only the first did.

What stood out to me is that the second batch was actually faster in 682 of the 1,200 rounds overall. That distinction between typical timing and threshold crossings is worth preserving.

Interesting to see the methodology extended across all three proposals. Thanks for keeping the data reproducible!

-------------------------

Zealynx | 2026-12-19 09:33:09 UTC | #5

That framing makes sense. Anchoring to the slowest client path (Go without assembly / `fips204` around 15.5k–16.6k) makes EIP-8051's 17k floor much easier to defend against DoS than EIP-8355's 9k, which assumes SIMD everywhere.

Good to know SHAKE256 only catches up around ~50 kB. For 32-byte precompile inputs that's basically noise.

If any later variant ends up accepting variable-length messages directly, splitting out a small per-word hashing cost like SHA-256 does would keep the base price clean.

-------------------------

siriusthemaster | 2026-12-19 11:11:28 UTC | #6

thanks for publishing the worst-case vectors


quick question on framing: for smart accounts verifying a pq signature inside a frame tx (eip-8141) alongside a one-time stealth spend, are you also measuring cold-storage touch + verify combined, or pure precompile isolation only? 

happy to run the harness against our erc-8441 test vectors if useful.

-------------------------

