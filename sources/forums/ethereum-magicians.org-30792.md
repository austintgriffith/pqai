# PQ Stealth Key Derivation: m/5564/schemeId/role/index (draft ERC)

https://ethereum-magicians.org/t/30792 , fetched 2026-12-17, 4 posts

siriusthemaster | 2026-12-15 18:00:44 UTC | #1

Hi all,

I am Sirius, an independent ERC-8441 implementer and reviewer (erc8441-ts). I am not an author of ERC-8441 or ERC-8517. This is a new proposal of my own, and I would like review before I open a pr to ethereum/ERCs.

Why now

The PQAI community call of 15 December ( https://github.com/ethereum/pm/issues/2343 ) discussed a standard PQ keystore and derivation for smart accounts, with SLIP-10 plus an algorithm name as one option. Stealth keys need one more level, the role: the spending key and the viewing key of one scheme must come from separate subtrees, so that the viewing side can be handed to a scanner without any path to the spending side.

The problem

Wallets already derive ERC-8441 keys in incompatible ways. As far as I can read the code, the namnc reference and kohaku-stealth expand a 32 byte master with pq-stealth/keygen/v1, erc8441-ts takes an ERC-8499 application secret under its own label, and Tacit derives stealth keys from a separate PQ identity root. The same phrase in another wallet gives a different meta-address, and payments to the old one are not found.

Proposal

Path m / 5564 / schemeId / role / index, every level hardened (role 0 is spend, role 1 is view).
Node functions are those of ERC-8517 (HMAC-SHA512, master domain "Ethereum PQ seed"), so one implementation covers both and no elliptic curve arithmetic is needed.
Each node is expanded per algorithm with HKDF-SHA256 and info = algorithm name || length: secp256k1, ML-KEM-768, ML-KEM-1024, SLH-DSA-SHA2-128s and leanSPHINCS (the 32 byte seed of keygen in the lean-sphincs spec).
For schemeId 3 the 128 byte ERC-8441 seed is spend secp256k1 || view secp256k1 || view ML-KEM-768 (d, z), and goes through ERC-8441 key generation unchanged.
A scanner can be given the viewing node only.

The algorithm names in the HKDF info are labels of this draft only, not ERC-8499 key type strings.

This sits next to the keystore work and does not replace it. ERC-8519 and EIP-8310 cover how keys are stored, ERC-8517 how validator seeds are derived, ERC-8499 hash-based keys from a phrase. This draft covers only the stealth levels (scheme and role). A keystore entry for a delegated scanner would hold the view node key only.

Test vectors

Four cases with all intermediate values, and they are cross-checked three ways:

1. The same node code reproduces ERC-8517 Test Case 0.
2. erc8441-ts key generation on the derived 128 byte seed gives the listed meta-address hash.
3. A separate plain Python implementation (crosscheck.py in the assets folder, standard library only) of nodes, HKDF and secp256k1 gives the same node keys, scalars and public keys for all four cases.
   leanSPHINCS public keys are included, computed with the implementation that hegota-devnet-0 uses. leanSPHINCS is under audit and may change.

Draft: https://github.com/siriusthemaster/ERCs/blob/pq-stealth-key-derivation/ERCS/erc-draft_pq_stealth_key_derivation.md
Vectors and checks: https://github.com/siriusthemaster/ERCs/tree/pq-stealth-key-derivation/assets/erc-draft_pq_stealth_key_derivation

Questions

1. Tree with ERC-8517 node functions, or stealth key types under ERC-8499? I lean to the tree because delegating a viewing subtree is a node operation, but I would like to hear the ERC-8499 view.
2. Is purpose 5564 acceptable, and should it share the "Ethereum PQ seed" master with validator keys or use its own domain?
3. For leanSPHINCS the component is the 32 byte seed, and the public key depends on the pruning profile and parameter set (36 byte keys on the devnet implementation, 40 bytes in the current spec README). Should the ERC pin a profile, or leave it to the verifier?
4. Would wallet teams adopt this for new ERC-8441 meta-addresses, given that existing ones stay valid?

Thanks for any review. Errors are mine and I will correct them in public.

-------------------------

Zealynx | 2026-12-16 10:05:23 UTC | #2

Two notes on the draft. master() keys HMAC with "Ethereum PQ seed", so purpose 5564 doesn't share a tree with anything in SLIP-43/44. The namespace that matters is purposes under the ERC-8517 master (5326 for validators today), so a short registry there seems more useful than the SLIP check in Rationale. Also, with role above index, handing a scanner m/5564/s/1 instead of the index node lets it link every meta-address of that scheme. Worth a SHOULD in Security Considerations?

-------------------------

siriusthemaster | 2026-12-16 10:25:31 UTC | #3

Thanks @Zealynx, both points are right.

1. Purpose namespace: agreed. The SLIP-44 check in Rationale is not the useful one, since master() keys HMAC with "Ethereum PQ seed". I will replace it with a short list of purposes under the ERC-8517 master (5326 validators, 5564 stealth) and ask whether ERC-8517 wants to host that list.

2. Scanner delegation: yes. m/5564/s/1 lets a scanner link every meta-address of that scheme. I will add a SHOULD in Security Considerations: hand the scanner the index node m/5564/s/1/i, one node per meta-address.

What a scanner with a view node learns: which announcements pay that meta-address, the stealth addresses, amounts and timing. What it cannot do: derive the spend subtree (hardened, separate role), sign, or move funds, and with an index node it cannot link the other indexes.

Related update: ERC-8499 now requires every secret to come from a sub-root, never from the root. erc8441-ts follows this in an open PR (fingerprint aa1ad82d for slip44:60, new vectors), which is a breaking change for its earlier output.

-------------------------

siriusthemaster | 2026-12-17 11:14:00 UTC | #4

Update: ERC-8499 is being rebuilt on SLIP-0027 (30375/47), so I am moving this draft onto SLIP-0027 as well, instead of the ERC-8517 nodes and the path m/5564/schemeId/role/index.

The new shape follows the suggestion on satoshilabs/slips issue 2134: the ERC-8441 seed is an ML-KEM-768 key pair and two secp256k1 key pairs, derived below the account with erc-8441 as a script type. Provisionally:

m /  / 60 / account / erc-8441 / schemeId / index / role / scheme label / input label

with role (spend or view) above the scheme label, so the node .../index/view holds both viewing keys of one meta-address and no spending key.

@Zealynx, your two points carry over:

1. Purposes list. The stealth keys no longer sit under the ERC-8517 master, so a list of purposes there does not apply. The equivalent list is the script type labels under the account in the SLIP planned on top of SLIP-0027, and the draft asks that erc-8441 be listed there.

2. Scanner node. Added as a SHOULD: hand a scanner the viewing node of one index, one node per meta-address, not a node above the index.

No new test vectors in this revision. Every value depends on the first label, on the secp256k1 registry row that SLIP-0027 does not have yet, and on the placement of the role. An experimental implementation with provisional labels, a deterministic generator and a two path cross-check sits in erc8441-ts behind an explicit flag. It is commit 3c0d78a on branch dev/2026-12-17-default-root-slip0027: https://github.com/siriusthemaster/erc8441-ts/commit/3c0d78a3aa9cf5b9589174e558bf55c483f3a21d

-------------------------

