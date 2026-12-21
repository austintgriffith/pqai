# Research posts (ethresear.ch and Ethereum Magicians)

*As of 2026-12-19. Covers Nov 16 – Dec 19, 2026. Full text of newer threads is saved in `sources/forums/`.*

ethresear.ch is where researchers post findings before they reach a call. I read the opening summary of each post below, not the full text or the replies. Anyone can post there, so quality varies; the ones marked ★ are by people who show up on the core dev calls.

## Accounts: getting off the old key

- ★ **[No need to move out: from EOA to PQ in one transaction](https://ethresear.ch/t/26495)** — Toni Wahrstätter, Dec 21. Read in full, [saved](../sources/forums/ethresear.ch-26495.md). The best plain explanation of the account plan after Berlin: frames, default code, the five-frame migration, `CREATE2` accounts with no ECDSA key, ERC-1271 and VOUCH. Parts of it go beyond the merged EIP text (Keystore, ERC-1271); details in [scope](hegota-scope.md). **Reply (TMerlini, Dec 21):** after ECDSA breaks, anyone can migrate an unmigrated account to their own key; proposes a cutoff plus ERC-8373 key bindings made earlier.

- ★ **[A faster path to PQ-EL key rotation](https://ethresear.ch/t/a-plausible-much-faster-path-towards-pq-el-key-rotation-exists-and-heres-what-itll-cost-us/26356)** — CPerezz, Dec 6. He co-wrote SETCODEFROM and now doubts it belongs in Hegotá. Toni's smaller idea, "set-key", lets an account swap its key for a post-quantum one inside a frame transaction with no wallet contract. Two days later the Dec 8 breakout picked EIP-7851 over SETCODEFROM. The call record does not cite this post, and set-key was not picked either. The reasons given on the call are in [calls](calls.md). **Reply, Dec 18 (andreolf, MetaMask, his own measurement):** 14.4M accounts hold a live EIP-7702 delegation, but 86% hold no ETH; about 489,000 hold at least 0.001 ETH (about 286,000 ETH in all), and 20 delegates cover 97% of that ETH. So the extra step under set-key matters for a few delegate contracts, not millions of users.
- ★ **[A state-backed validation of SETCODEFROM](https://ethresear.ch/t/a-state-backed-validation-of-setcodefrom/26300)** — CPerezz, Nov 27. Tested the draft against mainnet bytecode. Two things broke. It needs two new rules.
- **[In-place migration leaves ECDSA authority alive](https://ethresear.ch/t/in-place-account-migration-leaves-ecdsa-authority-alive-in-tokens-seaport-and-safe-a-behavioral-census/26358)** — Vansh Sahay, Dec 6. The best numbers on the `ecrecover` problem. Of 406 permit-capable tokens among the 3,000 most active, **359 still accept the old key's signature from a migrated account.** That is $96.2B of $103.5B in market cap once USDC is set aside. Seaport 1.5/1.6 and Safe 1.3.0/1.4.1 accept it too. Permit2 and USDC refuse.
- ★ **[Paths to post-quantum execution in Hegotá](https://ethresear.ch/t/paths-to-post-quantum-execution-in-hegota-an-experimental-comparison/26304)** — Ivan Litteri (ethrex), Nov 27. Built all four ways of carrying a leanSPHINCS signature in a frame transaction. The PROOF frame had the smallest footprint. This fed the Nov 30 decision.
- **[Standalone SLH-DSA verifier and a dormant PQ reserve](https://ethresear.ch/t/a-standalone-slh-dsa-verifier-and-a-dormant-post-quantum-reserve-for-ethereum-accounts/26347)** — Dec 5. A Solidity verifier for the NIST hash-based scheme. 7,856-byte signatures, at least 812,127 gas per check. Unaudited.
- **[E-SHRINCS: ephemeral-key PQ accounts](https://ethereum-magicians.org/t/30740)** — jcp, Dec 12. A proposal, not in any fork. Plain accounts (no frames) with a leanSPHINCS root key plus a one-time key that is replaced on every transaction. Claims everyday signatures of about 0.3–0.6 KB and about 56,000 gas for a transfer, against about 5.6 KB with leanSPHINCS alone. The big signature is used for the first transaction on a chain and for recovery (new device, dropped transaction). The wallet has to delete each used one-time key. Test patches for geth, Rabby and Viem exist. I read the summary and first replies, not the full spec.
- **[Separating identity from algorithm (ACE-GF)](https://ethresear.ch/t/separating-identity-from-algorithm-ace-gf-and-cryptographic-agility-for-the-post-quantum-era/26330)** — Dec 3. One secret root, keys for any algorithm derived from it. An IETF draft. Related to the [seed phrase question](tech.md).
- **[Relayed token signatures after migration: results from hegota-devnet-0](https://ethereum-magicians.org/t/30787)** — mortezashojaei, Dec 15. Read in full. A relayer ran `permit`, ERC-3009 and Permit2 for a migrated payer on the devnet. `ecrecover`-only paths revert; ERC-1271 paths settle. Table in [what the change breaks](ecrecover-impact.md). His follow-up is a draft **[ERC for relayable vouches](https://ethereum-magicians.org/t/30788)**.
- ★ **[EIP-8565: VOUCH instruction](https://ethereum-magicians.org/t/30828)** — Toni Wahrstätter, Dec 17. Discussion for the new instruction ([ecRecover impact](ecrecover-impact.md)). One reply (Zealynx, Dec 18): a vouch stays live to the end of the transaction, so a later call can reuse it; should accounts clear it?
- **[ERC-8569: threshold quorum verifiers](https://ethereum-magicians.org/t/30833)** — bernalli, Dec 18. One interface: "did enough members of this roster approve this action?" Comes with an ERC-1271 signer and a Safe example. Built on his [zero-DKG STARK quorum](https://ethresear.ch/t/26464) (Dec 17): SLH-DSA signers folded into one proof, about 4.69M gas to check, cheaper than raw signatures from 5 signers up. Unaudited.
- **[SLH-DSA capability fragments](https://ethresear.ch/t/26471)** — bernalli, Dec 18. Opening only. Gives session keys or agents their own slice of one SLH-DSA key, with standard signatures. Testnet proof of concept; he lists significant limits himself.
- **[Who authorized the key that signed this transaction?](https://ethresear.ch/t/26439)** — johba, Dec 16. Opening only. A PQ key that was enrolled by an ECDSA key inherits ECDSA's weakness; accounts should record which key granted which.

## Signatures and aggregation

- ★ **[Why 160 bits should be Ethereum's long-term security level](https://ethereum-magicians.org/t/why-160-bits-should-be-ethereums-long-term-security-level/30775)** — Vitalik, Dec 14. Read in full. leanSPHINCS and leanXMSS go from 144 to 160 bits, and he says that commits Ethereum to 160 everywhere in time. leanVM gets a 192-bit field next. 192-bit security is ruled out because it breaks 20-byte addresses. A proposal, with the repo already changed. Details in [tech](tech.md#leansphincs-as-of-dec-14).
- ★ **[leanSPHINCS vs Bonsai vs SHRINCS](https://ethereum-magicians.org/t/notes-on-comparison-between-leansphincs-vs-bonsai-vs-shrincs/30776)** — Vitalik, Dec 14. Read in full. One table of the three hash-based schemes (Ethereum, Zcash, Bitcoin). leanSPHINCS is the smallest at 160-bit and the slowest to verify. Bitcoin's stays at 128-bit and allows a trillion signatures. Going 10x over leanSPHINCS's limit costs 16 bits of security, not the key.

- **[Post-quantum soundness of leanVM](https://ethresear.ch/t/post-quantum-soundness-of-leanvm-a-58-bit-bound-in-a-two-oracle-qrom-and-what-is-still-open/26382)** — Dec 9. leanVM claims 125-bit classical and 62-bit quantum soundness. The 125 is proven. The author finds no proof for the 62, and proves about 58 bits in an idealized model. Draft, asking for review. Worth watching: Izar's aggregation is planned on leanVM (my note). **Update Dec 19:** re-run on current leanVM (192-bit field), the proven bound is about 60 bits; the README now says "64-bit QROM", which the author notes is half the classical figure, not a proof.
- **[Exploring PQ signature aggregation for EIP-8288](https://ethresear.ch/t/exploring-post-quantum-signature-aggregation-for-eip-8288/26261)** — Manuel Santos, Nov 16. Ran five schemes (Falcon, ML-DSA, FORS, two Raccoon variants) under a STARK. The point: with Frames plus aggregation, wallets could pick schemes that support threshold signing or watch-only derivation, which hash-based ones don't.
- **[Hash combiners](https://ethresear.ch/t/sequential-unwrapped-permutation-combiners-vs-salted-xor-for-post-quantum-hash-signatures-lean-4-proofs-and-armv8-hardware-benchmarks/26389)** — Dec 10. What if one hash family gets broken or backdoored? Compares two ways to combine several hashes so the signature survives if any one holds. Vitalik suggested one of them.
- **[What should native SLH-DSA verification cost?](https://ethresear.ch/t/26443)** — andreolf, Dec 15. Opening only. Follows the community call naming SLH-DSA as the NIST option. A contract verifier costs roughly 760K–880K gas, far over the 100,000 verify cap; the post prices a built-in one by time and by hash count.
- **[128 SLH-DSA signatures in one STARK proof](https://ethresear.ch/t/26431)** — bernalli, Dec 16. Opening only. Claims 38.3K gas per signature on today's EVM through an ERC-4337 aggregator, with no pairing curve. Unaudited.
- **leanSPHINCS timed natively** ([reply in Vitalik's comparison thread](https://ethereum-magicians.org/t/30776), andreolf, Dec 17). The 160-bit set is 920 Keccak permutations. With a good Keccak library it costs 21,800–26,500 implied gas against `ecrecover`, close to EIP-8141's rate of 25.5 gas per permutation. go-ethereum's Keccak is up to 1.8x slower. No input is more expensive than another. His own work, unreviewed.
- **[Benchmarks for PQ signature precompiles](https://ethereum-magicians.org/t/30829)** — andreolf, Dec 17. One place for ML-DSA (EIP-8051, 8355) and SLH-DSA (EIP-8538) timings and worst-case vectors. SLH-DSA SHA2 costs swing 5x with the CPU's SHA instructions; crafted invalid signatures cost up to 1.5x the median. Feeds the Dec 29 decision on extra verifiers.
- ★ **[Keccak-f opcode, EIP-8563](https://ethereum-magicians.org/t/30827)** — Kev Wedderburn, Dec 17. Discussion thread. A reply and a [post](https://ethresear.ch/t/26474) by CruzMolina (Dec 18): the provisional 60 gas is safe today, but if Keccak is ever repriced for ZK-EVMs the opcode must be repriced with it, or it becomes a 4x cheaper path. A 40-byte SHAKE256 Merkle proof with the opcode stays well under the calldata floor.
- **[leanFAEST](https://ethresear.ch/t/26475)** — Nyx Foundation, Dec 18. Verifies one FAEST signature (a NIST round-3 candidate) in leanVM, with an experimental AES opcode. Works end to end; "not yet practical" by its own numbers.
- **[160-bit leanSPHINCS parameter cliffs](https://ethresear.ch/t/26451)** — CruzMolina, Dec 16. Summary only. Argues a different tree shape cuts key generation 16x for a 2.7% larger signature (6,952 bytes). A proposal; the repo has not changed.
- **[The 160-bit soundness wall in leanVM](https://ethresear.ch/t/26462)** — CruzMolina, Dec 17. Claimed the 192-bit field picked for leanVM cannot reach provable 160-bit soundness at large sizes. **Withdrawn Dec 19:** after a reply from quangvdao and two leanVM commits, he agrees the 192-bit field should stay.

## Validators

- ★ **[Distributed validators and post-quantum signatures](https://ethresear.ch/t/distributed-validator-middlewares-and-post-quantum-signatures/26391)** — Oisín Kyne, Dec 10. Four operators can jointly produce a normal leanXMSS signature. Working in a 3-of-4 test. Nothing changes in consensus. The cost is key generation: about **347 GB of traffic per operator** for a 3-year key.
- ★ **[FOCIL and Ethereum's PQ transition](https://ethresear.ch/t/focil-and-ethereums-pq-transition/26292)** — Jihoon Song, Nov 25. How inclusion lists would work with big signatures. One PQ transaction fits per list.
- **[EIP-8559: leanXMSS signing protection interchange](https://ethereum-magicians.org/t/30778)** — Manu, Dec 14. A file listing used leaf ranges, so a key can move between signers without reusing a leaf. Presented at PQ-CL #11. Reply from Lido's TEE signer (Dec 18): supports it; suggests listing free ranges instead, which fails safe.
- **[Identifying nodes with post-quantum keys](https://ethresear.ch/t/identifying-nodes-with-post-quantum-keys/26386)** — Dec 9. Proposes an ML-DSA host key.

## Data

- ★ **[Post-quantum DAS with improved provable security](https://ethresear.ch/t/post-quantum-das-with-improved-provable-security/26285)** — Benedikt Wagner, Nov 24. A variant of the blob replacement with a tighter security proof in Lean. Slower.

## Privacy

- **[A quantum adversary shrinks Tornado Cash's anonymity set by 7x](https://ethresear.ch/t/a-quantum-adversary-shrinks-tornado-cash-anonymity-set-by-7x/26329)** — Pierre et al., Dec 3. Common belief: a broken curve means theft, not unmasking. They show it also links deposits to withdrawals, because the secret is 2.6 bits short.
- **[ERC-8556: PQ privacy pool](https://ethresear.ch/t/26467)** — PLabs, Dec 18. Opening only. A shielded pool with hash-based keys and STARK proofs, built on EIP-8288 (not in Hegotá). A draft by an outside team.
- **Stealth addresses** — four posts by one author (Nov 27 – Dec 6). Under the current scheme, a quantum attacker can link and steal every unspent stealth payment. ERC-8441 fixes discovery using ML-KEM. Zero of 22 wallets surveyed ship post-quantum stealth payments. Glamsterdam's gas change makes a stealth registration 4.7x more expensive.
- **[Quantum recoverability, formally verified in Lean](https://ethresear.ch/t/quantum-recoverability-formally-verified-in-lean/26324)** — Dec 2. A smaller goal than full PQ: make sure owners can still get funds out after a break. Done for Zcash notes.

## Formal verification

- **[EthCLLib](https://ethresear.ch/t/ethcllib-a-lean-4-framework-for-the-ethereum-consensus-specs/26283)** — Nov 23. The consensus specs written in Lean 4, with each fork as a diff on the last.
- **[Verifying leanVM's Rust verifier in Verus](https://ethresear.ch/t/26444)** — CruzMolina, Dec 15. Opening only. Rebuilds the Rust verifier as machine-checked code that matches upstream on 1,704 test cases. Independent work.

## Mood

- **[Does the smart contract concept still make sense PQAI?](https://ethresear.ch/t/does-smart-contracts-concept-still-make-sense-pqai/26357)** — Dec 6. If AI keeps finding bugs, is immutable code still a good default?

## How to refresh this

`python3 tools/whats_new.py` does it: it lists new threads on both forums whose title or text is about PQ, lists new replies on any thread these docs link to, and saves the text in `sources/forums/`. By hand:

Both forums run Discourse. Add `.json` to any URL.

```sh
curl -s -A "Mozilla/5.0" "https://ethresear.ch/latest.json?order=created&page=0"
curl -s -A "Mozilla/5.0" "https://ethresear.ch/t/26356.json"
curl -s -A "Mozilla/5.0" "https://ethresear.ch/search.json?q=pqai%20order%3Alatest"
curl -s -A "Mozilla/5.0" "https://ethereum-magicians.org/t/30718.json"
```
