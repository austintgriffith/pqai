# leanFAEST: FAEST Post-Quantum Signature in leanVM

https://ethresear.ch/t/26475 , fetched 2026-12-19, 1 posts

adust09 | 2026-12-18 19:54:27 UTC | #1

Author: @adust09 from [Nyx Foundation](https://nyx.foundation/en/)

## 1.  TL;DR
[leanFAEST](https://github.com/NyxFoundation/leanFAEST) is a prototype that verifies **FAEST** signatures with **leanVM**. It makes no security proof, and it is not affiliated with the FAEST team or leanEthereum.

- FAEST is a candidate in **Round 3 of NIST's Additional Digital Signatures for Post-Quantum Cryptography** process.

-  With an experimental `AES128_ENC` opcode, leanFAEST produced an end-to-end proof of **one complete FAEST-EM-128f signature verification**, and a separate verifier process accepted that proof. 
- The cycle count is still large, though, and the cost is **not yet practical**. Section 4 gives the measured numbers and the bottlenecks. leanFAEST is an experimental prototype.

## 2. Background

### 2.1 VOLE-in-the-Head

VOLE-based zero-knowledge proofs, such as QuickSilver, rely on a **vector oblivious linear evaluation (VOLE)** correlation between the prover and the verifier:

$$
m = u\Delta + k
$$

Here $u$ is the prover's committed vector, $\Delta$ is the verifier's secret challenge, and $k$ is a mask known only to the prover. With this correlation, the prover can prove that a circuit is satisfied, for example that a multiplication gate satisfies $w_a \cdot w_b = w_c$, using only linear checks. The drawback is that this setup is **interactive** and **designated-verifier**: it depends on an OT-based setup between two specific parties.

**VOLE-in-the-Head** removes both restrictions. The prover derives the VOLE correlation itself from a set of committed seeds and uses Fiat–Shamir to make the protocol non-interactive. The resulting proof is **publicly verifiable**, which is what a signature needs.

![image|690x388](upload://qMek55890NTQEtZ0vQwFZoUnPOn.png)

*Figure 1: Overview of interactive VOLE-based ZK (QuickSilver style). Step 1 sets up the VOLE correlation through $n$ OT instances. Steps 2–5 commit to the witness $w$, open it, and check the gate relation. VOLEitH keeps this checking mechanism but derives the VOLE from committed seeds, which makes the proof non-interactive and publicly verifiable.*

### 2.2 FAEST

[FAEST](https://faest.info/) is a post-quantum signature scheme whose security rests **only on AES and Keccak (SHA3)**. Its secret key is an AES key $k$. Its public key is a pair $(x, y)$ such that

$$
\mathrm{AES}_k(x) = y .
$$

A signature is a non-interactive zero-knowledge proof of knowledge of $k$. The proof is built with VOLE-in-the-Head and QuickSilver.

In the **Even–Mansour (EM)** variants, the block cipher is used as a public permutation, and the secret is its input. This simplifies proving the key schedule. The `FAEST-EM-128f` signature used in this prototype is **4,170 bytes**.

On May 14, 2026, NIST announced that [nine candidates had advanced to the third round](https://www.nist.gov/news-events/news/2026/05/nine-candidates-advance-third-round-additional-digital-signatures-pqc) of its Additional Digital Signatures process. FAEST is  a **Round 3 candidate**, not an adopted standard.

### 2.3 Why FAEST structurally looked like a fit for leanVM

At the level of primitives and field arithmetic, two structural properties made FAEST look like a good match for leanVM (though, as Section 4 shows, AES-PRG volume ends up dominating the cost):

- **Existing Keccak-f support.** Like leanVM's hash-based signatures, FAEST avoids structured algebraic assumptions (such as lattices) and relies only on symmetric primitives (AES and Keccak). Its SHAKE128 transcript runs directly on leanVM's raw `KECCAK` permutation instruction with no VM changes.
- **Binary fields only.** FAEST uses $\mathbb{F}_{2^8}$ for AES and $\mathbb{F}_{2^{128}}$ for VOLE and QuickSilver, avoiding prime-field or ring arithmetic emulation. These map naturally onto leanVM's native binary-field operations (carry-less multiplication and XOR), requiring only a linear basis change between FAEST's representation of $\mathbb{F}_{2^{128}}$ and leanVM's tower field.

| Component | Used by FAEST | Available in leanVM |
| --- | --- | --- |
| Transcript / XOF hashing | SHAKE128 (Keccak-f) | Raw Keccak-f permutation instruction |
| One-way function & PRG | AES-128 over $\mathbb{F}_{2^8}$ | Binary-field arithmetic; baseline emulates AES with checked table lookups |
| VOLE / QuickSilver checks | Arithmetic over $\mathbb{F}_{2^{128}}$ | Carry-less MUL / XOR, after a linear basis change |

## 3. Architecture

### 3.1 Guest verification pipeline

The leanVM guest re-runs the full FAEST-EM-128f verification predicate. It covers parsing and bounds checks, the SHAKE128 transcript, BAVC reconstruction, VOLE reconstruction, consistency checks, the QuickSilver/EM check, and the final Fiat–Shamir equality.

![image|404x500](upload://aeBFlh2HuhP45oNh8YAzvuE81cw.png)


*Figure 2: Verification flow inside the leanFAEST guest. The three AES-PRG functions `expand_node`, `commitment_leaf`, and `vole_leaf` account for all of the AES-PRG calls (see Section 4).*

The guest publishes a digest that binds the public key, the message, **and the concrete signature**:

$$
\begin{aligned}
&\text{SHAKE128-32}(\texttt{"FAEST-EM-128f-v3:verification"} \parallel \texttt{0x00} \\
&\quad \parallel \operatorname{len}(\text{msg})_{\text{le64}} \parallel \text{pk} \parallel \text{msg} \parallel \text{sig})
\end{aligned}
$$

### 3.2 Experimental `AES128_ENC` opcode

The baseline guest implements AES in guest code using **checked paired-row lookups** on the unmodified leanVM ISA (with native advice constrained by the guest, not trusted as an oracle), executing 44,310,496 VM steps per verification (Section 4). To reduce this overhead, our second variant adds one guest instruction to a local copy of leanVM:

$$
\texttt{result} = \texttt{aes128\_enc}(\texttt{key}, \texttt{block})
$$

The change is carried as **21 local patches**. No upstream leanVM source was modified or submitted. The stable prover and the native verifier constrain the **complete AES-128 encryption**, including the key schedule and the binding to VM memory. The executor uses RustCrypto AES, but the algebraic proof checks its result rather than trusting it as host advice.

## 4. Benchmarks
### 4.1 Main results

All measurements were made on an **AMD Ryzen 9 PRO 8945HS** using pinned leanVM `05d8a464`, the **stable prover**, and **one thread**, with a 32 GiB cap for FAEST proof attempts. Each row is one recorded run excluding compilation, and FAEST execution and proving were measured in separate runs.

| Guest | Executed VM steps | Execution, s | Proving, s | Saved proof, bytes | Verification, s |
| --- | ---: | ---: | ---: | ---: | ---: |
| FAEST, optimized paired-row AES | 44,310,496 | 11.457025660 | OOM; no proof | — | — |
| FAEST, AES128_ENC | 15,237,764 | 2.070892429 | 1,601.644901759 | 343,440 | 0.142623861 |
| leanXMSS control | 18,056 | 0.007966355 | 4.652244349 | 223,872 | 0.028073654 |
| leanSPHINCS control | 21,081 | 0.009130071 | 7.157277686 | 232,736 | 0.029520116 |

The `AES128_ENC` proof reached a peak RSS of **17,695,096,832 bytes (16.48 GiB)** under the 32 GiB cap. Because the paired-row attempt OOM-killed at 32 GiB, **no full-proof speedup ratio is established**.

In execution-only A/B runs, `AES128_ENC` cuts executed steps by 29,072,732 (**65.61%**, from 44,310,496 to 15,237,764), all from the three AES-PRG functions—which still dominate the remaining step count:

| Caller | AES blocks | Paired-row cycles | `AES128_ENC` cycles |
| --- | ---: | ---: | ---: |
| `vole_leaf` (VOLE seed expansion) | 13,824 | 24,325,632 | 7,303,680 |
| `commitment_leaf` (BAVC leaf commitments) | 4,608 | 8,188,416 | 2,002,176 |
| `expand_node` (BAVC tree expansion) | 4,370 | 7,757,987 | 1,893,447 |
| All other functions | 0 | 4,038,461 | 4,038,461 |
| **Total** | **22,802** | **44,310,496** | **15,237,764** |

Because each `AES128_ENC` instruction still adds 10 AES round rows and 6 packing rows to the trace, this execution step ratio does not directly translate to proving time, memory, or proof size.

### 4.2 Proving-time breakdown
![image|690x427](upload://kvDWcHjRpsacQM2j5ofPl4gtlQN.png)


*Figure 3: Proving-time breakdown for the complete `AES128_ENC` proof. Bus proving, the PCS opening, and commitment dominate. The Keccak reduction takes about 1.45 s.*

The executed row counts point the same way. The guest executed **809** KECCAK rows, compared with **22,802** `AES128_ENC` rows, **228,020** AES round rows, and **136,812** AES packing rows. The cost is concentrated in AES and in the prover's bus and opening work, not in hashing.



### 4.3 Comparison with leanXMSS and leanSPHINCS

The controls in the main table produced and verified one proof each on the same host, pinned leanVM revision, stable prover, and single-threaded setup. Even so, this is **not a like-for-like comparison**:

- The controls run on **unpatched** leanVM.
- They use different hash functions, guests, and padding.
- Their public claim binds only `(pk, message)`, whereas the FAEST guest also binds the concrete signature.
- XMSS uses a benchmark pruned key.

With those caveats, the gap in Section 4.1 is still large. The tradeoff FAEST could offer is therefore a matter for discussion rather than a measured win:

- **Assumption diversity.** FAEST adds an AES-based one-way function alongside Keccak, whereas the current lean signature candidates are hash-based.
- **Statelessness.** FAEST signing does not manage state.
- **Signature size.** A `FAEST-EM-128f` signature is 4,170 bytes.

Against these, the cost of proving FAEST verification inside the zkVM is orders of magnitude higher today.

-------------------------

