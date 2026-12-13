# L2s and bridges

*As of 2026-12-10. Public sources only. Company posts are plans, not decisions. No core dev call has decided anything L2-specific. Re-checked against each team's own post on Dec 10.*

**Short version:** every L2 has a plan, and they don't match each other or L1. Bridges built on sync committees have no plan at all.

## L2s

| L2 | Accounts | Proofs | Dates | Source |
|---|---|---|---|---|
| Optimism / OP Stack | Scheme "not yet decided". EIP-7702 to PQ smart accounts, then a hard fork with dual support. | Not mentioned in the roadmap. | ECDSA accounts deprecated by **January 2036**, "subject to governance approval". Sequencer and batcher "will transition", no date. | [OP Labs](https://optimism.io/blog/a-post-quantum-roadmap-for-the-superchain), Jan 2026, updated Nov 16 |
| Base | "Starting with NIST-standardized post-quantum signatures". Will publish an `ecrecover` deprecation timeline. | A TEE prover and a ZK prover (SP1). "Multiple proof systems check Base's state." | Q1 2027 signatures and account migration. H1 2027 the rest. "Targets, not commitments." | [Base](https://www.base.org/blog/post-quantum-roadmap), Dec 4; [proofs](https://www.base.org/blog/how-base-is-secured-in-layers), Nov 24 |
| Arbitrum | "The leading candidate" is "a hash-based scheme from the SPHINCS family". Working on one proof for all signatures in a batch. | Fraud proofs, "built mostly on hash functions". | None. Offchain Labs will publish a proposed roadmap; the DAO decides. | [Offchain Labs](https://www.offchain.io/blog/news/Post-Quantum-Cryptography), Dec 4 |
| ZKsync | "A separate track". No dates. | BN254 only in the final step. Adding a hash-based second proof; both must pass. | Year-end target is "built and proposed". Going live depends on review, then each chain adopts it. | [ZKsync](https://www.zksync.io/blog/beyond-bn254-airbender-prime), Dec 8 |
| Starknet | Falcon-512 accounts live, opt-in, "experimental and unaudited". | STARKs, hash-based. | Full PQ in 2027. Also moving to its own PQ L1: code public Dec 9, mainnet target Q1 2027, binding vote needed. | [Starknet](https://www.starknet.io/blog/quantum-resistance/), Aug 7; [L1 page](https://www.starknet.io/L1/); [code post](https://community.starknet.io/t/starknet-l1-code-is-now-public/116538) |
| Linea | Nothing found. | BN254 verifier on L1. "A forged proof alone cannot finalise state." | Roadmap promised the week of Dec 6. Dec 10: Consensys published the plan for the Lineth stack (BLS12-381 final proof, target January 2027; hash-based proof later; accounts "in step with Ethereum"). Linea Mainnet's own timetable is still to come from the Linea Consortium ([post](https://consensys.io/blog/our-pqai-commitment-for-lineth)). | [Linea on X](https://x.com/LineaBuild/status/2129588252923277581), Dec 6 |
| Scroll | No statement found. | STARK wrapped in a SNARK (per ETHBEAT). | — | [ETHBEAT](https://ethbeat.org/layer2s/projects/scroll) (secondary) |
| Polygon | ML-DSA-65 precompile on devnet, SLH-DSA after. | — | Mainnet undated. Full roadmap early 2027. | [Polygon](https://polygon.technology/blog/polygon-post-quantum-readiness), Dec 3 |

Things to notice:

- **Schemes differ.** Base and Polygon start with NIST schemes, Starknet has Falcon, Arbitrum leans SPHINCS, Optimism hasn't picked. L1 is leanSPHINCS. Whether one account works the same on L1 and L2 is open.
- **No L2 has said it will adopt EIP-8141 frames.**
- **Optimism's 2036 date predates the December news** and has not been publicly revised.
- Sequencer, batcher and security-council keys: Optimism says sequencer and batcher will move. Base lists "operational keys and multisigs". Offchain Labs names the Security Council. Nobody has a concrete plan or date.

## The size problem for rollups

Rollups post transactions to L1. A 5 KB signature per transaction fills the space.

- Potuz (ACDE #250 chat, Dec 3, opinion): 4–8 KB signatures are "a killer for rollups" and "Without aggregation optimistic rollups will be gone".
- Francesco Risitano (same chat): zk rollups can fold signatures into their proof. "Optimistic rollups I don't have a solution."
- The only numbers ([ethresear.ch, Nov 2](https://ethresear.ch/t/its-time-to-scale-the-trust-eip-8288-on-op-stack/26208), third-party proof of concept): a batch holds about 155 transactions instead of about 6,600. Signatures are 99% of the data. With one aggregate proof per interval the cost drops to about 3 blobs per L1 block, against 79 without. That is still 1.5 to 1.8 times ECDSA.
- That fix is EIP-8288, which is not in Hegotá.

## EIP-8151 and fault proofs

`ecRecover` will read the signer's account code, so the answer depends on chain state ([EIP-8151](https://eips.ethereum.org/EIPS/eip-8151)). A fault proof that re-runs it on L1 can get a different answer than L2 did. CPerezz raised this for Optimism at PQ-EL #1 (Dec 8). Not resolved. No response found from OP Labs or Offchain Labs. One chat reply on that call (Louis, hearsay): Optimism "are not going fault proof in Hegota, they are switching to different approach".

## Bridges and light clients

**The switch fork removes sync committees** (EIP-8530 draft, and EIP-8390). "Light clients that follow the chain through sync committees stop working at the fork." Reason: 512 hash-based signatures per block would be about 1.2 MB.

- Justin Traglia at PQ-CL #8 (Dec 8): "There will be no sync committees."
- Clients are implementing the removal: Teku has pull requests for it; Erigon merged its change on Dec 10 but does not run on the PQ devnets yet.
- The EIP points to optional execution proofs (EIP-8025) as the replacement. Objection on the [Magicians thread](https://ethereum-magicians.org/t/eip-8530-post-quantum-consensus-signatures/30592) (Dec 10): that covers execution, not consensus, so it "does not sound like a proper replacement". No reply yet.

| Bridge | Depends on | Plan |
|---|---|---|
| SP1 Helios (a sync-committee light client proven with SP1) and bridges built on it | Sync committees and a BN254-wrapped proof | None found. I have not confirmed each dependent bridge from its own docs. |
| Chainlink | Signer quorum | "Hybrid cryptography", rollout "set for 2027". NIST algorithms, none named. No per-product dates. ([Chainlink](https://chain.link/blog/post-quantum-security), Dec 7) |
| LayerZero | Signer quorum (DVNs) | Its own chain "fully post-quantum, end-to-end" by February 5. Nothing on DVN messaging. ([X](https://x.com/LayerZero_Core/status/2129015920853131429), Dec 5) |
| Circle CCTP | ECDSA attesters (per tracker) | "Circle's post-quantum program includes USDC and CCTP." No date. ([Circle](https://www.circle.com/blog/circles-preparations-for-the-post-quantum-era), Dec 4) |
| Wormhole, Axelar, Hyperlane | Signer quorum | "No public plan" ([Guardian tracker](https://guardian.security/blog/quantum-resistant-crypto-list/), Dec 6) |

## Blobs

- Blobs use KZG commitments on the BLS12-381 curve. A quantum computer breaks that. The EF's BN254 warning does not mention it.
- Replacement: EIP-8479, Merkle commitments plus STARK proofs. Still an open pull request ([EIPs #12604](https://github.com/ethereum/EIPs/pull/12604)), not merged. No fork assigned that I can source. It asked rollups for feedback; none has replied publicly.
- Fallback if KZG fails first: rollups post plain calldata. Slower and dearer, and untested. ([LambdaClass](https://blog.lambdaclass.com/making-ethereum-ready-for-pqai-day/), Nov 18)

## Open problems

1. No replacement for sync-committee light clients is specified.
2. Optimistic rollups have no accepted answer to signature size.
3. L2s are choosing different schemes from L1 and from each other.
4. EIP-8151 against fault proofs is flagged, not fixed.
5. BN254 wraps are still live on ZKsync, Linea, Scroll and others. See [apps on BN254](bn254.md).
