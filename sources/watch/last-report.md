# What's new, 2026-12-12 23:48 UTC
Last saved look: 2026-12-10 20:11 UTC

## Core dev calls
  30 calls since 2026-11-07; 0 new files

## Hegotá board (Forkcast)
  no change

## EIP texts
  eip-7851.md: +5 -1 lines
    @@ -77,0 +78,2 @@
    +[EIP-7702](./eip-7702.md) processes the authorization list before execution, so a single transaction can install a `0xef0100` delegation on an undelegated EOA and call that account to sweep funds and execute `SETSELFDEL
    +
    @@ -126 +128,3 @@
    -This EIP only invalidates protocol-level ECDSA-authenticated transactions and [EIP-7702](./eip-7702.md) authorizations. Contracts that verify ECDSA signatures directly, such as token `permit` functions, will not automat
    +This EIP only invalidates protocol-level ECDSA-authenticated transactions and [EIP-7702](./eip-7702.md) authorizations. Contracts that verify ECDSA signatures directly, such as token `permit` functions, will not automat
    +
    +Wallets should refuse to execute `SETSELFDELEGATE` unless the proposed delegate can authorize spending without relying on the delegating account's protocol-level ECDSA authority. If [EIP-8151](./eip-8151.md) is also act
  eip-8141.md: +27 -43 lines
    @@ -44 +43,0 @@
    -| `SECP256R1N`               | `0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551` |
    @@ -46 +44,0 @@
    -| `P256_VERIFIER`            | `address(0x81a2)` |
    @@ -51 +49 @@
    -The three verifier addresses above are provisional devnet assignments.
    +The two verifier addresses above are provisional devnet assignments.
    @@ -239 +237 @@
    -This EIP defines three **protocol verifiers** for the signature schemes the protocol supports. Each is a reserved **claim-only** address, not a precompile: only a proof frame targeting the address directly can invoke th
    +This EIP defines two **protocol verifiers** for the signature schemes the protocol supports. Each is a reserved **claim-only** address, not a precompile: only a proof frame targeting the address directly can invoke the 
    @@ -254,4 +252,3 @@
    -| `P256_VERIFIER`        | public key address | `r || s || qx || qy` (32 bytes each)         | 6900     |
    -| `LEANSPHINCS_VERIFIER` | public key `pk`    | `signature (7740 bytes)`                     | 13200    |
    -
    -A key that is an address is left-padded to 32 bytes. The address of a P-256 public key is `keccak256(qx || qy)[12:]`. Each function below returns whether its signature is valid.
    +| `LEANSPHINCS_VERIFIER` | public key hash    | `pk (36 bytes) || signature (5646 bytes)`    | 21200    |
    +
    +A key that is an address is left-padded to 32 bytes. The hash of a leanSPHINCS public key is `keccak256(pk)`. Each function below returns whether its signature is valid.
    @@ -273,2 +270,2 @@
    -def p256_verifier(input) -> bool:
    -    if len(input) != 192:
    +def leansphincs_verifier(input) -> bool:
    +    if len(input) != 5746:
    @@ -276,7 +273,2 @@
    -    key, msg = input[0:32], input[32:64]
    -    r = int.from_bytes(input[64:96], "big")
    -    s = int.from_bytes(input[96:128], "big")
    -    qx, qy = input[128:160], input[160:192]
    -    # r and s must be canonical, with low-s, so each signature has one encoding.
    -    # P256VERIFY itself accepts high-s signatures, so signers that produce a high-s value must normalize it to SECP256R1N - s before use.
    -    if not (0 < r < SECP256R1N) or not (0 < s <= SECP256R1N // 2):
    +    key, msg, pk, signature = input[0:32], input[32:64], input[64:100], input[100:5746]
    +    if key != keccak256(pk):
    @@ -284,9 +276 @@
    -    if key != keccak256(qx + qy)[12:].rjust(32, b"\x00"):
    -        return False
    -    return P256VERIFY(msg, r, s, qx, qy)
    -
    -def leansphincs_verifier(input) -> bool:
    -    if len(input) != 7804:
    -        return False
    -    key, msg, signature = input[0:32], input[32:64], input[64:7804]
    -    # Every 7740-byte string encodes exactly one leanSPHINCS signature, and the scheme is
    +    # Every 5646-byte string encodes exactly one leanSPHINCS signature, and the scheme is
    @@ -294,4 +278,4 @@
    -    return leansphincs_verify(key, msg, signature)
    -```
    -
    -A leanSPHINCS public key `pk` is its 16-byte `PK.seed` followed by its 16-byte `PK.root`, the root of its top tree. leanSPHINCS is the stateless hash-based signature scheme over Keccak-256 specified by the `lean_sphincs
    +    return leansphincs_verify(pk, msg + b"\x00" * 4, signature)
    +```
    +
    +A leanSPHINCS public key `pk` is its 18-byte `PK.seed` followed by its 18-byte `PK.root`, the root of its top tree. leanSPHINCS is the stateless hash-based signature scheme over Keccak-256 specified in `formal/Scheme/Sp
    @@ -1240 +1224 @@
    -The canonical signature hash therefore commits to the length of elided bytes, and the intrinsic cost prices them by length alone. Committing to the length alone is insufficient: if a proof contains bytes its verifier ig
    +The canonical signature hash therefore commits to the length of elided bytes, and the intrinsic cost prices them by length alone. Committing to the length alone is insufficient: if a proof contains bytes its verifier ig
    @@ -1262,5 +1246,5 @@
    -leanSPHINCS gives frame transactions a post-quantum scheme that the protocol validates itself. It is stateless: unlike a stateful hash-based scheme, its signer keeps no index whose reuse would break the key, so one key 
    -
    -The key of a `LEANSPHINCS_VERIFIER` claim is the public key itself rather than an address derived from it. The public key fills the 32-byte `key` exactly, where an address would reduce the binding between claim and key 
    ... 28 more diff lines
  eip-8483.md: +4 -0 lines
    @@ -536,0 +537,4 @@
    +### Block access list size
    +
    +A full dequeue adds up to 5,125 [EIP-7928](./eip-7928.md) block access list items for validators (4 + 5 × 1024 storage keys and one address) and 4,101 for builders (4 + 4 × 1024 and one address), for up to 9,226 items i
    +

## Pages
  ef-plan.txt: +61 -45 lines
    @@ -5 +5 @@
    -> Last updated: 10 Dec 2026
    +> Last updated: 11 Dec 2026
    @@ -15 +15 @@
    -- Last updated: 10 Dec 2026
    +- Last updated: 11 Dec 2026
    @@ -21 +20,0 @@
    -- **Timeline review:** A timeline review is planned for January 2027.
    @@ -27 +25,0 @@
    -- **PQ-CL Breakout #9** (11 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2339)
    @@ -30,0 +29 @@
    +- **EIPIP Meeting #133** (16 Dec 2026, 16:00 UTC). [Forkcast](https://forkcast.org/calls/), [Agenda](https://github.com/ethereum/pm/issues/2337)
    @@ -78 +77 @@
    -- Last updated: 10 Dec 2026
    +- Last updated: 11 Dec 2026
    @@ -288 +287 @@
    -- Plan around the H1 2027 target, with a timeline review planned for January 2027, not a fork date.
    +- Plan around the H1 2027 target, not a fork date.
    @@ -354 +353 @@
    -The target is H1 2027, and a timeline review is planned for January 2027. No fork has a date. Ethereum's long-dormant exposure is about 0.1% of supply (an EF estimate), against roughly 5% for Bitcoin.
    +The target is H1 2027. No fork has a date. Ethereum's long-dormant exposure is about 0.1% of supply (an EF estimate), against roughly 5% for Bitcoin.
    @@ -365 +364 @@
    -- Last updated: 10 Dec 2026
    +- Last updated: 11 Dec 2026
    @@ -371 +369,0 @@
    -- **Timeline review:** A timeline review is planned for January 2027.
    @@ -380 +378 @@
    -| I* | leanXMSS attestations, leanDA sampling, leanSPHINCS aggregation | All layers |
    +| Izar | leanXMSS attestations, leanDA sampling, leanSPHINCS aggregation | All layers |
    @@ -385,0 +384,2 @@
    +
    +First post-quantum consensus: **PQ Gasper** (aggregates the new signatures with leanVM, so every validator keeps attesting, and consensus waits on leanVM being ready) or **PQ Orbit** (does without leanVM, so it does not
    @@ -400,5 +400,5 @@
    -
    -#### I* upgrade · H1 2027 · Full PQAI
    -
    -- **Decoupled consensus** (Consensus, Cutover, Headliner): PQ decoupled consensus (PQ DC): the redesigned consensus that post-quantum attestations run on in the long term, named the leading candidate for I*. It is expec
    -- **leanXMSS attestations** (Consensus, Cutover): Validators attest with hash-based signatures. Under PQ Gasper (EIP-8530) they are aggregated with leanVM proofs in place of BLS aggregation; under PQ Orbit they are not 
    +- If PQ Orbit: **PQ Orbit: leanXMSS attestations, not aggregated** (Consensus, Target Q1 2027 · Hegotá or Izar, not chosen yet): Validators attest with hash-based leanXMSS signatures that are not aggregated, so this pat
    +
    ... 109 more diff lines
  hegota-devnet-0.md: +62 -26 lines
    @@ -8 +8 @@
    -:checkered_flag: **Scope.** Combines the rescoped **Heze** CL fork (EIP-8483, EIP-8015, EIP-8365; FOCIL removed from Heze specs) with the PQ-only **Bogota** EL subset: EIP-8141 Frame Transactions with unaggregated `lean
    +:checkered_flag: **Scope.** Combines the rescoped **Heze** CL fork (EIP-8483, EIP-8015, EIP-8365; FOCIL removed from Heze specs) with the PQ-only **Bogota** EL subset: EIP-8141 Frame Transactions with unaggregated `lean
    @@ -12 +12 @@
    -:boom: **Blocking dependencies:** **EIP-8483** is aligned across both layers on 144-bit single-tree `leanXMSS` from [leanVM `bindings-v0.23.0-beta.3`](https://github.com/leanEthereum/leanVM/releases/tag/bindings-v0.23.0
    +:boom: **Blocking dependencies:** **EIP-8483** is aligned across both layers on 144-bit single-tree `leanXMSS` from [leanVM `bindings-v0.23.0-beta.3`](https://github.com/leanEthereum/leanVM/releases/tag/bindings-v0.23.0
    @@ -19 +19 @@
    -| [EIP-8483](https://eips.ethereum.org/EIPS/eip-8483) [`spec@03b1c726`](https://github.com/ethereum/EIPs/blob/03b1c726/EIPS/eip-8483.md) | Post-Quantum Material Registration (validator `0x02` compounding-credential and 
    +| [EIP-8483](https://eips.ethereum.org/EIPS/eip-8483) [`spec@03b1c726`](https://github.com/ethereum/EIPs/blob/03b1c726/EIPS/eip-8483.md) | Post-Quantum Material Registration (validator `0x02` compounding-credential and 
    @@ -22,2 +22,2 @@
    -| [EIP-8141](https://eips.ethereum.org/EIPS/eip-8141) [`spec@d44d2fd4`](https://github.com/ethereum/EIPs/blob/d44d2fd4d748a6b5620529e377349d865e9fc7f0/EIPS/eip-8141.md) | Frame Transaction: unaggregated `leanSPHINCS` (`
    -| [EIP-7851](https://eips.ethereum.org/EIPS/eip-7851) [`spec@2531ce09`](https://github.com/ethereum/EIPs/blob/2531ce094ea203db1999382143aa12b081b524e1/EIPS/eip-7851.md) | Code-Controlled EOA Delegation (`SETSELFDELEGATE
    +| [EIP-8141](https://eips.ethereum.org/EIPS/eip-8141) [`spec@2a8d5a46`](https://github.com/ethereum/EIPs/blob/2a8d5a46622e01fe04eb602965c33fdd1cc6d57f/EIPS/eip-8141.md) | Frame Transaction: unaggregated `leanSPHINCS` pe
    +| [EIP-7851](https://eips.ethereum.org/EIPS/eip-7851) [`spec@3e077bf4`](https://github.com/ethereum/EIPs/blob/3e077bf4a72708a04cf0afeb98eabf66eeabe190/EIPS/eip-7851.md) | Code-Controlled EOA Delegation (`SETSELFDELEGATE
    @@ -30 +30 @@
    -Pins point to `ethereum/EIPs` HEAD on 2026-12-08 (EIP-8483 re-pinned on 2026-12-10 after `PR-12888` and `PR-12896`) and will be re-pinned once consensus and execution test releases are cut.
    +Pins match [`consensus-specs v1.7.0-beta.6`](https://github.com/ethereum/consensus-specs/releases/tag/v1.7.0-beta.6) and [`tests-hegota-devnet@v0.1.0`](https://github.com/ethereum/execution-specs/releases/tag/tests-hego
    @@ -39 +39 @@
    -- [x] `consensus-specs` [`v1.7.0-beta.6`](https://github.com/ethereum/consensus-specs/tree/v1.7.0-beta.6) tagged 2026-12-10 at [`dbc6c68e`](https://github.com/ethereum/consensus-specs/tree/dbc6c68e3607c217009fcec8ef56db
    +- [x] `consensus-specs` [`v1.7.0-beta.6`](https://github.com/ethereum/consensus-specs/releases/tag/v1.7.0-beta.6) published 2026-12-10 at [`dbc6c68e`](https://github.com/ethereum/consensus-specs/tree/dbc6c68e3607c217009
    @@ -42,2 +42,2 @@
    -- [ ] EELS test release for `hegota-devnet-0` (EIP-8141 `PROOF` frames + `EELS#4141` + [`eips/bogota/eip-7851`](https://github.com/ethereum/execution-specs/tree/eips/bogota/eip-7851) + EIP-8151 + EIP-8483 system contrac
    -- [ ] Hive test suite for `hegota-devnet-0` :hourglass:
    +- [x] [`tests-hegota-devnet@v0.1.0`](https://github.com/ethereum/execution-specs/releases/tag/tests-hegota-devnet%40v0.1.0) published 2026-12-11 at [`58942c65`](https://github.com/ethereum/execution-specs/tree/devnets/h
    +- [ ] Hive test suite for `hegota-devnet-0` ([hive-tests#159](https://github.com/ethpandaops/hive-tests/pull/159) merged; pending `v0.1.0` run) :hourglass:
    @@ -46,3 +46,2 @@
    -- **Lodestar (CL):** `ethpandaops/lodestar:hegota-devnet-0` available for early testing.
    -- **Prysm (CL):** Heze EIP-8483 implementation ready in review ([prysm#18028](https://github.com/OffchainLabs/prysm/pull/18028)).
    -- **Nimbus (CL):** Targeting Friday 2026-12-11 directly on trunk.
    +- **Published EL images (`ethpandaops/<client>:hegota-devnet-0`):** `geth`, `besu`, `nethermind`, `reth`, `erigon`, `ethrex`, `nimbus-eth1`.
    +- **Published CL images (`ethpandaops/<client>:hegota-devnet-0`):** `lodestar`, `nimbus-eth2`, `ethlambda`, `teku`, `prysm-beacon-chain`/`prysm-validator` (plus `silver` ready on `gattaca-com/silver@hegota-devnet-0`, im
    @@ -62 +61,4 @@
    -- [`eips/bogota/eip-7851`](https://github.com/ethereum/execution-specs/tree/eips/bogota/eip-7851) (`eec70724`, 2026-12-08): EIP-7851 `SETSELFDELEGATE` spec, framework (`0xA7` provisional, `9,500` gas), and tests ready
    +- [`eips/bogota/eip-7851`](https://github.com/ethereum/execution-specs/tree/eips/bogota/eip-7851) (`272840d7`, 2026-12-10): EIP-7851 `SETSELFDELEGATE` spec, framework (`0xA7` provisional), and tests, with the coverage f
    +- [EELS#4161 - EIP-7851 per EIPs PR-12853](https://github.com/ethereum/execution-specs/pull/4161) Merged :heavy_check_mark: (`SETSELFDELEGATE` indicator, access and write gas, EIP-8141 default-code set-delegate operatio
    +- [EELS#4167 - EIP-8141: price every encoded frame byte at the floor](https://github.com/ethereum/execution-specs/pull/4167) Merged :heavy_check_mark: (implements `4ac9c0fd`)
    +- [EELS#4175 - EIP-8141: leanSPHINCS per lean-sphincs and remove P-256 verifier](https://github.com/ethereum/execution-specs/pull/4175) Merged :heavy_check_mark: (implements `EIPs#12912`, `2a8d5a46`)
    @@ -65 +67 @@
    -- [EELS#4084 - Add EIP-8483 post-quantum material registration](https://github.com/ethereum/execution-specs/pull/4084) Open :exclamation: (`4463bdd`, 36B `leanXMSS`, validator `pq_data` 72B; bytecode identical to the EI
    +- [EELS#4084 - Add EIP-8483 post-quantum material registration](https://github.com/ethereum/execution-specs/pull/4084) Merged :heavy_check_mark: (`7feee2ce`, 36B `leanXMSS`, validator `pq_data` 72B; bytecode identical t
    ... 67 more diff lines
  forkcast-pqai.json: +62 -145 lines
    @@ -72 +72 @@
    -   "detail": "At PQ-EL Breakout #1, SETSELFDELEGATE (EIP-7851) replaced SETCODEFROM (EIP-8298) as the candidate, with no veto. Ratification for Hegotá is expected at ACDC #193 on 2026-12-10; EIP-7851 was declined for He
    +   "detail": "At PQ-EL Breakout #1, SETSELFDELEGATE (EIP-7851) replaced SETCODEFROM (EIP-8298) as the candidate, with no veto. EIP-7851 was declined for Hegotá in September, so including it means reverting that decision
    @@ -103 +103 @@
    -   "detail": "Still open. At ACDT #106 there was broad support for limiting the next devnets to what the post-quantum transition needs: on the execution side frames (EIP-8141), a migration mechanism (EIP-7851, which rep
    +   "detail": "Still open. At ACDT #106 there was broad support for limiting the next devnets to what the post-quantum transition needs: on the execution side frames (EIP-8141), a migration mechanism (EIP-7851, which rep
    @@ -160,0 +161,39 @@
    +    "label": "ACDC #193",
    +    "path": "acdc/193",
    +    "url": "/calls/acdc/193/"
    +   },
    +   "concerns": [
    +    "stakersNodes"
    +   ],
    +   "detail": "ACDC #193 went through the consensus-side EIPs. Scheduled for Hegotá: post-quantum material registration (EIP-8483, moved straight from proposed to scheduled), no new 0x00 validators (EIP-8365; deposits to
    +   "status": "open",
    +   "title": "Consensus-side Hegotá scope"
    +  },
    +  {
    +   "call": {
    +    "label": "ACDC #193",
    +    "path": "acdc/193",
    +    "url": "/calls/acdc/193/"
    +   },
    +   "concerns": [
    +    "stakersNodes"
    +   ],
    +   "detail": "At ACDC #193 PQ-Orbit, which grew out of the fast path proposed at PQ-CL #8, was presented as an alternative to post-quantum Gasper that removes the leanVM dependency. Without aggregation, block size caps 
    +   "status": "open",
    +   "title": "Which consensus design, and when it ships"
    +  },
    +  {
    +   "call": {
    +    "label": "PQ-CL #6",
    +    "path": "pqcl/006",
    +    "url": "/calls/pqcl/006/"
    +   },
    +   "concerns": [
    +    "stakersNodes"
    +   ],
    ... 185 more diff lines
  lean-sphincs-README.md: +9 -5 lines
    @@ -13,2 +13,2 @@
    -| Security         | 143-bit SUF-CMA in the random permutation model                        |
    -| Signature limits | 340,000 (standard users) / 32,610,000 (automated users)                |
    +| Security         | 143-bit SUF-CMA (single-user), classical random permutation model      |
    +| Signing limits   | 340,000 (standard) / 32,610,000 (automated) signing requests per key   |
    @@ -19,0 +20,4 @@
    +
    +A signing limit counts every signing request for the key of the forgery, including repeated requests and
    +requests that return no signature ([formal/SECURITYMODEL.md](formal/SECURITYMODEL.md)). The reference signer and
    +verifier do not enforce the limits.
    @@ -38,3 +42,3 @@
    -cd evm && forge test                           # EVM verifier tests (Foundry)
    -cd formal && lake exe cache get && lake build  # Lean 4 proofs, axioms, and statement checks
    -python3 scripts/check.py                       # generated files, gas.json, and formal/BUILT (needs pycryptodome)
    +(cd evm && forge test)                           # EVM verifier tests (Foundry)
    +(cd formal && lake exe cache get && lake build)  # Lean 4 proofs, axioms, and statement checks
    +python3 scripts/check.py                         # generated files, gas.json, and formal/BUILT (needs pycryptodome)

## Repos
  ethereum/lean-sphincs: 15 new commits
    a6d1db6 2026-12-12 ci: pin the elan installer to a commit (#96)
    892afdd 2026-12-12 ci: stop the Lean job after 45 minutes (#95)
    f074aa8 2026-12-12 formal: let lake check replay plainSeedRecoveryGame_rpm_le (#98)
    ed97c8c 2026-12-11 ci: run forge test, scripts/check.py, the Python tests and lake build (#93)
    e9adf0e 2026-12-11 docs: run each Verify command from the repository root (#92)
    a238c63 2026-12-11 Revert "docs: verify the Lean proofs with lake check (#82)" (#91)
    66e63c4 2026-12-11 docs: verify the Lean proofs with lake check (#82)
    79693e1 2026-12-11 evm: bound the Python signer's searches as Spec.lean does (nit) (#80)
    f3b25a4 2026-12-11 evm: test a valid call in other calldata encodings (#72)
    009e391 2026-12-11 docs: count signing limits in requests per key (nit) (#78)
    5790aba 2026-12-11 Add tighter multi-user theorems (#74)
    e03316d 2026-12-11 Add multi-user security (#66)
  yoavw/bunker_mode_account: no change (5a74bbe)
  ethereum/pq-chain-analysis: 30+ new commits
    2f7f073 2026-12-12 Merge pull request #2175 from ethereum/work/2166-desk-stamps
    ce07c20 2026-12-12 Merge pull request #1986 from skylenet/work/1981-site-data-title
    fc01c36 2026-12-12 Merge pull request #2220 from ethereum/work/1473-reader-68-b2
    473f980 2026-12-12 Merge pull request #2219 from skylenet/work/1356-batch-17
    4dab9ff 2026-12-12 Merge pull request #2218 from skylenet/work/1355-batch-49
    994f0be 2026-12-12 reader-68 (#1473): settle 9 rows, batch 2
    9fa8b95 2026-12-12 review: reader-63 batch 17 (2 cards, 1 removal, task #1356)
    260f175 2026-12-12 review: reader-62 batch 49 (1 card)
    5f5c569 2026-12-12 Merge pull request #2077 from skylenet/work/2046-confirm-ccip-ntt
    369cfdf 2026-12-12 Merge pull request #2217 from skylenet/work/1355-batch-48
    e02d531 2026-12-12 review: reader-62 batch 48 (1 card)
    57d3d3c 2026-12-12 Merge pull request #2216 from ethereum/work/1672-batch-6
  clawdbotatg/wedgie-pq: 7 new commits
    e40b3c7 2026-12-12 CLAUDE.md: the stage branch (Austin 12-12). Big changes go out through stage.wedgie.dev first; stage is never 
    0437b58 2026-12-10 slh.c: the signature check works its digits out with its own code (digits2), so the signer and its checks shar
    f35c57d 2026-12-10 Merge remote-tracking branch 'origin/master' into slhdsa
    1b7e191 2026-12-10 README: the SLH-DSA send's gas as measured.
    a4593e6 2026-12-10 Merge branch 'slhdsa-contracts' into slhdsa
    14576f7 2026-12-10 slh.c for SLH-DSA Safe Signer (wedgie-slhdsasafe), after the reviews of lsp.c (12-09, 12-10). begin works the 
    0f7120a 2026-12-10 The SLH-DSA both-keys Safe checked against the 12-10 audits: the contracts on chain are reused, no new bytes. 
  clawdbotatg/wedgie-pqsafe: 9 new commits
    4b9da4f 2026-12-12 CLAUDE.md: the stage branch (Austin 12-12). Big changes go out through stage.wedgie.dev first; stage is never 
    a469eb6 2026-12-11 PQ Safe Signer 21: no flashing while a batch is read. Version 20 drew 'Reading the transaction' for each call 
    6a33dfe 2026-12-11 PQ Safe Signer 20: a batch is read call by call (pq_pre). The page sends the data, then each call's own clear-
    dba0de2 2026-12-10 19: one hold again, on the last page. Versions 17 and 18 held every page with red on it (audit A7): a Uniswap 
    25df9ac 2026-12-10 18: Safe Signer 77's reader (wedgie-safe 73fdb89, data 5dff9803): a switch field with a visible rule is read. 
    c83732d 2026-12-10 17: every page with red on it is held, not only the last (audit 12-10, A7), and only two red lines are small, 
    579e0fa 2026-12-10 tools/test_copies.py: the copies this app carries match where they come from. The reader's names (it fails on 
    8f1e4bb 2026-12-10 16: a new owner that isn't this wedgie's is a red page, hold 6 seconds (audit 12-10, A1, the High one). The re
    111730a 2026-12-10 15: the key is started on the wedgie. With no key it says 'No key yet, press green'; green asks 'Make a new ke

## Watched EIP pull requests
  #12845 Update EIP-8141: Use SSZ with tree hashes: OPEN -> OPEN, updated 2026-12-12
  #12894 Update EIP-8081: PFI State Gas Refill on SELFDESTRUCT: OPEN draft -> OPEN draft, updated 2026-12-11
  #12892 Add EIP: State Gas Refill on SELFDESTRUCT: OPEN draft -> OPEN draft, updated 2026-12-11

## New EIP pull requests touching PQ
  #12921 OPEN 2026-12-12 Add EIP-7851 test vectors (atomic delegate + sweep)
  #12919 OPEN 2026-12-12 Update EIP-8141: price the default transaction like other types
  #12912 MERGED 2026-12-11 Update EIP-8141: follow the leanSPHINCS of ethereum/lean-sphincs
  #12911 OPEN 2026-12-11 Update EIP-8483: add consolidation target and sweep threshold fields
  #12910 MERGED 2026-12-11 Update EIP-8483: note block access list items added by the dequeue
  #12909 OPEN 2026-12-11 Update EIP-8141: name the zero scope APPROVE_SCOPE_NONE
  #12907 OPEN 2026-12-11 Update EIP-8141: approve only in VERIFY frames
  #12906 OPEN 2026-12-11 Update EIP-8483: charge a constant registration fee
  #12905 OPEN 2026-12-11 Update EIP-8141: drop the SETCODEFROM conditionals
  #12904 OPEN 2026-12-11 Add EIP: Post-Quantum Consensus Without Aggregation
  #12903 MERGED 2026-12-11 Update EIP-8425: move migration and seed recovery from EIP-8298 to EIP-7851
  #12902 OPEN 2026-12-10 Add EIP: ML-DSA-44 Protocol Verifier

## Call agendas (ethereum/pm)
  #2346 2026-12-12 All Core Devs - Consensus (ACDC) #194, December 24, 2026
  #2344 2026-12-11 PQ-CL Breakout #10, December 15, 2026

## Research forums
  ethresear.ch/t/26409 2026-12-12 E-SHRINCS: Ephemeral-Key Post-Quantum Accounts for Ethereum
  ethereum-magicians.org/t/30733 2026-12-11 PQ-CL Breakout #10, December 15, 2026
  ethereum-magicians.org/t/30740 2026-12-12 E-SHRINCS: Ephemeral-Key Post-Quantum Accounts for Ethereum

## Not covered by this script
  X posts (needs Austin's browser), Austin's recorded calls (scribe), company blogs.

Saved as the new baseline.
