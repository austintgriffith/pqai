# ERC-8556: Post-Quantum Privacy Pool for Ethereum

https://ethresear.ch/t/26467 , fetched 2026-12-19, 1 posts

JiangXb-son | 2026-12-18 03:20:50 UTC | #1

**Author:** PLabs ([@PLabs4](https://github.com/PLabs4)), Cyimon ([@Cyimon](https://github.com/Cyimon)) · **Status:** Draft · **Type:** Standards Track · **Category:** Core · **Created:** 2026-12-09 · **Requires:** [EIP-8288](https://eips.ethereum.org/EIPS/eip-8288)

**Description:** Post-quantum shielded pools via hash-based keys, STARK proofs, hash-based commitments, and lattice-based shared-key generation.

**Related:** [EIP-8288 Magicians](https://ethereum-magicians.org/t/eip-8288-frame-type-for-pq-sig-and-stark-aggregation/28723) · [EIP-8288](https://eips.ethereum.org/EIPS/eip-8288) · Paper (informative metrics): [Post-Quantum Privacy Protocols on Ethereum](https://github.com/PLabs4/AwesomePrivacyOnEthereum/blob/9c700973956e7f579eff5f3e9e23a30960507618/pq-privacy-protocol-on-ethereum-en.pdf)

---

This draft specifies a **post-quantum upgrade** for Ethereum shielded pools. It consumes **EIP-8288 leanPCS** (STARK verification) and **leanSPHINCS** (outer transaction authentication). Pool contracts use those interfaces; they do not redefine them.

---

## Abstract

This EIP specifies a **post-quantum (PQ) upgrade** for Ethereum shielded pools. It replaces BN254 Groth16, curve Pedersen commitments, Schnorr spend authorization, and ECDH note encryption with:

1. **Hash-based keys** — spend and view material derived with Cairo Poseidon (`ak`, `ivk`, `pk_d`), not discrete-logarithm scalars.
2. **STARK-based proofs** — Cairo owner statements proved with Stwo and verified on chain through [EIP-8288](https://eips.ethereum.org/EIPS/eip-8288) leanPCS.
3. **Hash-based commitments** — note commitments, nullifiers, and Merkle / frozen trees over Cairo Poseidon.
4. **Lattice-based shared-key generation** — ML-KEM-768 encapsulation for note encryption; ChaCha20-Poly1305 seals the plaintext.

This EIP **requires** EIP-8288: **leanPCS** verifies spend and root-update STARKs; **leanSPHINCS** authenticates how privacy transactions are submitted on Ethereum. Pool contracts use those interfaces; they do not redefine them.

## Motivation

Shielded pools historically adapted Zcash Orchard to the EVM: BN254 Groth16 proofs, embedded-curve Pedersen commitments, Schnorr spend authorization, and ECDH note encryption. Shor's algorithm breaks discrete-logarithm and pairing assumptions. Separately, the Ethereum Foundation's BN254 security warning (6 December 2026) raises a classical soundness concern for Groth16 over BN254. At the scale of roughly $100M of private activity, there is no sound BN254-based option left.

Ethereum is prioritizing **EIP-8288 leanPCS** so STARK verification is available on chain, with privacy protocols as a primary driver ([discussion](https://x.com/VitalikButerin/status/2130159061694119978)). leanPCS provides: no trusted setup, faster client-side proving than the pairing stack, and a shared cryptography and formal-verification toolchain with the consensus layer.

Privacy pools **MUST** use that interface: remove pairing- and discrete-logarithm-based spend paths, standardize hash-based ownership and ML-KEM note encryption, and verify spend and root-update statements with **EIP-8288 leanPCS**—not with a parallel committee or leanXMSS attestation layer. This EIP defines the target cryptography, owner statement, ciphertext formats, and how pools bind to leanPCS and leanSPHINCS.

[ERC-8556- Draft](https://github.com/ethereum/ERCs/pull/2362)
[EthMag:Post-Quantum Privacy Pool for Ethereum](https://ethereum-magicians.org/t/eip-8556-post-quantum-privacy-pool-for-ethereum/30705)
#### Update Log
* 2026-12-09: Initial draft, [Add ERC: Post-Quantum Privacy Pool (EIP-8288)](<https://github.com/ethereum/ERCs/pull/2362>)
* 2026-12-17: Migrate the proof system from Cairo to Plonky3, commit [< [f9aae06](https://github.com/ethereum/ERCs/pull/2362/commits/f9aae0634d402d92e0e8defcdf37afbc64a61567)>](<https://github.com/ethereum/ERCs/pull/2362#pullrequestreview-6385378979>)
* 2026-12-17: Raise the target security level to above 160 bits, commit [< [f9aae06](https://github.com/ethereum/ERCs/pull/2362/commits/f9aae0634d402d92e0e8defcdf37afbc64a61567)>](<https://github.com/ethereum/ERCs/pull/2362#pullrequestreview-6385378979>)

-------------------------

