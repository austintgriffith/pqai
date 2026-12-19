# Zero-DKG Hash-Only Post-Quantum Threshold Quorums on Today's EVM (4.69M gas, t*=5 break-even)

https://ethresear.ch/t/26464 , fetched 2026-12-19, 1 posts

bernalli | 2026-12-17 19:34:05 UTC | #1

Can an Ethereum smart contract accept an action approved by a threshold of independent stateless hash-based signing keys in a single transaction, without distributed key generation (DKG), pairings, or an EVM hard fork?

I implemented and measured a transparent recursive STARK quorum verifier ([`glaux-eth/pq-stark-prover/quorum`](https://github.com/glaux-eth/pq-stark-prover/tree/main/quorum)) over Pure [FIPS 205 `SLH-DSA-SHA2-128s`](https://csrc.nist.gov/pubs/fips/205/final) signatures. Each signer generates and rotates its own independent key and signs the same domain-separated action digest asynchronously. A coordinator folds the approvals into one 4-layer STARK proof attesting to signature validity, roster membership, distinct signer identities, and count or weight threshold satisfaction. The on-chain 6-contract Solidity verifier checks that single proof on Prague and Osaka with zero storage and zero `CLZ`/`MODEXP` opcodes.

---

### Why direct post-quantum multisigs hit EVM limits

With Pure `SLH-DSA-SHA2-128s`, each signature is `7,856 B` and costs `~827k–857k` execution gas in pure Solidity ([`glaux-eth/slh-dsa-verifier`](https://github.com/glaux-eth/slh-dsa-verifier), [differential benchmark](https://ethresear.ch/t/slh-dsa-sha2-128s-on-evm-conformance-negative-vectors-and-a-reproducible-differential-benchmark-pure-solidity-circle-arc-and-draft-eip-8538/26423)). Direct `O(t)` verification breaks down quickly as thresholds grow:

* **17 raw signatures** exceed Geth's `128 KiB` (`131,072 B`) legacy txpool gossip limit (`133,552 B` before framing).
* **18 raw signatures** exceed [EIP-7825](https://eips.ethereum.org/EIPS/eip-7825)'s `16,777,216` per-transaction gas cap.
* Even draft `leanSPHINCS` 160-bit (`6,772 B`/sig) crosses `128 KiB` at 20 signatures (`135.4 KB`), and draft claim-only [EIP-8562](https://github.com/ethereum/EIPs/pull/12945) (`SLH-DSA-SHAKE-256s`, `29,792 B`/sig) crosses `128 KiB` at 5 signatures (`149.0 KB`) and cannot be invoked from contracts (`STATICCALL` halts).

---

### Authorization statement and 4-layer recursion

A domain-separated Keccak-256 `actionDigest` binds the chain ID, controller address, program ID, active `rosterRoot`, `policyWord`, sequential nonce, and action parameters (target, value, calldata hash, call gas limit, and validity interval for execution; distinct tags for cancellation).

The public statement prefix is 96 bytes (`rosterRoot || actionDigest || policyWord`), bound on-chain via `keccak256(PROGRAM_ID || prefix)`:

* **Roster (`128` leaves, `Poseidon2-W12` over Goldilocks):** Occupied leaves commit to `(keyId, weight)` sorted in strictly increasing unsigned `keyId` order before padding.
* **`L0` (`slh-air`):** Verifies a Pure `SLH-DSA-SHA2-128s` signature and authenticates its public key and digest.
* **`L1a` (`QuorumFoldAir`):** Verifies 4 child proofs per group, binds each active slot's digest to `actionDigest`, checks roster Merkle paths and weights, enforces strictly increasing `keyId` order within the group, and exposes authenticated group count, weight, and min/max ID endpoints.
* **`L1b` (`QuorumL1bAir<M>`, `M ∈ {4, 16, 32}` for capacity `16 / 64 / 128`):** Verifies the `L1a` group proofs against the same statement, enforces the active prefix across group boundaries (`maxId(g) < minId(g+1)`), prevents field wraparound via explicit range checks, and enforces the global count or weight threshold.
* **`L2` (`QuorumWrapAir`) & 6-contract Solidity verifier (`K384` outer transcript):** Wraps `L1b` into a single `100,177 B` wire proof verified by `QuorumRecursiveVerifier` and dispatched by `ZeroDkgQuorumController` (which pins the verifier codehash, rejects self-calls/reentrancy, enforces `EIP-150` gas forwarding, and rolls back the nonce on target revert).

---

### Measured EVM gas and break-even (Prague == Osaka)

All 24 Foundry E2E tests and all 6 verifier runtimes are **byte-identical on Prague and Osaka**, verified alongside always-on Rust parity against the committed `100,177 B` 4-layer proof (`quorum/vectors/quorum/controller-execute.bin`, capacity 16, 2 active approvals):

| Metric | Measured / Calculated Value | Basis |
|----|---:|----|
| `verifyQuorumProof` | `2,966,675` gas | Measured EVM execution (Prague == Osaka) |
| `ZeroDkgQuorumController.execute` | `3,095,101` gas | Measured EVM execution (verification + target call) |
| Calculated total transaction gas | `4,692,557` gas | Actual `100,580 B` calldata mix after refund |
| Worst-case transaction gas | `4,725,381` gas | All-nonzero calldata, no refund (`28.2%` of EIP-7825) |
| Wire proof / signed Type 2 RLP | `100,177 B` / `100,696 B` | Below `128 KiB` (`131,072 B`) txpool limit |
| Classical Johnson soundness bound | `101.82 / 101.64 / 101.42` bits | Proven classical union bound at `C = 16 / 64 / 128` |

Using the capacity-16 worst-case total (`4,725,381` gas) as a fixed reference against direct `SLH-DSA-SHA2-128s` (`856,821` gas/sig, all-nonzero calldata):

* **Total-gas break-even:** **`t* = 5` signers** (`4,725,381` vs `4,933,585` raw).
* **Calldata break-even:** **`t* = 13` signers**.
* **`9-of-12` (L2 Security Council scale):** `4.73M` gas vs `8.86M` raw (**`1.88x` cheaper**; larger payload `100.7 KB` vs `70.7 KB`).
* **`20-of-32`:** Raw `SLH-DSA` fails both `128 KiB` (`157.2 KB`) and `EIP-7825` (`19.67M` gas); quorum stays at `4.73M` gas and `100.7 KB`.
* **`100-of-100` (modeled at capacity 128):** `4.73M` gas vs `98.27M` raw (**`20.8x` cheaper**, only hash-based path staying inside both limits).

*(Only the capacity-16 fixture has been measured on EVM so far; larger capacities are modeled from that fixed proof envelope, and end-to-end off-chain proving wall-clock time and peak RAM across capacities remain to be benchmarked separately.)*

For context, the base batch verifier in [`pq-stark-prover v0.3.1`](https://github.com/glaux-eth/pq-stark-prover/releases/tag/v0.3.1) is already live on Ethereum Mainnet (block `26640928`, tx [`0x7cd00245…0690a32`](https://etherscan.io/tx/0x7cd002451fa8a1f11860d078981096d83e86a76acc7f07d5939ed9c300690a32)), verifying 128 `SLH-DSA-SHA2-128s` signatures in `4,899,342` gas (`38,277` gas/sig, `105,842 B` RLP).

---

### Related constructions

| Construction | Output / Trust Model | Trade-off for EVM Quorums |
|----|----|----|
| **FROST / CGGMP21** | Single Schnorr / ECDSA signature under shared key | Compact and interactive, requires DKG or trusted dealer, classical discrete-log assumptions. |
| **Direct Safe `SLH-DSA`** | Raw individual contract-owner signatures | Independent stateless keys and zero proving latency, but `O(t)` gas and calldata hit `128 KiB` / `EIP-7825` at `t = 17..18`. |
| **Semaphore** | Anonymous membership proof + scoped nullifier | Designed for anonymous signaling; here a single proof binds distinct roster members to one application action and threshold. |
| **`leanMultisig` / `leanVM`** | Recursive aggregation of stateful `leanXMSS` for consensus | Targets validator consensus aggregation; this design targets stateless FIPS 205 application quorums on today's EVM. |

---

### Honest limitations

1. **Unaudited research prototype.** Do not use to secure real funds.
2. **Transparent profile (no signer privacy yet).** Omitting signer identities from the public inputs does not hide participation from proof openings and transcripts. Zero-knowledge trace/Merkle blinding is a separate follow-up track; even with blinding, the coordinator collecting raw signatures always sees who signed, so the design provides neither coordinator privacy nor coercion resistance / receipt-freeness.
3. **Algebraic inner hash (`Poseidon2-W12`) & classical `Fp3` bound.** Signatures use SHA-256 and EVM statements use Keccak-256, while recursion and the roster rely on `Poseidon2-W12` over `Goldilocks Fp3` (`101.42–101.82` bits classical Johnson bound, excluding hash attacks and quantum reduction losses; targeting `>= 128` bits requires moving to quartic `Fp4 = Goldilocks^4` in a future profile — see [`docs/security-reduction.md`](https://github.com/glaux-eth/pq-stark-prover/blob/11c2f4029fb1ec7c79e9687ca2fd284d6099db59/docs/security-reduction.md)).
4. **Administrative rotation boundary.** In the current prototype controller, `ROSTER_ADMIN` can update the roster root and policy without a quorum proof (wire tag `ROTATE_TAG` is rejected), so custody of `ROSTER_ADMIN` bounds controller security until quorum-authenticated rotation is enabled.
5. **Liveness.** An unavailable prover/coordinator stalls execution; deployments need reproducible prover infrastructure and explicit cancellation/recovery drills.

---

### Reproducing locally

```sh
git clone https://github.com/glaux-eth/pq-stark-prover.git
cd pq-stark-prover

# 1. Verify Rust parity against the committed 100,177 B proof (0.02s)
cargo test --release --manifest-path quorum/Cargo.toml --test quorum_e2e verify_committed_controller_fixture

# 2. Verify all 24 Foundry E2E tests on Prague & Osaka + bytecode parity guard
cargo run --release --manifest-path quorum/Cargo.toml -p quorum-prover -- generate --check
FOUNDRY_CONFIG=quorum/foundry.toml forge test --offline -vv
FOUNDRY_CONFIG=quorum/foundry.toml FOUNDRY_PROFILE=osaka forge test --offline -vv
python3 quorum/scripts/check_runtime.py

# 3. Reproduce the break-even and council comparison table
python3 quorum/scripts/bench_quorum_comparison.py
```

Links: [Quorum README](https://github.com/glaux-eth/pq-stark-prover/blob/11c2f4029fb1ec7c79e9687ca2fd284d6099db59/quorum/README.md) · [Profile Specification](https://github.com/glaux-eth/pq-stark-prover/blob/11c2f4029fb1ec7c79e9687ca2fd284d6099db59/quorum/PROFILE.md) · [Security Reduction](https://github.com/glaux-eth/pq-stark-prover/blob/11c2f4029fb1ec7c79e9687ca2fd284d6099db59/docs/security-reduction.md)

Feedback welcome — especially from Safe/Zodiac and L2 Security Council maintainers on standardizing a minimal proof-system-agnostic `IQuorumVerifier` interface (`verifyQuorum(bytes32 rosterRoot, bytes32 actionDigest, uint256 policy, bytes calldata proof)`).

-------------------------

