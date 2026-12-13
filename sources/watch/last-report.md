# What's new, 2026-12-13 19:35 UTC
Last saved look: 2026-12-12 23:48 UTC

## Core dev calls
  30 calls since 2026-11-08; 0 new files

## Hegotá board (Forkcast)
  no change

## EIP texts
  eip-8483.md: +84 -124 lines
    @@ -5 +5 @@
    -author: Potuz (@potuz), Justin Traglia (@jtraglia), Ignacio Hagopian (@jsign)
    +author: Potuz (@potuz), Justin Traglia (@jtraglia), Ignacio Hagopian (@jsign), Toni Wahrstätter (@nerolation)
    @@ -39,2 +39 @@
    -| `EXCESS_PQ_REGISTRATION_REQUESTS_STORAGE_SLOT` | `0` | |
    -| `PQ_REGISTRATION_REQUEST_COUNT_STORAGE_SLOT` | `1` | Number of requests added since the last system call |
    +| `INHIBITOR_STORAGE_SLOT` | `0` | Holds `INHIBITOR` while the queue is disabled, and zero otherwise |
    @@ -44,5 +43,4 @@
    -| `MIN_PQ_REGISTRATION_REQUEST_FEE` | `1` | |
    -| `PQ_REGISTRATION_REQUEST_FEE_UPDATE_FRACTION` | `17` | |
    -| `PRE_FORK_PQ_REGISTRATION_REQUEST_FEE` | `500000000000000` | Fixed fee, in wei (0.0005 ETH), charged until the first system call (provisional) |
    -| `EXCESS_INHIBITOR` | `2**256-1` | Excess value that blocks requests while the queue is disabled |
    -| `EXCESS_PRE_FORK` | `2**256-2` | Excess value that the constructor stores, which selects the fixed fee until the first system call |
    +| `PQ_REGISTRATION_REQUEST_FEE` | `500000000000000` | Fixed fee, in wei (0.0005 ETH), charged for every request before and after activation (provisional) |
    +| `INHIBITOR` | `2**256-1` | Value of the inhibitor slot that blocks requests while the queue is disabled |
    +
    +Storage slot `1` is unused, so the queue starts at the same slot as in the other request contracts.
    @@ -57 +54,0 @@
    -| `TARGET_VALIDATOR_PQ_REGISTRATION_REQUESTS_PER_BLOCK` | `512` | Number of validator requests added per block above which the fee rises |
    @@ -66 +62,0 @@
    -| `TARGET_BUILDER_PQ_REGISTRATION_REQUESTS_PER_BLOCK` | `2` | Number of builder requests added per block above which the fee rises |
    @@ -100 +96 @@
    -The contract has the same queue design as the [EIP-7251](./eip-7251.md) consolidation request contract, with one more storage slot per queued request to hold the larger record. Its fee and system call follow the [EIP-82
    +The contract has the same queue design as the [EIP-7251](./eip-7251.md) consolidation request contract, with one more storage slot per queued request to hold the larger record. It accepts registrations before the fork t
    @@ -124 +120 @@
    -1. Ensure the queue is not disabled and enough ETH was sent to cover the current PQ registration request fee (`msg.value >= get_fee()`)
    +1. Ensure the queue is not disabled and enough ETH was sent to cover the PQ registration request fee (`msg.value >= get_fee()`)
    @@ -126,5 +122,4 @@
    -3. Increase the PQ registration request count by `1`
    -4. Insert a PQ registration request into the queue for the source address, validator public key and PQ data. The signature is not stored
    -5. Emit the accepted 140-byte record as an anonymous log (`LOG0`)
    -
    -The proof of possession is a leanXMSS signature at leaf index `0` by the public key in `pq_data[0:36]`. The signed message is `keccak256(POP_DOMAIN ++ chain_id.to_bytes(32, 'big') ++ validator_pubkey ++ pq_data[0:36]) +
    +3. Insert a PQ registration request into the queue for the source address, validator public key and PQ data. The signature is not stored
    +4. Emit the accepted 140-byte record as an anonymous log (`LOG0`)
    +
    +The proof of possession is a leanXMSS signature at any leaf index by the public key in `pq_data[0:36]`. The signed message is `keccak256(POP_DOMAIN ++ chain_id.to_bytes(32, 'big') ++ validator_pubkey ++ pq_data[0:36]) +
    @@ -139 +134 @@
    -    A leanXMSS signature at leaf 0 by xmss_pubkey over
    +    A leanXMSS signature at any leaf by xmss_pubkey over
    @@ -143 +138 @@
    -    return signature_index(signature) == 0 and leanxmss_verify(xmss_pubkey, message, signature)
    +    return leanxmss_verify(xmss_pubkey, message, signature)
    @@ -160,4 +154,0 @@
    -
    -    # Increment the PQ registration request count.
    -    count = sload(VALIDATOR_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS, PQ_REGISTRATION_REQUEST_COUNT_STORAGE_SLOT)
    -    sstore(VALIDATOR_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS, PQ_REGISTRATION_REQUEST_COUNT_STORAGE_SLOT, count + 1)
    @@ -179 +170 @@
    -The following pseudocode computes the cost of an individual PQ registration request from the stored excess and request count.
    +The fee is the same for every request. `get_fee()` only checks that the queue is not disabled.
    @@ -183,30 +174,6 @@
    -    excess = sload(VALIDATOR_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS, EXCESS_PQ_REGISTRATION_REQUESTS_STORAGE_SLOT)
    -    require(excess != EXCESS_INHIBITOR, 'Inhibitor active')
    -
    -    # Until the first system call, the fee is fixed.
    -    if excess == EXCESS_PRE_FORK:
    -        return PRE_FORK_PQ_REGISTRATION_REQUEST_FEE
    -
    -    # Account for the requests already added in the current block.
    ... 183 more diff lines

## Pages
  ef-plan.txt: +5 -2 lines
    @@ -26,0 +27 @@
    +- **PQ-CL Breakout #10** (15 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2344)
    @@ -29 +29,0 @@
    -- **EIPIP Meeting #133** (16 Dec 2026, 16:00 UTC). [Forkcast](https://forkcast.org/calls/), [Agenda](https://github.com/ethereum/pm/issues/2337)
    @@ -867,0 +868 @@
    +- **PQ-CL Breakout #10** (15 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2344)
    @@ -869 +869,0 @@
    -- **P2P networking #13** (16 Dec 2026, 09:00 UTC). [Forkcast](https://forkcast.org/calls/p2p/), [Agenda](https://github.com/ethereum/pm/issues/2340)
    @@ -913,0 +914 @@
    +- **PQ-CL Breakout #10** (15 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2344)
    @@ -917,0 +919 @@
    +- **All Core Devs: Consensus (ACDC) #194** (24 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/acdc/), [Agenda](https://github.com/ethereum/pm/issues/2346)
    @@ -920,0 +923 @@
    +- **PQ-CL Breakout #9** (11 Dec 2026). [Page](https://forkcast.org/calls/pqcl/009/)
  hegota-devnet-0.md: no change
  forkcast-pqai.json: no change
  lean-sphincs-README.md: no change

## Repos
  ethereum/lean-sphincs: no change (a6d1db6)
  yoavw/bunker_mode_account: no change (5a74bbe)
  ethereum/pq-chain-analysis: 30+ new commits
    62fa616 2026-12-13 Merge pull request #2402 from skylenet/work/1537-batch-37
    b0eb235 2026-12-13 review: 3 rows settled (kept 2, removed 1)
    a32c33a 2026-12-13 Merge pull request #2401 from skylenet/work/1538-batch-42
    5982497 2026-12-13 Findings: lane reader-70 batch 42 (supersapienssnft PQ-17, Ceramic PQ-19, LostTigerz removed)
    1ef34bf 2026-12-13 Merge pull request #2400 from skylenet/work/1356-batch-23
    6578779 2026-12-13 review: reader-63 batch 23 (3 cards, task #1356)
    544331f 2026-12-13 Merge pull request #2399 from skylenet/work/1537-batch-36
    bb21f97 2026-12-13 review: 3 rows settled (kept 3) and a sender-gas row added
    86e0704 2026-12-13 Merge pull request #2398 from skylenet/work/1538-batch-41
    b156bc1 2026-12-13 Findings: lane reader-70 batch 41 (ScatterOfferer PQ-21, AceTraderSubscriptionV2 and PKPValidation PQ-17)
    b689cdd 2026-12-13 review: GrailerNFT 0xd8923918 filed as a PQ-19 signed-shortcut notice
    24308bc 2026-12-13 Merge pull request #2397 from skylenet/work/1356-batch-22
  clawdbotatg/wedgie-pq: no change (e40b3c7)
  clawdbotatg/wedgie-pqsafe: no change (4b9da4f)

## Watched EIP pull requests
  #12853 Update EIP-7851: set-delegate in the default code: MERGED -> MERGED, updated 2026-12-13
  #12604 Add EIP: Post-Quantum PeerDAS: OPEN draft -> OPEN draft, updated 2026-12-13

## New EIP pull requests touching PQ
  #12923 MERGED 2026-12-13 Update EIP-8483: accept proofs of possession at any leaf

## Call agendas (ethereum/pm)
  #2347 2026-12-13 RPC Standards #40, December 14, 2026

## Research forums
  ethresear.ch: none new
  ethereum-magicians.org: none new

## Not covered by this script
  X posts (needs Austin's browser), Austin's recorded calls (scribe), company blogs.

Saved as the new baseline.
