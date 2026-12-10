# The tech

*As of 2026-12-10. Parameters for leanSPHINCS and leanXMSS were due to be frozen "in the coming days" as of Dec 8.*

## The one idea

Replace elliptic curves with hashes everywhere.

Hash-based signatures only need the hash function to be secure. That is the smallest assumption you can make, and Ethereum already trusts Keccak-256 for everything. The EF recommends Keccak-256 as the single hash for all of it (PQAI #1, Nov 24). Poseidon, BLAKE3 and SHA-2 were considered and not chosen.

The cost: hash-based signatures are big, and they can't be combined the way BLS can. So you need a proof system to squash many signatures into one small proof. That is leanVM.

## The pieces

| Name | What it is | Where |
|---|---|---|
| **leanSPHINCS** | Hash-based signature for user accounts. SPHINCS family. Parameters chosen Dec 9 ("chosen, not final"): 5,646-byte signature, 36-byte public key, 143-bit security. | Execution |
| **leanXMSS** | Hash-based signature for validators. Single-layer tree, 2^32 lifetime (PQ-CL #7). 2,404 bytes on pq-devnet-2, specs moving to 1,556. BLS is 96 bytes. **Stateful**: each signature uses up a one-time slot. | Consensus |
| **leanVM** | A minimal zkVM. Proves "these N signatures are valid" in one SNARK. Replaces BLS aggregation. One implementation so far. | All |
| **leanPCS** | Enshrined support for cheap post-quantum ZK proof verification. The replacement for what BN254 pairings did for privacy apps and rollups. | Execution |
| **leanDA** | Hash-based commitments and STARK proofs for blobs. Replaces KZG. | Data |
| **Waggle / WOOF** | New networking for the big proofs. Gossipsub can't carry them. WOOF splits a ~250 KB proof into 64 chunks. | Network |
| **leanSig** | Rust implementation of leanXMSS | Consensus |
| **leanMultisig** | The aggregation zkVM code | Consensus |
| **EthLib** | Lean 4 library that formally specifies consensus, execution and the crypto | All |

"lean" here is the Lean Ethereum effort. Lean 4 is the proof language. Different things, same word.

## Why stateful keys matter

leanXMSS keys are a pile of one-time signatures. Use the same slot twice and the key can be forged.

- Restoring from a seed is not enough. You need to know which slots are used.
- Two machines running the same key (normal validator failover today) can reuse a slot and burn the key.
- EIP-8310 covers recovery and backups for stateful schemes.

leanSPHINCS for user accounts avoids this problem but has a signature limit. A paymaster signing constantly has to count and rotate.

## leanSPHINCS as of Dec 9

From [pqtracker](https://pqtracker.xyz/updates/), checked by hand there:

- Own repo: [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs). One parameter set, a Lean 4 security proof, a reference EVM verifier.
- Signature 5,646 bytes. An ECDSA signature is 65.
- The 143-bit security holds if one key signs at most 340,000 times (normal users) or 32.61 million times (automated signers). The EF site says 2^30. These don't match and I don't know which is current.
- Signing takes about 14 seconds on a Ledger Nano S+ (project page). ACDT #106 heard ~50 seconds to generate a key and ~20 to sign on a Ledger Nano S.
- A Solidity verifier costs about 400K gas if used before the fork.
- First audit started Dec 9. The README says don't use in production.
- EIP-8141 still specifies the older 7,740-byte version. That is where the "7.5 KB, 118x bigger" complaint on X comes from. The chosen set is 5,646 bytes, about 87x.
- Scheme page: [sphincs.art](http://sphincs.art). Proof: [formal/README](https://github.com/ethereum/lean-sphincs/blob/main/formal/README.md).

pq-devnet-2 (Dec 8): 65,536 validators signing leanXMSS on all eight consensus clients, and finalizing.

## Seed phrase to post-quantum key

*Asked by [horsefacts, Dec 10](https://x.com/eth_call/status/2131052730009424089): what are the proposals for turning a seed phrase into an SLH-DSA or ML-DSA key?*

It works, and it is simple. Every one of these schemes makes its whole key from a short secret seed: 32 bytes for ML-DSA, 32 for leanSPHINCS, 32 for leanXMSS, 48 for the smallest SLH-DSA. So: seed phrase → normal BIP-39 seed → a hash-based derivation tree → those bytes → the scheme's key generation.

What you lose is **public derivation**. Today a watch-only wallet can make fresh addresses from an xpub because elliptic-curve keys can be added together. Hash-based and lattice keys can't. Only "hardened" derivation works, which needs the secret. The same limit already applies to ed25519 wallets (SLIP-0010).

The trap: **don't derive the new key from the old secp256k1 private key.** One project did exactly that, so breaking the exposed old key gives you the new one ([qbtc issue](https://github.com/btcq-org/qbtc/issues/231)). Use a separate hash-only tree straight from the seed.

Proposals that exist:

| What | Covers | Status |
|---|---|---|
| [ERC-8517](https://eips.ethereum.org/EIPS/eip-8517) | Validator leanXMSS keys. Hardened HMAC-SHA512 tree at `m/5326/3600/<chain_id>/<role>/<account>`. | Merged Nov 27, 2026 |
| [Project Eleven recipe](https://www.projecteleven.com/blog/generating-post-quantum-keypairs-from-a-single-24word-seed-phrase) | ML-DSA and SLH-DSA from one 24-word phrase, using BIP-32 + BIP-85 | Blog post, not a standard |
| [Lattice HD Wallets](https://eprint.iacr.org/2026/380) | Research on getting public derivation back with lattices. Needs a different scheme (Raccoon-G), not ML-DSA. | Paper |
| SLIP-0010 | The existing hardened-only pattern everyone copies | In use for ed25519 |
| Chain-specific specs (e.g. Animica) | ML-DSA-65 at their own path | One chain each |

**The gap:** there is no standard yet for Ethereum *user accounts*. ERC-8517 is validators only. And Ethereum's account scheme is leanSPHINCS, not SLH-DSA or ML-DSA, so the NIST-scheme recipes don't apply directly. A wallet-side derivation ERC for leanSPHINCS is the missing piece. Without one, a seed phrase restored in a different wallet gives a different key.

## Frame transactions (EIP-8141)

The execution-layer piece. A new transaction type made of frames:

- **VERIFY frame** — the account's own code checks the signature. This is what breaks the hard link to secp256k1. Any scheme the code can verify works.
- **SENDER frame** — does the actual action. Can also rotate the signer.
- Existing EOAs get default code so they can use frames with their current key.

What Frames does and does not do:

- It lets an account pick a new signature scheme. "They do not choose one or migrate anyone automatically."
- An account can keep its address, history and tokens when it moves to PQ.
- It also gives key rotation, separate recovery keys, scoped access.
- By itself it is not post-quantum. The tracking site says: "EIP-8141 is necessary but not sufficient."

**Vitalik's take (Dec 3):** the protocol side is simple and well understood. Most of the work is in wallets. The hard part is one standard leanSPHINCS smart-contract wallet, formally verified, with normal everyday features. That work is underway. SPHINCS can be verified in plain EVM today, so a dedicated leanSPHINCS frame is "not strictly necessary," but it makes accounts created now get cheaper automatically once aggregation (EIP-8288) lands. ([Crypto Briefing](https://cryptobriefing.com/ethereum-pqai-eip-8141-leansphincs-wallet/))

## Retiring the old key

Adding a PQ key is half the job. The old ECDSA key still works until you kill it. Two paths have to be closed:

1. **Transaction level.** The old key must not be able to send transactions. Candidate: SETSELFDELEGATE (EIP-7851). Earlier candidate: SETCODEFROM (EIP-8298).
2. **Contract level.** Contracts that call `ecrecover` (permits, for example) still accept the old key. EIP-8151 makes `ecRecover` return nothing for migrated accounts. Custom verifiers need their own handling.

**EIP-7702 delegation alone does not make you quantum-safe.** The ECDSA key keeps authority.

## Cost

- One leanSPHINCS check measured at about 60k gas of VERIFY work.
- With the EIP-8288 scheme, 3,000 gas.
- Falcon-512 in plain EVM: over 1M gas.
- Ephemeral-key approach: about 136k gas per ERC-20 transfer.
- pq-orbit at 8k attesters: about 0.55 MB of signatures per slot. Block cap 1,024 signatures, about 2.2 MB.

These are from [eip8141.io](https://eip8141.io/pq-roadmap) and [pq-orbit](https://ethlabs.org/writings/pq-orbit.html). Parameters are not frozen, so expect them to move.

## Bunker mode — what works today

No fork needed. An address hides its public key until it first sends.

- Simple version: after every spend, move everything to a fresh address.
- Practical version: a Safe with an executor key (pays gas) and a signer key. Rotate the signer to a fresh EOA after every transaction.
- Coming: a PQ ERC-4337 smart account using leanSPHINCS, aimed for before Hegotá.

"Unless you belong to a small subset of technical users, you should not migrate today." The risk of locking yourself out is bigger than the cryptographic risk. ([Ethlabs](https://ethlabs.org/writings/pqai-accounts-today.html))

One gap: a public key is visible in the mempool between broadcast and inclusion. Ephemeral keys and encrypted mempools are the proposed answers.

## EIP list

| EIP | What | Status (Dec 10) |
|---|---|---|
| 8141 | Frame transactions | Scheduled for Hegotá, headliner |
| 8288 | Signature/proof aggregation in the mempool | Merged. Targeted at I\*. |
| 7851 | SETSELFDELEGATE — retire the EOA key | Declined Sept 10, now the candidate again. Ratification pending. |
| 8298 | SETCODEFROM — earlier candidate for the same job | Replaced as candidate Dec 8 |
| 8151 | Restricted `ecRecover` | Considered for Hegotá. Flagged high-risk. Dec 9: exception added so a migrated wallet can vouch for one permit-style signature per transaction. |
| 8483 | Validator PQ key registration | Proposed for Hegotá |
| 8450 | PQ consensus key registry | Draft |
| 8365 | No new BLS withdrawal credentials | Considered for Hegotá |
| 8310 | Recovery and backup for stateful keys | Referenced by EF guidance |
| 8479 | PQ data availability (hash-based blob commitments) | Draft. I\*. |
| 8292 | PQ attestation aggregator | Not in any fork |
| 8425 | Quantum Freeze (emergency) | Merged |
| 8397 | AUTHENTICATOR scheme | Merged |
| 8512 | eth/74 messages to fetch proofs | Merged |
| 8215 | Hash-committed accounts | Open |
| 8250 / 8272 | Keyed nonces / recent roots for frames. Help privacy apps. | Lined up |
| 8530 | Breaks sync-committee light clients and bridges | Research |
| 8355 / 8051 / 8052 | ML-DSA / Dilithium / Falcon | Declined or research |
| 7805 | FOCIL | Being removed from Hegotá |
| 8198 | Quick Slots | Declined |
| 7732 / 7928 | ePBS / block-level access lists | Glamsterdam |
| 7702 | EOA delegation | Live. Not PQ by itself. |

I have these from summaries, not from reading each EIP. See [open questions](open-questions.md).
