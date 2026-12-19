# The tech

*As of 2026-12-10. Parameters for leanSPHINCS and leanXMSS were due to be frozen "in the coming days" as of Dec 8.*

## The one idea

Replace elliptic curves with hashes everywhere.

Hash-based signatures only need the hash function to be secure. That is the smallest assumption you can make, and Ethereum already trusts Keccak-256 for everything. The EF recommends Keccak-256 as the single hash for all of it (PQAI #1, Nov 24). Poseidon, BLAKE3 and SHA-2 were considered and not chosen.

The cost: hash-based signatures are big, and they can't be combined the way BLS can. So you need a proof system to squash many signatures into one small proof. That is leanVM.

## The pieces

| Name | What it is | Where |
|---|---|---|
| **leanSPHINCS** | Hash-based signature for user accounts. SPHINCS family. Repo parameters since Dec 14: 6,772-byte signature, 40-byte public key, 159-bit security. EIP-8141 still has the Dec 9 set (5,646 bytes). | Execution |
| **leanXMSS** | Hash-based signature for validators. Single-layer tree, 2^32 lifetime (PQ-CL #7). 2,264 bytes at 160-bit in EIP-8483 (Dec 17); it was 1,894 at 144-bit and 2,404 on pq-devnet-2. BLS is 96 bytes. **Stateful**: each signature uses up a one-time slot. | Consensus |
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
- [EIP-8310](https://eips.ethereum.org/EIPS/eip-8310) (Draft, read Dec 10) is the keystore format for these keys. Its rules:
  - The keystore file holds the encrypted seed only. The count of used slots lives somewhere else: the slashing-protection database for validator duties, a separate store for other signing.
  - Save the new count to disk before releasing a signature.
  - Importing a key with no count is a hard error, not a warning.
  - Restoring an old backup of the count is "the catastrophic case". The signer must detect it and refuse.
  - Two signers can share one key only by splitting the slots into ranges that don't overlap.
  - Parameters in its example: 2^32 slots per key.

leanSPHINCS for user accounts avoids this problem but has a signature limit. A paymaster signing constantly has to count and rotate.

## leanSPHINCS as of Dec 14

How it works, in plain English: [leanSPHINCS, explained simply](leansphincs.md).

**Dec 14: the repo moved to 160-bit security** ([lean-sphincs #90](https://github.com/ethereum/lean-sphincs/pull/90)). Signature 6,772 bytes (was 5,646), public key 40 bytes (was 36), 130,687 signatures per key for people and about 34M for automated signers. EIP-8141 has not followed yet. Numbers side by side: [implementations](implementations.md).

Why, from [Vitalik's post](https://ethereum-magicians.org/t/why-160-bits-should-be-ethereums-long-term-security-level/30775) (Dec 14, his proposal):

- 144 bits was agreed "last week". Signatures at 144 with everything else at 128 is an uneven posture, so either go back to 128 or raise everything. He argues for raising everything to 160, over years, not now.
- The reason to go above 128 is doubt about what AI can do to hash functions over a long time. Things like light clients baked into hardware cannot be upgraded later.
- Why 160 and not 192: above 160 the 20-byte address format has to change, and nobody has a good way to do that. At 160 with 20-byte addresses Ethereum gives up address collision resistance, which he accepts for now.
- Cost: signatures and STARKs grow about 1.56x against 128-bit; everything else 1.25x at most. STARK proofs go from about 70 kB to 87–110 kB.
- Next: leanVM moves to a 192-bit field (from 128) "in the next week or two". EIP-8288 with leanPCS "in six months" would use the same field.

How it compares, from [his second post](https://ethereum-magicians.org/t/notes-on-comparison-between-leansphincs-vs-bonsai-vs-shrincs/30776) (Dec 14):

| Scheme | For | Security | Hash | Signature | Hashes to verify | Signatures per key |
|---|---|---|---|---|---|---|
| SHRINCS | Bitcoin proposal | about 128 | SHA-256 | 5,777 bytes | 420–2,745 | 1.1 trillion |
| Bonsai | Zcash | about 160 | BLAKE2 | 7,812 bytes | 656 | 2.92M (pruned), 461M |
| leanSPHINCS | Ethereum | about 160 | Keccak | 6,772 bytes | 920 | 131K (pruned), 34M |

- Ethereum trades compute for bytes: in core dev thinking compute is cheapest, bandwidth is in the middle, permanent storage costs most. So leanSPHINCS is 1 KB smaller than Bonsai and takes more hashes to verify.
- Keccak costs more per hash than BLAKE2. To keep signing time equal, leanSPHINCS uses smaller bottom trees, which is why its per-key limit is lower.
- The limit is soft. Sign 10x past it and security drops from about 160 bits to about 144.
- He does not expect Ethereum and Zcash to share one scheme: different hash functions already make them differ.

Earlier, from [pqtracker](https://pqtracker.xyz/updates/) on Dec 9, checked by hand there:

- Own repo: [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs). One parameter set, a Lean 4 security proof, a reference EVM verifier.
- Signature 5,646 bytes then (6,772 since Dec 14). An ECDSA signature is 65.
- The Dec 9 set allowed 340,000 signatures per key for normal users and about 32.6M for automated signers. Forkcast lists that as decided (PQTS #18, still under audit). The repo replaced those numbers on Dec 14.
- On a Ledger Nano S+: modelled at about 50 seconds to make a key and 18–29 to sign ([proof-of-concept repo](https://github.com/nconsigny/lean-sphincs-HW-PoC); ACDT #106 heard the same). See [wallets](wallets.md).
- A Solidity verifier costs about 400K gas if used before the fork.
- First audit started Dec 9. The README says don't use in production.
- EIP-8141 specified an older 7,740-byte version until Dec 11. That is where the "7.5 KB, 118x bigger" complaint on X comes from. The EIP now uses the 5,646-byte set, about 87x ([EIPs #12912](https://github.com/ethereum/EIPs/pull/12912)). The repo's 6,772 bytes is about 104x.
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
| [ERC-8517](https://eips.ethereum.org/EIPS/eip-8517) | Validator leanXMSS keys. Hardened HMAC-SHA512 tree at `m/5326/3600/<chain_id>/<role>/<account>`. | Draft, merged Nov 27, 2026 |
| [ERC-8499](https://github.com/ethereum/ERCs/blob/master/ERCS/erc-8499.md) | User keys, hash-based schemes. No tree; forbids BIP-32. Defines SLH-DSA only, not leanSPHINCS. | Draft, merged Nov 27, 2026 |
| [SLIP-0027](https://github.com/satoshilabs/slips/blob/master/slip-0027.md) | SatoshiLabs' own scheme for ML-DSA, SLH-DSA, XMSS. Gives different keys than ERC-8499. | Draft, merged Dec 1, 2026 |
| [Project Eleven recipe](https://www.projecteleven.com/blog/generating-post-quantum-keypairs-from-a-single-24word-seed-phrase) | ML-DSA and SLH-DSA from one 24-word phrase, using BIP-32 + BIP-85 | Blog post, not a standard |
| [Lattice HD Wallets](https://eprint.iacr.org/2026/380) | Research on getting public derivation back with lattices. Needs a different scheme (Raccoon-G), not ML-DSA. | Paper |
| SLIP-0010 | The existing hardened-only pattern everyone copies | In use for ed25519 |
| Chain-specific specs (e.g. Animica) | ML-DSA-65 at their own path | One chain each |

**The gap:** two drafts for user keys exist (ERC-8499, SLIP-0027) and they disagree. Neither defines a leanSPHINCS key type. Until one does, a seed phrase restored in a different wallet gives a different key. More in [wallets](wallets.md).

## Frame transactions (EIP-8141)

*Read from the [EIP text](https://eips.ethereum.org/EIPS/eip-8141) on 2026-12-10 (copy in `sources/eips/`). Status: Draft. It lists EIP-7851 as a requirement.*

A new transaction type (`0x06`). It has no signature field. It is a list of up to 64 frames, and each frame has a mode:

| Mode | What it does |
|---|---|
| **PROOF** | Carries a signature or proof and names a verifier. Says "this key signed this message". Must come first. |
| **VERIFY** | Read-only call into the account (or a paymaster). The code checks which claims were proved, then calls `APPROVE` for execution, payment or both. If it fails, the transaction is invalid. |
| **SENDER** | The actual call, made as the account. Only runs after approval. |
| **DEFAULT** | A call from a fixed entry-point address. Used to deploy the account or for a paymaster's clean-up. |

Things I had wrong or missing before reading it:

- **Signatures live in proof frames, not in the account's code.** The account's VERIFY code never sees the signature. It asks `HASCLAIM(verifier, key, message)` and gets yes or no. This is what lets a later fork remove the signature from the transaction and replace it with one proof per block.
- **Two built-in verifiers** since Dec 11: secp256k1 (3,000 gas) and leanSPHINCS (21,200). The P-256 one (6,900) was removed. They are not precompiles. Only a proof frame can use them; a contract can't call them. Addresses `0x81a1`–`0x81a3` are devnet placeholders.
- **Any contract can be a verifier too**, if it is pure: no storage reads, no calls except to precompiles. So other schemes (Falcon, a STARK) work without a fork, at full EVM cost.
- **A plain EOA works as is.** An account with no code gets "default code": it approves if the transaction proves a secp256k1 signature from that address.
- **One-transaction migration is in the spec** (Example 1c). Frame 0 proves the old ECDSA key. Frame 1 proves the new leanSPHINCS key. Then a "set-delegate" call turns ECDSA off and points the account at wallet code, and the next frame stores the new key. The last two are an atomic batch: if setup fails, ECDSA stays on.
- **Batches.** Frames can be flagged as an atomic batch (approve + swap, both or neither).
- **Paymasters** are a second VERIFY frame that approves payment. Any EOA can be one.
- **The signature bytes are not signed.** The signed hash covers the claim and the proof's length, not the proof. A relay can swap in another valid proof, so the transaction hash can change. Code must rely on claims, never on proof bytes.
- **Public mempool limit:** validation, proofs included, must fit in 100,000 gas. A STARK checked by a contract won't fit, so it can't use the public mempool.
- **Wallets must estimate gas per frame, in two kinds** (execution and state), and set one `max_fee` in wei. A proof frame is charged its full limit.
- `tx.origin` is the frame's caller, not the old meaning.

What Frames does and does not do:

- It lets an account pick a new signature scheme. "They do not choose one or migrate anyone automatically."
- An account can keep its address, history and tokens when it moves to PQ.
- By itself it is not post-quantum. The tracking site says: "EIP-8141 is necessary but not sufficient."

**leanSPHINCS in the EIP text (since Dec 11, [EIPs #12912](https://github.com/ethereum/EIPs/pull/12912); behind the repo since Dec 14):** 5,646-byte signature and a 36-byte public key (18-byte seed + 18-byte root), both carried in the proof. The account stores `keccak256(pk)`. 21,200 gas (830 Keccak permutations). 340,000 signatures per key, or 32,610,000 for the automated profile. It follows [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs). Before Dec 11 the text said 7,740 bytes, a 32-byte key and 2^30 signatures.

**Vitalik's take (Dec 3):** the protocol side is simple and well understood. Most of the work is in wallets. The hard part is one standard leanSPHINCS smart-contract wallet, formally verified, with normal everyday features. ([Crypto Briefing](https://cryptobriefing.com/ethereum-pqai-eip-8141-leansphincs-wallet/))

## Retiring the old key

*Read from the EIP texts on 2026-12-10. All three are Drafts.*

Adding a PQ key is half the job. The old ECDSA key still works until you kill it. Two paths have to be closed:

**1. Transactions — [EIP-7851](https://eips.ethereum.org/EIPS/eip-7851), SETSELFDELEGATE.**

- Today a delegated EOA's code is `0xef0100 || address`. This adds a second form, `0xef0101 || address`: same delegation, ECDSA off.
- With `0xef0101`, the old key can't send transactions or sign new EIP-7702 delegations. The mempool rejects them.
- It can never be turned back on. The wallet code can still point the account at different code later.
- Two ways in: wallet code runs the new opcode, or (for a plain EOA) the frame transaction's set-delegate call does it.
- Third way, since Dec 17: a new contract can run it in its constructor ([EIPs #12947](https://github.com/ethereum/EIPs/pull/12947)). The account then starts as a 23-byte pointer to a shared wallet, with no ECDSA key ever. Draft text.
- Ways to brick the account, all permanent: delegate to an address with no code, to a precompile, or to another delegated account. Whoever can later deploy code at the delegate address controls the account. Wallets must check.
- It does **not** stop contracts that check ECDSA themselves (`permit`). That is EIP-8151.

**2. Contracts — [EIP-8151](https://eips.ethereum.org/EIPS/eip-8151), restricted `ecRecover`.**

- `ecRecover` returns nothing if the recovered address holds code other than a plain `0xef0100` delegation. A migrated account (`0xef0101` or real code) is rejected.
- Exception ("vouch"): the account's own code can mark one exact signature as valid for the rest of the transaction. This keeps old multisigs with fixed owner lists usable. Since Dec 18 the vouch is its own instruction, VOUCH (`0xa5`, 100 gas), in [EIP-8565](https://eips.ethereum.org/EIPS/eip-8565). It lasts across frames, and a library run through `DELEGATECALL` can no longer vouch by writing transient storage. A cleanup moving the vouch text out of EIP-8151 is open ([EIPs #12983](https://github.com/ethereum/EIPs/pull/12983)).
- Gas: 5,900 cold, 3,000 warm (3,000 today). The base cost went down to 2,800 on Dec 15 ([EIPs #12854](https://github.com/ethereum/EIPs/pull/12854)) so a warm signer costs what it does now. **A contract that forwards exactly 3,000 gas to `ecrecover` breaks for every valid signature.**
- Does not cover contracts with their own ECDSA code in Solidity.
- L2s that re-run `ecrecover` in fault proofs must apply the same check with their own state.

**Still open after both:** `HASCLAIM` does not look at account code, so a contract that tests a secp256k1 claim (a paymaster the account owns, say) keeps accepting the old key. The EIP tells owners to withdraw first.

**The alternative — [EIP-8298](https://eips.ethereum.org/EIPS/eip-8298), SETCODEFROM.** Instead of a delegation flag, the account takes real contract code copied from a deployed template. ECDSA then stops under the existing rule that accounts with code can't sign transactions. Also gives cheap clones and in-place upgrades. EIP-7851 and EIP-8298 both claim opcode `0xA7`. EIP-7851's text says a later fork may add SETCODEFROM on top. PQ-EL #1 (Dec 8) preferred 7851; no call has ratified it.

**EIP-7702 delegation alone does not make you quantum-safe.** The ECDSA key keeps authority.

## Cost per send

*Redone 2026-12-19 from the EIP-8141 text of that day. Draft numbers; they will move. Nothing measured on a devnet yet.*

A frame transaction pays the larger of (a) normal gas or (b) a floor. Since Dec 19 the floor is 9,000, plus 48 gas per byte of a signature checked by a built-in verifier, plus 64 gas per other byte ([EIPs #12919](https://github.com/ethereum/EIPs/pull/12919), [#12966](https://github.com/ethereum/EIPs/pull/12966)). Before that it was 12,000 plus 64 for every byte. The lower rate for signatures is meant to last until aggregation. For a multi-kilobyte signature the floor always wins, so **the cost is the signature's size, not the checking.**

| Send ETH from... | Signature | Gas, about | At 1 gwei |
|---|---|---|---|
| EOA, frame transaction, ECDSA | 65 bytes | 24,000 | 0.00002 ETH |
| PQ account, leanSPHINCS (EIP-8141 text) | 5,646 bytes plus the 36-byte key | 290,000 (the EIP's own figure) | 0.0003 ETH |
| PQ account, if EIP-8141 follows the repo (Dec 14 set) | 6,772 bytes plus the 40-byte key | 345,000 | 0.00035 ETH |
| PQ account, the old set (EIP-8141 before Dec 11) | 7,740 bytes | 516,000 | 0.0005 ETH |
| PQ account, after aggregation (EIP-8288) | not in the block | roughly 50,000 | 0.00005 ETH |

- At the old flat 64 gas per byte, the EIP says the same send would be about 380,000; it was in this table until Dec 19.
- Cross-check for the old set: the [Ethlabs PQAI-Accounts README](https://github.com/ethlabs-org/PQAI-Accounts) gives 518,881 gas for the same transfer.
- Checking a leanSPHINCS signature natively is 21,200 gas (830 Keccak permutations) in the EIP text. The devnet-1 draft proposes 23,500 for the 160-bit set. A MetaMask engineer timed the 160-bit set at 920 permutations and 21,800–26,500 implied gas with a good Keccak library, so the rate holds ([andreolf, Dec 17](https://ethereum-magicians.org/t/30776)). The byte floor is larger, so the floor is what you pay.
- EIP-8288 charges 3,000 gas per signature plus 30,000 for its share of the block proof: 33,000 per signature. See [Aggregation](#aggregation-eip-8288) below.
- Before the fork, in a smart account: the onchain verifier is about 80,800 gas to run plus a 469,912-gas data floor after Glamsterdam (lean-sphincs README, Dec 18; Geas assembly, not Solidity, since Dec 17). Measured on a Base fork with the Dec 10 set: about 0.40M gas a send ([implementations](implementations.md)).
- A block is also limited by bytes. 5.6 KB per transaction (6.8 KB on the Dec 14 set) is the network cost until aggregation ships.

Other numbers: Falcon-512 in plain EVM is over 1M gas. pq-orbit at 8k attesters is about 0.55 MB of signatures per slot ([eip8141.io](https://eip8141.io/pq-roadmap), [pq-orbit](https://ethlabs.org/writings/pq-orbit.html)).

## Aggregation (EIP-8288)

*Read in full from [EIP-8288](https://eips.ethereum.org/EIPS/eip-8288) on 2026-12-10. Draft, by Vitalik Buterin and Thomas Coratger. Not in Hegotá.*

The transaction stops carrying its signature. It carries a 96-byte note instead: scheme, message hash, public key. The block carries one proof that every note in it has a valid signature.

- **New frame mode 5**, a "dependency" frame. Up to 256 notes per frame. It runs no code.
- **One proof per block.** A recursive STARK, up to 1 MiB, sent next to the block, not in the header or body. The header gets two new 32-byte fields that commit to it. The EIP says measured proofs are about a third of the limit.
- **The mempool does the work.** A wallet sends the transaction with the raw signature. Mempool nodes fold everything they hold into one proof every second and pass that on. Builders do the same thing once more for the block.
- **Limits per transaction:** 16 leanSPHINCS signatures and 1 STARK.
- **Gas:** 33,000 per signature (3,000 plus 30,000 for the proof share). Charged even if the transaction reverts.
- **Only leanSPHINCS works in this draft.** The STARK scheme (`0x11`), the one privacy apps need, is "reserved" and invalid until a hash rule is defined for it.
- Other signature schemes get no help: use them unaggregated and pay full cost, or wrap them in a STARK yourself.
- Not done: the proof's verification key and the hash function are "TBD". No reference implementation.
- How it meets EIP-8141: 8141 says a proof frame's (verifier, message, key) is the same triple 8288 aggregates, and "a later EIP" can let the protocol strip the proof. 8288 itself still describes its own mode-5 frame and does not mention proof frames. The two texts have not been merged.
- It is written to work with FOCIL (EIP-7805), which is out of Hegotá.
- An edge case, but interesting: someone built the idea as a contract. [Aseity](implementations.md#aseity--unattended-backpackaseity) checks one recursive leanVM proof in Solidity on mainnet, for 110 to 130 million gas a settlement (its README, Dec 14). Not audited.

## Validators: registering and switching

*Read from [EIP-8483](https://eips.ethereum.org/EIPS/eip-8483) and [EIP-8530](https://eips.ethereum.org/EIPS/eip-8530) on 2026-12-10. EIP-8483 re-read on 2026-12-13 after its fee and proof rules changed, and on 2026-12-14 after it opened to `0x01`. Both Drafts.*

**EIP-8483 (in Hegotá): register a PQ key.**

- The validator's **withdrawal address** calls a system contract with one 80-byte field that starts with the 40-byte leanXMSS public key, plus a 2-byte sweep threshold (text of Dec 17; it was 72 bytes with a 36-byte key).
- The same contract takes a **consolidation request**: the 80 bytes hold zeros and a target validator's BLS key, with no PQ key and no proof. It asks for the validator to be merged into the target at the switch fork. One 80-byte field for both was decided at PQ-CL #10 (Dec 15).
- The BLS key is not used. That is the point: once BLS is in doubt, a BLS-signed "here is my new key" proves nothing.
- Needs a 2,264-byte proof that you hold the key. Fee: a fixed 0.0005 ETH per request, before and after the fork (provisional). The moving fee was removed on Dec 12–13. Gas is about 640,000 to 748,000 per request before the fork and at least 153,096 after, so registering early costs about 0.0006 ETH more at 1.1 gwei (the EIP's numbers, Dec 17).
- **`0x01` and `0x02` validators can register** (since Dec 14, [EIPs #12861](https://github.com/ethereum/EIPs/pull/12861); it was `0x02` only). `0x00` must convert first. The contract cannot see credentials, so a `0x00` request still pays the fee and is then ignored.
- Moving a validator between clients needs the list of used leaves to come along. A draft file format for that was posted Dec 14 ([EIPs #12926](https://github.com/ethereum/EIPs/pull/12926), [thread](https://ethereum-magicians.org/t/30778)).
- You can register again to replace it. What counts is what is registered when the switch fork activates.
- Why `0x02` conversion is slow today: rewards only sweep out above 2,048 ETH. [EIP-8148](https://eips.ethereum.org/EIPS/eip-8148) (Draft, "considered" for Hegotá) lets a `0x02` validator set its own sweep level.
- The contract can be deployed and used before the fork.
- Trap: the proof can now use any one-time slot (leaf) of the key ([EIPs #12923](https://github.com/ethereum/EIPs/pull/12923), merged Dec 13; it was fixed to the first slot before). A key must never sign two different things at the same leaf. If it does, an attacker can forge a proof and register that key for their own validator. The contract can't stop this. The EIP says tools should track used leaves and refuse to reuse one, including when the validator later signs consensus messages.

**EIP-8530 (Izar candidate): switch from BLS to XMSS.**

- At the fork, registered validators switch keys. **Unregistered validators are exited**, and can withdraw only after a long delay.
- **Validators still on `0x00` credentials have no withdrawal address, so their funds are locked.** BLS-signed credential changes stop being accepted.
- The `0x00` wind-down is staged across forks (read Dec 10):
  - [EIP-8365](https://eips.ethereum.org/EIPS/eip-8365), Hegotá: a deposit that would create a new `0x00` validator is skipped and **the ETH is not recoverable**. This also hits deposits made before the fork that are still queued. Top-ups still work.
  - [EIP-8433](https://eips.ethereum.org/EIPS/eip-8433), written for Izar, not accepted for any fork yet: from a published date, remaining `0x00` validators are exited at a capped rate. Balances are not touched; converting to `0x01` still pays out in full.
  - Later EIPs (not written yet, per these two): reduce the leftover balances to zero, then remove the `0x00` code.
  - About 9,200 `0x00` validators were left in August 2026, roughly 300,000 ETH. Several hundred have not attested in six months, likely lost keys.
- Aggregate signatures become STARK proofs. One proof per block.
- Committees per slot drop from 64 to 16. Four assigned aggregators each. Attestations are included two slots later, not one.
- Deposits are no longer signed.
- **Sync committees and the light-client protocol are removed.** Light clients and bridges built on them stop at the fork. The EIP points to optional execution proofs (EIP-8025) instead.
- Running one key on two machines, or restoring without the slashing-protection history, can leak the key.
- Offences from just before the fork can't be slashed in protocol; the plan is a social slashing by hard fork.

## Bunker mode — what works today

No fork needed. An address hides its public key until it first sends.

- Simple version: after every spend, move everything to a fresh address.
- Practical version: a Safe with an executor key (pays gas) and a signer key. Rotate the signer to a fresh EOA after every transaction.
- Coming: a PQ ERC-4337 smart account using leanSPHINCS, aimed for before Hegotá.
- A different design with the same name: Yoav Weiss's [Bunker Mode Account](implementations.md), an ERC-4337 account that retires its key on every send.

"Unless you belong to a small subset of technical users, you should not migrate today." The risk of locking yourself out is bigger than the cryptographic risk. ([Ethlabs](https://ethlabs.org/writings/pqai-accounts-today.html))

One gap: a public key is visible in the mempool between broadcast and inclusion. Ephemeral keys and encrypted mempools are the proposed answers.

## EIP list

| EIP | What | Status (Dec 19) |
|---|---|---|
| 8141 | Frame transactions. Read. | Scheduled for Hegotá, headliner. Draft. |
| 8288 | One recursive STARK per block stands in for signatures and proofs. Read. | Draft. Targeted at Izar. |
| 7851 | SETSELFDELEGATE — retire the EOA key. Read. | Scheduled for Hegotá (ACDE #251, Dec 17). Allowed in constructors since Dec 17. |
| 8298 | SETCODEFROM — copy real code onto the account. Read. | Declined for Hegotá (ACDE #251) |
| 8151 | Restricted `ecRecover`. Read. | Scheduled for Hegotá (ACDE #251). The vouch moved to EIP-8565. |
| 8565 | VOUCH instruction for `ecRecover`. Read. | Draft, Dec 17. In the devnet-1 draft. |
| 8560 | Attester slashings off from Glamsterdam until Izar. Read in part. | Agreed at PQ-CL #11 (Dec 18), to be ratified. A node rule (soft fork), not a fork EIP. |
| 8562 / 8563 | SLH-DSA verifier for proof frames / Keccak-f[1600] opcode | Proposed for Hegotá; final round Dec 29. 8562 default out, 8563 default in. |
| 8483 | Validator and builder PQ key registration. Read. | Scheduled for Hegotá (ACDC #193) |
| 8450 | PQ consensus key registry | Draft |
| 8365 | Reject deposits that create new `0x00` validators. Read. | Scheduled for Hegotá (ACDC #193) |
| 8433 | Exit remaining `0x00` validators after a grace period. Read. | Not taken further at ACDC #193 ("we will not PFI this"). Its own text targets Izar. |
| 8015 | Remove old deposit and eth1data fields. Cleanup, no PQ content. Read. | Scheduled for Hegotá |
| 8148 | Custom sweep threshold for `0x02` validators. Not PQ, but makes converting to `0x02` easier. Read in part. | Declined for Hegotá (ACDE #251); expected back for Izar |
| 7819 | SETDELEGATE (`0xf6`): a contract creates delegation accounts, for cheap clones. **Not** a way to retire an EOA key; do not confuse with EIP-7851. Read. | Draft |
| 8310 | Keystore format for stateful keys (XMSS). Read. | Draft. Referenced by EF guidance |
| 8479 | PQ data availability (hash-based blob commitments) | Open pull request (EIPs #12604), not merged. Listed for Izar in [forks](forks.md). |
| 8292 | PQ attestation aggregator | Not in any fork |
| 8425 | Quantum Freeze (emergency) | Merged |
| 8397 | AUTHENTICATOR scheme | Merged |
| 8512 | eth/74 messages to fetch proofs | Merged |
| 8215 | Hash-committed accounts | Open |
| 8250 / 8272 | Keyed nonces / recent roots for frames. Help privacy apps. | Declined for Hegotá (ACDE #251) |
| 8530 | Replace BLS with XMSS in consensus. Removes sync committees. Read. | Draft. Izar candidate. |
| 8355 / 8051 / 8052 | ML-DSA / Dilithium / Falcon | Declined or research |
| 7805 | FOCIL | Declined for Hegotá (ACDC #193) |
| 8198 | Quick Slots | Declined |
| 7732 / 7928 | ePBS / block-level access lists | Glamsterdam |
| 7702 | EOA delegation | Live. Not PQ by itself. |

Rows marked "Read" I read in the EIP text on Dec 10 (copies in `sources/eips/`). The rest are from summaries. Every EIP here is still a Draft; "scheduled" is a call decision, not an EIP status.
