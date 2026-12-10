# L2s and bridges

*As of 2026-12-10. Public sources only. Company posts are plans, not decisions. No core dev call has decided anything L2-specific. I have no primary text for Arbitrum or Linea, only news relays of their X posts.*

**Short version:** every L2 has a plan, and they don't match each other or L1. Bridges built on sync committees have no plan at all.

## L2s

| L2 | Accounts | Proofs | Dates | Source |
|---|---|---|---|---|
| Optimism / OP Stack | Scheme "not yet decided". EIP-7702 to PQ smart accounts, then a hard fork with dual support. | Fault proofs, no SNARK. Not mentioned in the roadmap. | ECDSA accounts deprecated by **January 2036**. Sequencer and batcher "will transition", no date. | [OP Labs](https://optimism.io/blog/a-post-quantum-roadmap-for-the-superchain), Jan 2026, updated Nov 16 |
| Base | "Starting with NIST-standardized post-quantum signatures". Will publish an `ecrecover` deprecation timeline. | TEE plus ZK. "Runs more than one proof system." | Q1 2027 signatures and account migration. H1 2027 the rest. "Targets, not commitments." | [Base](https://www.base.org/blog/post-quantum-roadmap), Dec 4 |
| Arbitrum | Favors SPHINCS-family. Studying one proof for all signatures in a batch. | Fraud proofs, mostly hash-based. | None. Any change goes to the DAO. | [TokenPost](https://www.tokenpost.com/news/technology/69191), Dec 5 (secondary) |
| ZKsync | "A separate track". No dates. | BN254 only in the final step. Adding a hash-based second proof; both must pass. | Second proof by year-end, per chain. | [ZKsync](https://www.zksync.io/blog/beyond-bn254-airbender-prime), Dec 8 |
| Starknet | Falcon-512 accounts live, opt-in, "experimental and unaudited". | STARKs checked on L1 directly. Not exposed. | Full PQ in 2027. Also building its own PQ L1 (code public Dec 9, vote needed). | [Starknet](https://www.starknet.io/blog/quantum-resistance/), Aug 7 |
| Linea | Nothing found. | BN254 verifier on L1. Says a forged proof alone can't finalize. | Roadmap promised the week of Dec 6; not found. | [ChainCatcher](https://www.chaincatcher.com/en/article/2310771), Dec 6 (secondary) |
| Scroll | No statement found. | BN254 wrap. | — | — |
| Polygon | ML-DSA-65 precompile on devnet, SLH-DSA after. | — | Mainnet undated. Full roadmap early 2027. | [Polygon](https://polygon.technology/blog/polygon-post-quantum-readiness), Dec 3 |

Things to notice:

- **Schemes differ.** Base and Polygon start with NIST schemes, Starknet has Falcon, Arbitrum leans SPHINCS, Optimism hasn't picked. L1 is leanSPHINCS. Whether one account works the same on L1 and L2 is open.
- **No L2 has said it will adopt EIP-8141 frames.**
- **Optimism's 2036 date predates the December news** and has not been publicly revised.
- Sequencer, batcher and security-council keys: only Optimism mentions sequencer and batcher. Nobody has a plan for council multisigs.

## The size problem for rollups

Rollups post transactions to L1. A 5 KB signature per transaction fills the space.

- Potuz (ACDE #250 chat, Dec 3, opinion): 4–8 KB signatures are "a killer for rollups" and "Without aggregation optimistic rollups will be gone".
- Francesco (same chat): zk rollups can fold signatures into their proof. "Optimistic rollups I don't have a solution."
- The only numbers ([ethresear.ch, Nov 2](https://ethresear.ch/t/its-time-to-scale-the-trust-eip-8288-on-op-stack/26208), third-party proof of concept): a batch holds about 155 transactions instead of about 6,600. Signatures are 99% of the data. With one aggregate proof per interval the cost drops back to about 3 blobs per L1 block.
- That fix is EIP-8288, which is not in Hegotá.

## EIP-8151 and fault proofs

`ecRecover` will read the signer's account code, so the answer depends on chain state ([EIP-8151](https://eips.ethereum.org/EIPS/eip-8151)). A fault proof that re-runs it on L1 can get a different answer than L2 did. CPerezz raised this for Optimism at PQ-EL #1 (Dec 8). Not resolved. No response found from OP Labs or Offchain Labs.

## Bridges and light clients

**The switch fork removes sync committees** (EIP-8530 draft, and EIP-8390). "Light clients that follow the chain through sync committees stop working at the fork." Reason: 512 hash-based signatures per block would be about 1.2 MB.

- Justin Traglia at PQ-CL #8 (Dec 8): "There will be no sync committees."
- Clients already implement the removal on PQ devnets (Teku, Erigon).
- The EIP points to optional execution proofs (EIP-8025) as the replacement. Objection on the [Magicians thread](https://ethereum-magicians.org/t/eip-8530-post-quantum-consensus-signatures/30592) (Dec 10): that covers execution, not consensus, so it "does not sound like a proper replacement". No reply yet.

| Bridge | Depends on | Plan |
|---|---|---|
| SP1 Helios, Across, Succinct's CCIP verifier, IBC Eureka's Ethereum client | Sync committees **and** a BN254 proof wrap | None found. Succinct said it will address BN254 "as soon as possible". |
| Chainlink | Signer quorum | Hybrid signatures in 2027. No algorithm, no CCIP date. (secondary) |
| LayerZero | Signer quorum (DVNs) | Its own chain fully PQ by Feb 5, 2027. No plan for DVN messaging. (secondary) |
| Circle CCTP | ECDSA attesters | Named in Circle's program. No date. |
| Wormhole, Axelar, Hyperlane | Signer quorum | "No public plan" ([Guardian tracker](https://guardian.security/blog/quantum-resistant-crypto-list/), Dec 6) |

## Blobs

- Blobs use KZG commitments on the BLS12-381 curve. A quantum computer breaks that. The EF's BN254 warning does not mention it.
- Replacement: EIP-8479, hash-based commitments plus a STARK. Draft. Planned for Izar. It asked rollups for feedback; none has replied publicly.
- Fallback if KZG fails first: rollups post plain calldata. Slower and dearer, and untested. ([LambdaClass](https://blog.lambdaclass.com/making-ethereum-ready-for-pqai-day/), Nov 18)

## Open problems

1. No replacement for sync-committee light clients is specified.
2. Optimistic rollups have no accepted answer to signature size.
3. L2s are choosing different schemes from L1 and from each other.
4. EIP-8151 against fault proofs is flagged, not fixed.
5. BN254 wraps are still live on ZKsync, Linea, Scroll and others. See [apps on BN254](bn254.md).
