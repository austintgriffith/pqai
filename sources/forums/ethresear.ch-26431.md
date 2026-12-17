# Batch-verifying 128 FIPS 205 SLH-DSA signatures in one STARK proof on Ethereum mainnet (38.3k gas/sig)

https://ethresear.ch/t/26431 , fetched 2026-12-17, 8 posts

bernalli | 2026-12-16 12:11:24 UTC | #1

Most discussions around post-quantum transaction aggregation on Ethereum assume either future protocol changes (EIP-8288 in-mempool STARK aggregation, EIP-8141 frame transactions, or consensus-level PQ verification) or SNARK wrappers over pairing-friendly curves (Groth16/KZG) that reintroduce a quantum-broken trust assumption on the outer proof.

I wanted to see how far a completely transparent, hash-based STARK prover and EVM verifier can go on today's EVM (Prague and Osaka) using only ERC-4337 `IAggregator` and ERC-7579 modules, with zero pairing assumptions and zero external dependencies in either Rust or Solidity.

The working code, deterministic proof vectors, and Foundry/Rust benchmarks are live in two MIT repositories:

* Prover, AIR, xtask codegen, and on-chain verifier: https://github.com/glaux-eth/pq-stark-prover (`0e2558a`)
* Smart account, `StarkBatchAggregator`, and `GlauxStarkDailyValidator`: https://github.com/glaux-eth/glaux (`7e2bf432`)

Everything below is unaudited experimental software. The point of publishing it now is to give real measured bytes, prove times, and EVM gas numbers instead of estimates.

### Why I did not prove SHA-256 SLH-DSA directly in v1

Glaux's cold reserve uses NIST FIPS 205 `SLH-DSA-SHA2-128s` verified natively in pure Solidity (`2,058 B` runtime, \~827k gas via `glaux-eth/slh-dsa-verifier`). Trying to prove raw SHA-256 SLH-DSA directly in a single flat STARK hits a wall quickly: worst-case verification is 3,999 SHA-256 compressions (\~256k rows x \~290 columns = \~76M cells per signature), which blows past laptop RAM around `N = 4` and costs more gas to verify on-chain than native SLH-DSA verification.

So for the daily/batched signer path (`scheme_id = 3`), I defined `P2SPX-C-GL8-128s`: stateless SPHINCS+C (WOTS+C with target sum 240, FORS+C with 13 active trees + 14th forced zero, `h = 63, d = 7, h' = 9`) instantiated over the Goldilocks Poseidon2 width-8 permutation (`Plonky3@4faefa94` constants, digest `034e21c8...`). Every valid signature executes an exact fixed shape of `2,042` Poseidon2 permutations (`7,368 B` signature, `33 B` tagged public key `0xA2 || seed || root`).

That fits in a **62-column AIR** with `65,536` rows per signature slot (`4.06M` cells/signature, \~18x fewer cells than SHA-256 SLH-DSA), max constraint degree 7 (`7` quotient chunks), and zero runtime branching.

### Binding to `StarkBatchAggregator` without in-circuit Keccak

In ERC-4337, `StarkBatchAggregator` computes `publicInputsHash = keccak256(abi.encode(PROGRAM_ID, keccak256(abi.encode(header))))` and checks per-op Merkle openings against `header.merkleBatchRoot`.

Proving Keccak inside the STARK adds thousands of columns and pushes proof size past the 128 KiB txpool limit. Instead, `P2SpxBatchVerifier.sol` runs an on-chain Keccak statement bridge over a compact prefix (`header[352] || packed_records`):

1. Verifies `publicInputsHash` matches the header and `PROGRAM_ID`.
2. Recomputes each `keyId = keccak256(pk)`, `keySetHash`, `opDigest`, `opLeaf` (with `LEAF_SCHEME_ID = 3`), and the zero-padded `merkleBatchRoot`.
3. Feeds the resulting `(pk_seed, pk_root, op_digest)` slots into the AIR via barycentric evaluation over the order-`N` subgroup and absorbs `statementHash = keccak256(bridge_bytes)` into the Fiat-Shamir transcript before any prover commitment.

### Making the 38 fixed program columns O(1) on-chain

The microprogram schedule has 38 fixed columns of period `65,536`. Evaluating 38 degree-65535 polynomials on-chain is impossible in EVM gas.

Instead, the 38 fixed columns are committed off-chain into a deterministic preprocessed Keccak Merkle tree (layer `255`, `SLOT * B = 1,048,576` leaves, coset shift `7^N` for `N in {1, 2, 4}`). The verifier pins the 3 resulting `PREPROCESSED_ROOT_V1_N{1,2,4}` hashes directly in its constructor, checks `fixed(z^N)` in O(1) at the OOD point, and batches all 38 preprocessed polynomials into DEEP-ALI (`rho^(131..168)`). This also cut native Rust verification from \~8.2 ms down to \~0.7 ms.

To stay well below EIP-170 (`24,576 B`), the AIR constraint evaluator is split into a stateless helper contract (`P2SpxAirEval.sol`, `9,482 B`) whose bytecode is generated directly by tracing `air::evaluate` in `xtask` (`242` constraints emitted in protocol order) and pinned via `extcodehash` in `P2SpxBatchVerifier.sol` (`14,264 B`). Base-field inversion uses a Yul Fermat addition chain (no `MODEXP`, no `CLZ`), so deployed runtimes and gas costs are byte-for-byte identical on Prague and Osaka.

### Measured results (`V1`: `B = 16, q = 19, g = 24`, FRI-16)

All numbers below are reproducible offline (`cargo test --workspace --release --offline`, `forge test --offline` on Prague and Osaka, 70/70 tests passing on both). Native timings are from arm64 macOS, 8 cores, Rust `1.100.1`. Direct tx gas includes EIP-7623 floor calculations (`21,000 + max(10T, 4T + exec)`).

| Batch | Ops | Signers | Proof bytes | Prove (s) | Native verify (us) | `verifyProof` gas | Direct tx gas | ERC-4337 E2E (`submitBatch` + `handleAggregatedOps`) |
|----|---:|---:|---:|---:|---:|---:|---:|---:|
| `n1_single_op` | 1 | 1 | 76,026 | 4.11 | 675.7 | 6,220,586 | 7,441,518 | 6,369,343 (`6,301,970` + `67,373`) |
| `n2_two_signer_op` | 1 | 2 | 81,279 | 4.02 | 747.5 | 6,618,247 | 7,923,903 | 6,770,056 (`6,702,222` + `67,834`) |
| `n3_non_pow2` | 3 | 3 | 82,538 | 9.33 | 749.6 | 6,814,177 | 8,148,305 | 7,097,775 (`6,898,800` + `198,975`) |
| `n4_four_ops` | 4 | 4 | 85,088 | 8.79 | 731.2 | 6,904,322 | 8,278,742 | 7,254,432 (`6,990,243` + `264,189`) |

Two things stand out in the data:

* On-chain `handleAggregatedOps` execution per UserOp is only \~66k gas (`264,189` for 4 ops), and verifier cost barely grows from `N = 1` (`6.22M`) to `N = 4` (`6.90M`, \~1.73M gas/signer already).
* Unlike the early analytical model, actual Solidity execution gas (`6.2M-6.9M`) dominates the EIP-7623 calldata floor (`3.0M-3.4M`) by about 2x. Even so, every case fits comfortably under half of Osaka's `16.77M` per-transaction gas cap and well below the `128 KiB` txpool limit.

### Security parameters and honest limitations

I want to be explicit about what `V1` does and does not give today:

* **FRI query soundness:** `B = 16, q = 19, g = 24` gives roughly **100 bits conjectured** (`19 * 4 + 24`, up-to-capacity heuristic) and roughly **62 bits in the proven Johnson bound** (`19 * 2 + 24`), omitting finite-field losses. `P2SpxBatchVerifier` takes `queries >= 19` and `grindingBits >= 24` in its constructor so stricter query profiles require no verifier rewrite, though raising `q` to 38 at `B = 16` pushes `N = 4` proofs past 128 KiB without recursion or `B = 32`.
* **Quantum collision resistance:** 256-bit Keccak commitments give \~85-bit generic quantum collision resistance, and `F_{p^2}` limits DEEP soundness to \~100 bits. Reaching full 128-bit PQ soundness requires moving to `F_{p^3}` with wider digests.
* **No ZK:** Signature verification only operates on public inputs (public key, message digest, signature); proofs are intentionally unmasked.
* **Scaling past `N = 16-64`:** Flat proving at `N = 256` exceeds laptop RAM and the 128 KiB txpool limit. The next milestone (Milestone 2) is Poseidon2-committed inner segment proofs folded into a fixed-size outer proof so `N = 100..500` signatures verify on-chain in a single \~6-7M gas call (driving per-signature cost down into the \~15-60k gas range).
* **Cryptanalysis:** `P2SPX-C-GL8-128s` uses a truncated Poseidon2-8 tweakable hash; its formal reduction and alignment with `leanSPHINCS` once those parameters freeze remain open work.

Feedback on the AIR layout, Solidity verifier gas bottlenecks (especially around FRI-16 folding and multiproof decoding), or alignment with `leanSPHINCS` / `EIP-8288` is very welcome.

-------------------------

bernalli | 2026-12-15 17:18:08 UTC | #2

Quick update: I tagged v0.2.1 of glaux-eth/pq-stark-prover (https://github.com/glaux-eth/pq-stark-prover/releases/tag/v0.2.1) and marked v0.2.0 as superseded.

During a fresh red-team pass on the recursive verifier, I caught a real Fiat-Shamir binding bug in v0.2.0: the 352-byte batch header was checked in the header parser but not absorbed into the L2 K384 transcript, meaning a valid proof could be relabeled across header fields. v0.2.1 fixes this in both the Rust prover and the Solidity verifier by absorbing publicInputsHash = keccak256(header\[0..352\]) into the L2 transcript, backed by 7 header-mutation negative tests on both verifyProof and submitBatch.

Updated measured numbers on Prague and Osaka (identical bytecode, zero CLZ, zero MODEXP):

• verifyProof: 3,070,482 gas
• submitBatch (128 signatures): 4,904,109 gas (38,314 gas/sig)
• Full RLP tx size: 107,800 bytes (under the 128 KiB EIP-7934 cap)
• Verifier runtime size: 24,203 bytes (under EIP-170)
• Proven soundness (BCIKS20 Johnson bound): 101.03 bits

I also merged docs/security-reduction.md on main writing out the EUF-CMA reduction, exact BCIKS20 breakdown, and the QROM / Poseidon2-W12 caveats plainly. Next up (v0.3.0, already underway) is swapping the inner P2-SPX-128s leaf (SCHEME_ID = 3) for a 4-layer SHA-256 AIR proving real NIST FIPS 205 SLH-DSA-SHA2-128s signatures (SCHEME_ID = 1) at the same on-chain cost.

-------------------------

bernalli | 2026-12-16 12:10:54 UTC | #3

**Update: v0.3.0 and a mainnet batch of 128 SLH-DSA-SHA2-128s signatures**

I deployed the recursive SLH-DSA-SHA2-128s verifier on Ethereum mainnet (block 26640928) and submitted one batch of 128 signatures.

* Tx: https://etherscan.io/tx/0x7cd002451fa8a1f11860d078981096d83e86a76acc7f07d5939ed9c300690a32
* Verifier (`SlhRecursiveBatchVerifier`): `0xF54f7a39d4851849eb87039f0E59B0539dC6C7b9` (Etherscan verified, Sourcify partial match because the build sets `bytecode_hash = "none"` and `cbor_metadata = false`)
* Demo aggregator (`StarkBatchAggregatorSlh`): `0xDecCafba613998cD227E9B9b01bad181ad19a7D5` (Etherscan verified, Sourcify partial match)
* Release: https://github.com/glaux-eth/pq-stark-prover/releases/tag/v0.3.0

**Statement.** Scheme 1, FIPS 205 Pure mode, 32-byte message, empty context. 128 single-key operations, one proof. The 352-byte ABI header binds chainId, EntryPoint, aggregator, batchSeq, prevHeaderHash, opCount, merkleBatchRoot, validUntil, programId and daCommitment. The outer K384 transcript absorbs `keccak256(header)` before the L1b state. In this demo, `daCommitment` is the 30-byte ASCII string `The owl flies at dusk of ECDSA`, right-padded with two zero bytes.

**Mainnet numbers**

|  |  |
|----|---:|
| `submitBatch` gas (tx total) | 4,899,342 |
| `verifyProof` gas (`staticcall`) | 3,097,972 |
| Gas per signature (total / 128, rounded up) | 38,277 |
| Signed tx, RLP | 105,842 B |
| Verifier runtime | 24,153 B |
| Compiler | solc 0.8.28, optimizer 10,000 runs, `via_ir = false` |

**Proof geometry** (also answering @nonossystemsnonossystems' question about FRI parameters)

| Layer | AIR | Rows | Blowup | Queries | Grinding |
|----|----|---:|---:|---:|---:|
| L0 | SlhAir | 262,144 | 16 | 48 | 24 |
| L1a | RecSlhAir | 65,536 | 64 | 30@nonossystems | 24 |
| L1b | RecSlhAggAir (M = 32) | 8,192 x 32 | 64 | 28 | 24 |
| L2 | WrapSlhAir | 32,768 | 512 | 17 | 29 |

At 128-signature capacity, the classical Johnson-regime estimate from `slh_union_bits` is 101.4247 bits, including cleared denominators and lookup poles. It excludes hash attacks and quantum reductions. QROM caveats are in `docs/security-reduction.md`.

**Reproduce**

Fast verification against the pinned fixtures and both EVM forks (Prague and Osaka):

```sh
git clone https://github.com/glaux-eth/pq-stark-prover && cd pq-stark-prover
git checkout v0.3.0
cargo test --workspace --release --offline -- --include-ignored
cargo run --release --offline -p xtask -- slh-recursion-keys --check
cargo run --release --offline -p xtask -- slh-recursive-vectors --check
(cd contracts && forge test --offline -vv && python3 check_recursive_gas.py)
```

Regenerating a fresh distinct 128-signature proof from scratch (`cargo run --release --offline -p xtask -- slh-recursive-vectors --cache-dir target/slh-recursive --max-batch 128`) takes several hours on a laptop CPU and resumes from cached L0/L1a/L1b proofs.

Check the mainnet tx directly:

```sh
TX=0x7cd002451fa8a1f11860d078981096d83e86a76acc7f07d5939ed9c300690a32
cast receipt "$TX" gasUsed --rpc-url "$ETH_RPC_URL"
cast tx "$TX" --raw --rpc-url "$ETH_RPC_URL" | awk '{print (length($0)-2)/2}'
cast codesize 0xF54f7a39d4851849eb87039f0E59B0539dC6C7b9 --rpc-url "$ETH_RPC_URL"
cast tx "$TX" input --rpc-url "$ETH_RPC_URL" | cut -c651-710 | xargs cast to-ascii
cast run "$TX" --rpc-url "$ETH_RPC_URL"
```

**Caveats.** Unaudited, no custody, verification-only demo. The fixed-schedule in-circuit verifiers have no machine-checked equivalence proof yet. That's the open item I care most about.

Thanks to @SiriusTheMaster for the 30 bit-flip negatives just merged in fips205-evm-bench (#9). Corrections and attacks on the parameters are very welcome. I'm not aware of an earlier mainnet tx verifying FIPS 205 signatures at this scale, but I'm happy to be corrected.

-------------------------

siriusthemaster | 2026-12-16 17:23:10 UTC | #4

thanks bernalli, glad the 30 bit flip negatives landed. they flip one bit in the last byte of R, of the secret leaf and last auth node of FORS trees 0 and 13, and of the first WOTS chain, checksum chain and last auth node in each of the 7 hypertree layers, plus the first and last byte of PK.seed and PK.root. all 30 reject in the python oracle, openssl and both foundry profiles. if negatives aimed at the 352 byte batch header would help the review of the recursive verifier, i can draft them in the same corpus format.

-------------------------

bernalli | 2026-12-16 18:38:34 UTC | #5

@siriusthemaster Yes, external negative vectors targeting the 352-byte batch header would be genuinely useful. Right now `contracts/test/SlhRecursiveVerifierNegative.t.sol` in `glaux-eth/pq-stark-prover` covers my own header-mutation cases against the pinned proof fixtures in `vectors/slh/` (`n5.bin`, `n16.bin`, `n64.bin`, `n128.bin`), where the outer K384 transcript absorbs `publicInputsHash = keccak256(abi.encode(programId, keccak256(abi.encode(header))))`.

Having an independent corpus of mutated 352-byte headers (flipping each of the 11 ABI words: `version`, `chainId`, `entryPoint`, `aggregator`, `batchSeq`, `prevHeaderHash`, `opCount`, `merkleBatchRoot`, `validUntil`, `programId`, `daCommitment`, plus dirty high bits on `uint32`/`uint48`/`uint64`/`address` slots) tested against both `SlhRecursiveBatchVerifier.verifyProof` and `StarkBatchAggregatorSlh.submitBatch` would be a great addition. Happy to review and merge a PR on `glaux-eth/pq-stark-prover` whenever you want to open it.

-------------------------

siriusthemaster | 2026-12-16 21:05:18 UTC | #6

great, i will build it in the same corpus format: one case per abi word of the 352 byte header (all 11 words), plus dirty high bits on each uint32, uint48, uint64 and address slot, each run against both SlhRecursiveBatchVerifier.verifyProof and StarkBatchAggregatorSlh.submitBatch on the pinned n5, n16, n64 and n128 fixtures. every case will record the expected revert so it can be checked independently. i will open it as a PR against glaux-eth/pq-stark-prover and link it here.

-------------------------

siriusthemaster | 2026-12-17 10:33:51 UTC | #7

the header corpus is up as a pr on glaux-eth/pq-stark-prover: https://github.com/glaux-eth/pq-stark-prover/pull/13

104 cases, 26 on each of n5, n16, n64 and n128: all 11 abi words flipped, plus the bit just above the type width and bit 255 on every uint32, uint48, uint64 and address slot, each run against verifyProof and, as raw calldata, against submitBatch. every case records the exact revert data. the generator is pure python with no randomness, and ci regenerates the file byte for byte and checks every hash on two paths (a python keccak and cast keccak).

one thing i followed the code on rather than post 5: in v0.3.0 publicInputsHash is keccak256(abi.encode(header)), with programId already bound as word 9, not keccak256(abi.encode(programId, keccak256(abi.encode(header)))). verifyProof returns false on every mutation instead of reverting, and dirty bits stop in the abi decoder with empty revert data. if post 5 is the intended design, happy to adjust the corpus.

it is split into three commits (generator and vectors, foundry test, readme), so each can be reviewed separately.

-------------------------

bernalli | 2026-12-17 11:06:53 UTC | #8

@siriusthemaster Thanks a lot for putting this together.

I went through the diff and ran everything locally (generator check, `cross_check.py`, `check_runtime.py`, `check_recursive_gas.py`, and both Prague and Osaka suites — all 388 tests pass). Really like the clean three-commit split and testing dirty high bits directly through raw calldata.

Your three notes against post 5 are spot on — that matches what v0.3.0 actually does (`publicInputsHash = keccak256(abi.encode(header))` with `programId` bound as word 9, `verifyProof` returning `false`, and the calldata ABI validator reverting with empty data on dirty words). I'll leave a quick note on the ethresear.ch thread too so nobody gets tripped up.

I approved the CI runs; once they finish green I'll merge this in.

-------------------------

