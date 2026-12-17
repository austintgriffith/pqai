# Verifying leanVM's Rust Verifier in Verus (Z3/SMT)

https://ethresear.ch/t/26444 , fetched 2026-12-17, 1 posts

CruzMolina | 2026-12-15 19:54:41 UTC | #1

`leanEthereum/leanVM`'s `formal/LIMITATIONS.md` states its implementation gap plainly: *"The Rust verifier and prover are tested against the Lean, not proved equal to it."* That leaves the deployed Rust verifier unverified and puts the deterministic verification check solely on the Lean 4 kernel plus testing.

I rebuilt all 13 modules of `leanVM`'s Rust verifier (pinned to commit `c2212e53be`, 3,673 upstream LOC) as a `#![forbid(unsafe_code)]`, zero-dependency [Verus](https://github.com/verus-lang/verus) crate (`27,452` verified LOC). It passes Verus/Z3 at **`1,405 verified, 0 errors`** with zero proof escapes and 100% termination, compiles natively with `verus --compile -O`, and matches upstream `leanvm-rust-verify` on **1,704/1,704** test cases.

Code (CI green at [`2c0ad4e`](https://github.com/CruzMolina/leanvm-verifier-verus/commit/2c0ad4e)): https://github.com/CruzMolina/leanvm-verifier-verus

### What Is Proved

Both entry points in `src/lib.rs` prove exact bi-implication (`<==>`) against `src/protocol_spec.rs` (3,777 LOC), a clean-room declarative mirror of `leanVM/formal/Statement/Verifier/*.lean` with zero executable code and zero imports from the protocol modules:

```rust
pub fn verify_execution(
    bytecode: &Bytecode,
    public_input: &[u8; 32],
    proof: &[u8],
) -> (res: Result<Summary, VerifierError>)
    requires bytecode.wf(),
    ensures  res is Ok <==> spec_verify_execution(bytecode.raw_words_spec(), public_input@, proof@),
```

```rust
pub fn verify_keccak_batch(
    fiat_shamir_iv: &[u8; 32],
    log_steps: usize,
    depth: usize,
    log_inv_rate: usize,
    proof: &[u8],
) -> (res: Result<(), VerifierError>)
    ensures res is Ok <==> spec_verify_keccak_batch(
        fiat_shamir_iv@, log_steps as nat, depth as nat, log_inv_rate as nat, proof@
    ),
```

Two-way `<==>` rules out both false accepts and false rejects: dropping a Fiat-Shamir absorption, shifting a grinding mask, or skipping a constraint fails verification. Every bounds check, carry-less field reduction, and loop termination measure is proved for all inputs in Z3 with zero Lean 4 kernel overlap.

### The Four Proof Layers

The 23,625 LOC of implementation and proofs sit in four layers (plus 3,777 LOC in `src/protocol_spec.rs` and 50 LOC in `src/error.rs`; full 15-file breakdown in the repo README):

| Layer | Verified LOC | What Is Proved Universally in Verus / Z3 |
| :--- | ---: | :--- |
| Field & Hash (`field`, `hash`, `merkle`) | 4,290 | Bit-exact `0x1B` reduction mod $x^{64}+x^4+x^3+x+1$, nibble `clmul_low`, Karatsuba $\mathrm{GF}(2^{128})$ arithmetic, Itoh-Tsujii inversion, Frobenius norm-in-$K$, Fermat's Little Theorem for `E::GEN` $\in K$ ($g^{2^{64}} = g$), and full FIPS 202 `keccak_f` sponge bijections. |
| Keccak RMFE & Adjointness (`keccak`) | 3,180 | Universal RMFE multiplication homomorphism (`project(carryless(embed(a), embed(b))) == a & b` across all $2^{32}$ `u16` pairs), linear-layer adjointness ($\langle w, L(a)\rangle = \langle L^T(w), a\rangle$ over $E^{1600}$), and `<==>` refinement of 24-round `verify_keccak`. |
| PCS, Transcript & Ring-Switch (`whir`, `transcript`, `ring_switch`, `multilinear`, `da`) | 8,712 | Duplex sponge cursor-exhaustion (`finish`), universal grinding-bits bound, pruned batch Merkle soundness, Frobenius `Phi`/`W`/`ring_target` identities, WHIR ladder geometry (`derive_config`), and concrete `GluedWeight`/`StackClaim` (replacing opaque `Box<dyn Fn>`). |
| Layout, Bus & Entry Points (`layout`, `bus`, `bytecode`, `lib`) | 7,443 | Sparse-bucket bytecode MLE equivalence, symbolic degree-2 `Form` linearity across all 6 LeanISA tables (`XOR`, `MUL`, `SET`, `DEREF`, `JUMP`, `KECCAK`), 3-tree GKR grand-product bus balance, and unconditional satisfaction of runtime layout-depth guards. |

### CI Gate and Differential Parity

- **GitHub Actions ([`.github/workflows/ci.yml`](https://github.com/CruzMolina/leanvm-verifier-verus/blob/2c0ad4e/.github/workflows/ci.yml), `verus 0.2026.12.06.d8ac11a`, `1m57s` on `ubuntu-latest`, run `49065916235`):** Enforces a strict grep gate banning every Verus proof escape, `unsafe`, and panic primitive across `src/`, verifies and compiles with `-O` (`~29s` on 16-core x86-64 Linux), runs all 5 reference-vector suites, and smoke-tests the `leanvm-verus-verify` CLI.
- **Upstream parity (`tests/diff_check.py --seed 20261211`, run on 16-core Linux against upstream `leanvm-rust-verify`):** Across all 12 real exported fixtures (PCS inverse rates 1-4) plus 1,692 structured and random mutations (`accept=17`, `reject=1687`): 0 verdict mismatches, 0 exact error-message diffs across 25 rejection reasons, and 0 panics. Wall time across all 1,704 cases is `2.70s` vs. `1.83s` upstream (the gap comes from `#![forbid(unsafe_code)]`, zero external crates, and portable software `clmul`/Keccak).

### Trust Boundary

1. **Deterministic verifier refinement, not IOP soundness:** This proves the executable Rust verifier accepts if and only if the deterministic verifier specification accepts. Knowledge extraction, WHIR proximity, Schwartz-Zippel, and Fiat-Shamir ROM soundness remain in `leanVM`'s Lean 4 proofs (cross-prover soundness would require a second higher-order prover such as Rocq or Isabelle).
2. **Spec-translation and toolchain TCB:** `src/protocol_spec.rs` is a clean-room Verus translation of `formal/Statement/Verifier/*.lean` at `c2212e53be`, audited line-by-line and checked by 1,704/1,704 upstream parity rather than mechanically extracted from Lean 4. `verus`, Z3, and `rustc` codegen also remain in the TCB.
3. **Upstream pin (`c2212e53be`):** Since this pin, `leanVM` `main` merged `#1076` (144-bit `leanXMSS`/`leanSPHINCS`, 36-byte messages), `#1160` (192-bit field, plain WHIR, 128-bit security), and `#1182` (160-bit `leanXMSS`/`leanSPHINCS`).

For `leanVM` / leanEthereum maintainers: would porting this Verus verifier to `main` (post-`#1160`) be useful ahead of Q1 2027 Hegota readiness, or is another verifier crate stabilizing first?

-------------------------

