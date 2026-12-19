# Pricing EIP-8563 (KECCAKF1600) for ZK-EVMs and Hegota SHAKE256-320: The 17W/4 Coupling Invariant

https://ethresear.ch/t/26474 , fetched 2026-12-19, 1 posts

CruzMolina | 2026-12-18 18:39:37 UTC | #1

### TL;DR

[`EIP-8563`](https://github.com/ethereum/EIPs/pull/12961) (`KECCAKF1600`, `0x21`, proposed by Vitalik Buterin and Kevaundray Wedderburn) is the lone cryptographic opcode remaining PFI for Hegota after native SLH-DSA and ML-DSA precompiles defaulted to DFI in ACDE #251. While native CPU benchmarks (`@andreolf`, `@AnkushinDaniil`) already confirm its provisional **`60` gas** covers execution clients (`20.6-44.0` implied gas/perm across 4 CPUs), the EIP Rationale explicitly leaves **ZK-EVM proving costs (`cf. EIP-7667`)** open.

Formalizing the bounds in Lean 4 and executing real `0x21` bytecode gives three results:

1. **Exact ZK-EVM coupling invariant (`4 * (g_kf + 2) >= 17 * W`):** Today (`KECCAK256` at `W = 6` gas/word -> `25.5` gas/perm asymptotic), provisional `60`-gas `KECCAKF1600` (`62.0` gas/perm unrolled) is **`2.43x` safer for ZK-EVMs than `KECCAK256`** (`2.90M` vs. `7.06M` perms per `180M` Glamsterdam block, or `4.14 s` vs. `10.08 s` on `leanVM`'s M4 Max CPU-only Keccak-GKR prover at `700.5k` perms/s). The danger only appears later: any ZK-EVM repricing with `W >= 15` causes `60`-gas `0x21` to undercut `0x20`, creating a **`4.11x` bypass under `EIP-7667` (`W = 60`)** unless coupled via `g_kf >= ceil(17 * W / 4) - 2` (`253` gas at `W = 60`).
2. **Hegota `SHAKE256-320` (`40 B`) Merkle proofs stay under the calldata floor even at `253` gas:** On real `0x21` bytecode (KAT-verified against Python `hashlib.shake_256`), a 32-level `SHAKE256-320` Merkle proof runs **`6,754` gas** (`0.06x` of Glamsterdam's `107.5k` tx floor) at `g_kf = 60` and **`12,930` gas** (`0.12x` floor) at `253`, while an `80 B` 1-block node (`318` gas at `253`) actually beats `EIP-7667`'s `480`-gas `KECCAK256` by `1.51x`. Even at `253` gas, a `SHAKE256` port of `leanSPHINCS-160` (`0.83x` floor) stays absorbed and `SLH-DSA-SHAKE-256s` sits at `1.08x` floor (`1.95x` on `128s`).
3. **Capacity-overwrite footgun passes up to `136 B` silently:** Every standard FIPS 202 rate `r in {72, 104, 136, 144, 168}` satisfies `r % 32 != 0`, so an unmasked 32-byte `MSTORE` at byte `128` overwrites `24` bytes (`192` bits) of `SHAKE256` capacity. Because `CALLDATALOAD(128)` zero-pads past `CALLDATASIZE`, a buggy unmasked sponge passes **every `len <= 136` test** (including the exact `136 B` boundary onto zero initial capacity) and only corrupts digests at `len >= 137`.

![EIP-8563 ZK-EVM Coupling & Hegota PQ Sensitivity](upload://2f7gEMUDkavWHvRv7MleoAZSuHo.png)

---

### 1. The Exact ZK-EVM Coupling Invariant (`Eip8563Bench/DoSBounds.lean`)

`KECCAK256` (`0x20`) charges `B + W * ceil(b / 32)` gas for `floor(b / 136) + 1` Keccak-f[1600] permutations. Under current Ethereum pricing (`B = 30, W = 6`), `KECCAK256` never exceeds `60` gas/perm for any byte length `b` (attaining `60` only at `b in [129, 135]`). On long inputs of length $b = 544 m - 1$ ($m \ge 1$, giving exactly $4m$ permutations over $17m$ 32-byte words since $4 \times 136 = 17 \times 32 = 544$), cost per permutation approaches:

$$\lim_{m \to \infty} \frac{B + 17 W m}{4 m} = \frac{17 W}{4}\text{ gas/perm}.$$

Meanwhile, an attacker running unrolled `PUSH0; KECCAKF1600` in pre-expanded memory pays $g_{\text{kf}} + 2$ gas per permutation (`62.0` gas/perm at provisional `g_kf = 60`, vs. `88.0` gas/perm in a counter loop; an EIP-170 24 KB contract fits `~12,278` unrolled pairs per loop, reaching `62.002` gas/perm on mainnet). That gives the exact **permutation-count parity floor** so `KECCAKF1600` never creates a cheaper Keccak-proving DoS vector than `KECCAK256`:

$$4(g_{\text{kf}} + 2) \ge 17 W \quad\Longleftrightarrow\quad g_{\text{kf}} \ge \left\lceil \frac{17 W}{4} \right\rceil - 2.$$

All inequalities above are kernel-proved in exact integer arithmetic in `Eip8563Bench/DoSBounds.lean` (zero floats, zero `sorry`, zero `native_decide`), and verified against 1,000-permutation bytecode executions in `rust/src/main.rs`:

| Gas Regime (`0x20` word `W`, `0x21` base `g_kf`) | `0x20` Long (gas/perm) | `0x21` Unrolled (gas/perm) | `60M` Block Perms (`0x21` / `0x20`) | `180M` Glam. Block Perms (`0x21` / `0x20`) | `leanVM` M4 Max Keccak-GKR (`700.5k`/s, `180M` block) |
|---|---:|---:|---:|---:|---:|
| Current (`W = 6`, `g_kf = 60`) | `25.54` (`25.5` lim.) | **`62.00`** (`2.43x` safer) | `967,741` / `2,352,941` | `2,903,225` / `7,058,823` | `4.14 s` / `10.08 s` |
| `3x` ZK-EVM (`W = 18`, `g_kf = 75`) | `76.50` lim. | `77.00` (coupled) | `779,220` / `784,313` | `2,337,662` / `2,352,941` | `3.34 s` / `3.36 s` |
| `5x` ZK-EVM (`W = 30`, `g_kf = 126`) | `127.66` (`127.5` lim.) | `128.00` (coupled) | `468,750` / `470,588` | `1,406,250` / `1,411,764` | `2.01 s` / `2.02 s` |
| `EIP-7667` (`W = 60`, `g_kf = 253`) | `255.31` (`255.0` lim.) | `255.00` (coupled) | `235,294` / `235,294` | `705,882` / `705,882` | `1.01 s` / `1.01 s` |
| **Uncoupled (`W = 60`, `g_kf = 60`)** | `255.31` | **`62.00` (`4.11x` bypass)** | **`967,741` vs. `235,294`** | **`2,903,225` vs. `705,882`** | **`4.14 s` vs. `1.01 s`** |

*Scope boundary:* `leanVM`'s `700,527` perms/s throughput is cited directly from `leanEthereum/leanVM`'s M4 Max CPU-only `keccak_gkr` benchmark (`1,048,576` perms in `1.497 s`) as a concrete proving-time anchor; proving only the Keccak GKR table excludes EVM interpreter/memory-bus constraints (`KECCAKF1600` moves `400 B` of memory I/O per call vs. `136 B` read + `32 B` push for `KECCAK256`, which makes `0x21` slightly more memory-bus heavy per perm while eliminating variable-length `pad10*1` padding).

---

### 2. Measured Hegota `SHAKE256-320` (`40 B`) EVM Sponges & Calldata-Floor Headroom

Because ACDE #251 locked **`40 B` `SHAKE256-320`** into Hegota DevNet 1 (and `leanPCS` adopted `40 B` `SHAKE256-320` roots in `leanVM#1179`), I assembled real Osaka EVM bytecode sponges over `0x21` (`rust/src/sponges.rs`) and cross-checked every output byte-for-byte against Python stdlib `hashlib.shake_256`:

| Measured `SHAKE256-320` EVM Bytecode Workload | Perms | `g_kf = 60` Gas (glue/perm) | `g_kf = 126` Gas | `g_kf = 253` Gas |
|---|---:|---:|---:|---:|
| Single-block 2-child Merkle node (`80 B -> 40 B`) | `1` | **`125`** (`65.0` glue) | `191` | `318` (`1.51x` below `EIP-7667` `0x20`) |
| 32-level Merkle proof (`1,352 B` calldata -> `40 B` root) | `32` | **`6,754`** (`151.1` glue) | `8,866` | `12,930` |
| Multi-block masked `SHAKE256-320` (`256 B`) | `2` | **`756`** (`318.0` glue) | `888` | `1,142` |
| Multi-block masked `SHAKE256-320` (`1,024 B`) | `8` | **`2,129`** (`206.1` glue) | `2,657` | `3,673` |
| Multi-block masked `SHAKE256-320` (`4,096 B`) | `31` | **`7,526`** (`182.8` glue) | `9,572` | `13,509` |

*(The multi-block sponge uses a single masked 32-byte word XOR for any trailing `1..31` bytes, preserving the `24` capacity bytes in `memory[136..160]` and amortizing setup down to `182.8` glue/perm at `4 KB`. Under `EIP-7667`'s `300 + 60/word`, an `80 B` `KECCAK256` costs `480` gas, so `KECCAKF1600` at `g_kf = 253` (`318` gas) becomes `1.51x` cheaper on short 1-block hashes.)*

Comparing execution gas against Glamsterdam's `64` gas/nonzero-byte calldata floor (`21,000 + 64 * bytes` for standalone txs; signature-only `12,000 + 64 * sigBytes` for EIP-8141 proof frames, where a standalone tx adds `+9,000` gas) shows how much repricing headroom `EIP-8563` actually has:

| PQ Workload | Perms | Calldata (`B`) | Glam. Floor (`gas`) | Exec @ `g_kf = 60` | Exec @ `g_kf = 126` | Exec @ `g_kf = 253` (`EIP-7667`) |
|---|---:|---:|---:|---:|---:|---:|
| **`SHAKE256-320` 32-lvl Merkle** (measured EVM, tx floor) | `32` | `1,352` | `107,528` | **`6,754` (`0.06x`)** | **`8,866` (`0.08x`)** | **`12,930` (`0.12x`)** |
| **`leanSPHINCS-160` (`SHAKE256` port)** (`150` glue/perm) | `920` | `6,772` | `445,408` | **`193,200` (`0.43x`)** | **`253,920` (`0.57x`)** | **`370,760` (`0.83x`)** |
| **`SLH-DSA-SHAKE-128s`** (`209` glue/perm, Yul) | `2,174` | `7,856` | `514,784` | `584,806` (`1.14x`) | `728,290` (`1.41x`) | `1,004,388` (`1.95x`) |
| **`SLH-DSA-SHAKE-192s`** (`209` glue/perm, Yul) | `3,123` | `16,224` | `1,050,336` | **`840,087` (`0.80x`)** | **`1,046,205` (`1.00x`)** | `1,442,826` (`1.37x`) |
| **`SLH-DSA-SHAKE-256s`** (`209` glue/perm, Yul) | `4,483` | `29,792` | `1,918,688` | **`1,205,927` (`0.63x`)** | **`1,501,805` (`0.78x`)** | `2,071,146` (`1.08x`) |

*Baseline note:* `SHAKE256-320` 32-level Merkle is directly measured from the assembled EVM contract (`151.1` glue/perm, standalone tx floor); `SLH-DSA-SHAKE-*` uses `@AnkushinDaniil`'s measured `209` gas/perm Yul glue (`1,205,411` gas / `4,483` perms on `256s`, signature-only EIP-8141 floor; standalone tx adds `+9,000` gas); current `ethereum/lean-sphincs` verifies on-chain with `KECCAK256` (`0x20`, `~90.2k` gas today; `~446k` = `1.00x` EIP-8141 floor under `EIP-7667`), so the `leanSPHINCS-160` row models a hypothetical `SHAKE256` / `0x21` port at `150` glue/perm.

---

### 3. The `<= 136 B` Capacity-Overwrite Footgun & Spec Verification

`EIP-8563`'s Security Considerations warn that none of the standard FIPS 202 rates (`72, 104, 136, 144, 168` bytes) is a multiple of 32 (`Eip8563Bench/SpongeAndCalldata.lean` proves every rate leaves `16` or `24` capacity bytes exposed inside the final 32-byte word; `24 B` = `192` bits for `SHAKE256`).

Testing a masked vs. unmasked multi-block `SHAKE256-320` contract in `rust/src/main.rs` turned up a sharp testing pitfall: because `CALLDATALOAD(128)` zero-pads bytes past `CALLDATASIZE`, an unmasked `MSTORE` at byte `128` **silently passes every single test vector with `len <= 136`** (even the exact `136 B` full-block boundary, since block 0 starts with zero capacity!) and only diverges starting at `len = 137` bytes. Any contract auditing `KECCAKF1600` sponges MUST include `>= 137 B` multi-block KATs.

Finally, all `EIP-8563` spec test cases (`Vector 1` `81` gas, `Vector 2` `66` gas, `KECCAK256` equivalence across `0..300 B`, and all 7 edge cases including `offset = 24 -> 81` vs. `25 -> 84`, quadratic `offset = 505 / len = 704 -> 64` gas, adjacent `0xFF` bytes untouched, `STATICCALL`, and all 5 overflow bounds `2^64 - 200` through `2^256 - 1`) pass in both Lean 4 and the Rust harness.

---

### Bottom Line for ACDE #252

Provisional **`60` gas** on `EIP-8563` (`KECCAKF1600`) should **not** block Hegota inclusion: it covers native CPUs with `2.2x-2.9x` best-library margin (`1.36x` worst-case) and is `2.43x` safer for ZK-EVMs than `KECCAK256` today. The spec should simply record the exact coupling rule **`g_kf >= ceil(17 * W / 4) - 2`** so any future `EIP-7667`-style ZK-EVM Keccak repricing (`W >= 15`) raises `0x21` in lockstep, knowing that Hegota's `SHAKE256-320` Merkle proofs (`0.12x` floor) and even a `SHAKE256` port of `leanSPHINCS-160` (`0.83x` floor) stay completely absorbed by Glamsterdam's calldata floor even at `253` gas.

- **Code (Lean 4, Rust, chart):** [CruzMolina/eip8563-keccakf-bench](https://github.com/CruzMolina/eip8563-keccakf-bench)

-------------------------

