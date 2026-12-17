# What's new, 2026-12-17 16:20 UTC
Last saved look: 2026-12-14 16:38 UTC

## Core dev calls
  33 calls since 2026-11-12; 0 new files

## Hegotá board (Forkcast)
  no change

## EIP texts
  eip-8141.md: +129 -134 lines
    @@ -171,0 +172 @@
    +        claim_length(frame.data)  # validate before hashing
    @@ -173 +173,0 @@
    -        assert len(frame.data) >= 64 and frame.data[0:32] != bytes(32)
    @@ -206,14 +206,24 @@
    -data = key (32 bytes) || msg (32 bytes) || proof
    -```
    -
    -`key` is not zero, and an address is left-padded to 32 bytes. A zero `msg` stands for the canonical signature hash `compute_sig_hash(tx)`, since the encoded `msg` is itself covered by the hash. The `proof` is the rest o
    -
    -```python
    -def resolve_claim(frame, sig_hash):
    -    key, msg, proof = frame.data[0:32], frame.data[32:64], frame.data[64:]
    -    if msg == bytes(32):
    -        msg = sig_hash
    -    return key, msg, proof
    -```
    -
    -The verifier is either a [protocol verifier](#protocol-verifiers) or a contract. A proof frame evaluates a protocol verifier as specified by the EIP that defines it, and calls a contract verifier in the [pure context](#
    +claim = k (1 byte) || m (1 byte) || key (k bytes) || msg (m bytes)
    +data  = claim || proof
    +```
    +
    +`k` and `m` are unsigned lengths from 32 to 64 bytes inclusive. The key cannot be all zero bytes. An address is left-padded to 32 bytes. A `msg` of exactly 32 or 40 zero bytes stands for the [signature hash](#signature-
    +
    +```python
    +def claim_length(data):
    +    assert len(data) >= 2
    +    k, m = data[:2]
    +    assert 32 <= k <= 64 and 32 <= m <= 64
    +    assert len(data) >= 2 + k + m and any(data[2:2+k])
    +    return 2 + k + m
    +
    +def resolve_claim(data, sig_hash_40):
    +    end = claim_length(data)
    +    start = 2 + data[0]
    +    m = data[1]
    +    if m in (32, 40) and data[start:end] == bytes(m):
    +        return data[:start] + sig_hash_40[:m]
    +    return data[:end]
    +```
    +
    +The verifier is either a [protocol verifier](#protocol-verifiers) or a contract. A proof frame evaluates a protocol verifier as specified by the EIP that defines it, and calls a contract verifier in the [pure context](#
    @@ -225 +235 @@
    -A contract verifier executes in a **pure context**, in which it computes a function of its input, `key || msg || proof`, and its gas limit, using only its own code and the active precompiles. The pure context adds the f
    +A contract verifier executes in a **pure context**, in which it computes a function of its calldata and gas limit, using only its own code and the active precompiles. The pure context adds the following restrictions to 
    @@ -231 +241 @@
    -A verifier whose code is an [EIP-7702](./eip-7702.md) delegation indicator results in an exceptional halt, since that code can change. So does a verifier that is an active precompile: existing precompiles do not take `k
    +A verifier whose code is an [EIP-7702](./eip-7702.md) delegation indicator results in an exceptional halt, since that code can change. So does a verifier that is an active precompile: existing precompiles do not impleme
    @@ -247 +257 @@
    -A client evaluates each protocol verifier this EIP defines natively, without executing EVM code. It takes the input `key (32 bytes) || msg (32 bytes) || proof`, and the claim holds if `proof` is a valid signature of `ms
    +A client evaluates each protocol verifier this EIP defines natively, without executing EVM code. Both require a 32-byte `msg`. If the frame's remaining execution gas is less than the cost below, the claim fails without 
    @@ -252,3 +262,3 @@
    -| `LEANSPHINCS_VERIFIER` | public key hash    | `pk (36 bytes) || signature (5646 bytes)`    | 21200    |
    -
    -A key that is an address is left-padded to 32 bytes. The hash of a leanSPHINCS public key is `keccak256(pk)`. Each function below returns whether its signature is valid.
    +| `LEANSPHINCS_VERIFIER` | public key (36 bytes) | `signature (5646 bytes)`                  | 21200    |
    +
    +A key that is an address is left-padded to 32 bytes. Each function below returns whether its signature is valid.
    @@ -258 +268 @@
    ... 258 more diff lines
  eip-8151.md: +14 -10 lines
    @@ -32,2 +32,2 @@
    -1. Consume `3000` gas. If the gas is insufficient, halt for out of gas.
    -2. Perform ECDSA public key recovery from the input `(hash, v, r, s)` as currently specified. If recovery fails, return empty output.
    +1. Consume `2800` gas. If the gas is insufficient, halt for out of gas.
    +2. Perform ECDSA public key recovery from the input `(hash, v, r, s)` as currently specified. If recovery fails, return empty output. This includes an input that is rejected before recovery, because `v` is malformed or 
    @@ -74,3 +74,3 @@
    -When ECDSA recovery fails, no state access is performed and no fee is added to the base `3000` gas.
    -
    -When ECDSA recovery succeeds, the code-check cost is [EIP-8038](./eip-8038.md) `COLD_ACCOUNT_ACCESS` (`3000` gas) or `WARM_ACCESS` (`100` gas), plus one `WARM_ACCESS` (`100` gas) for the code query. That is `3100` gas c
    +When ECDSA recovery fails, no state access is performed and no fee is added to the base `2800` gas.
    +
    +When ECDSA recovery succeeds, the code-check cost is [EIP-8038](./eip-8038.md) `COLD_ACCOUNT_ACCESS` (`3000` gas) or `WARM_ACCESS` (`100` gas), plus one `WARM_ACCESS` (`100` gas) for the code query. That is `3100` gas c
    @@ -134 +134,3 @@
    -The base `3000` gas is charged once, before recovery. A failed recovery stops there.
    +The base cost of `ecRecover` is lowered from `3000` to `3000 - 2 * WARM_ACCESS = 2800` gas, which is charged before recovery. A failed recovery stops there. Only the charge of the precompile changes. The signature recov
    +
    +The lower base stays far above the measured cost of recovery: [EIP-7904](./eip-7904.md) measures `ecRecover` at `841` gas at a 100 Mgas/s throughput target, so `2800` gas keeps a wide margin, and a later repricing can g
    @@ -158,3 +160,5 @@
    -For addresses whose raw code is neither empty nor exactly an EIP-7702 delegation indicator, `ecRecover` now returns empty output where it previously returned the recovered address, unless the account vouches for the inp
    -
    -On every successful ECDSA recovery, the precompile charges `3100` gas for a cold address or `200` gas for a warm address on top of the base `3000`, for totals of `6100` and `3200`. Transactions that invoke `ecRecover` n
    +For addresses whose raw code is neither empty nor exactly an EIP-7702 delegation indicator, `ecRecover` now returns empty output where it previously returned the recovered address, unless the account vouches for the inp
    +
    +On every successful ECDSA recovery, the precompile charges `3100` gas for a cold address or `200` gas for a warm address on top of the base `2800`, for totals of `5900` cold and `3000` warm. Transactions that invoke `ec
    +
    +A transaction that calls contracts that hard-code the gas sent to `ecRecover` can avoid the out-of-gas error by warming the expected signers in advance. Add the expected signers to an [EIP-2930](./eip-2930.md) access li
    @@ -167 +171 @@
    -BASE_GAS = 3000
    +BASE_GAS = 2800
  eip-8365.md: +10 -8 lines
    @@ -11 +11 @@
    -requires: 6110, 7251, 7732
    +requires: 6110, 7251
    @@ -64,3 +64 @@
    -Rejected deposits receive the same treatment as deposits with invalid signatures. They are silently skipped, and the deposited ETH is not recoverable. Top-ups to existing validators, including `0x00` validators, are pro
    -
    -Where builder credential routing applies (`0x03`, [EIP-7732](./eip-7732.md)), the `0x00` check precedes it.
    +Rejected deposits are silently skipped, and the deposited ETH is not recoverable. A skipped deposit is still removed from the pending deposit queue, and it still counts toward the churn limit and the per-epoch deposit l
    @@ -76 +74 @@
    -The consensus layer has no mechanism to refund a rejected deposit. Therefore, an `0x00` deposit that would create a validator is skipped, and its ETH remains in the deposit contract. Silently skipping a deposit while th
    +The consensus layer has no mechanism to refund a rejected deposit. Therefore, a `0x00` deposit that would create a validator is skipped, and its ETH remains in the deposit contract. Unlike a deposit with an invalid sign
    @@ -80 +78 @@
    -This EIP introduces backward-incompatible changes to consensus-layer state transition and must be scheduled with a hard fork. No execution-layer changes are required. Existing deposit tooling is unaffected unless it att
    +This EIP introduces backward-incompatible changes to consensus-layer state transition and must be scheduled with a hard fork. No execution-layer changes are required. Deposit tooling is unaffected unless it creates new 
    @@ -91 +89 @@
    -- A valid `0x03` deposit follows the builder-routing rules in [EIP-7732](./eip-7732.md).
    +- A skipped `0x00` pending deposit still counts toward the churn limit.
    @@ -101 +99,5 @@
    -A third party cannot use the guard to burn someone else's funds. Constructing a deposit that creates a `0x00` validator requires a valid proof-of-possession signature over the `0x00` credentials from the depositing key,
    +A third party cannot use the guard to burn someone else's funds. Constructing a deposit that creates a `0x00` validator requires a valid proof-of-possession signature over the `0x00` credentials from the depositing key,
    +
    +### Validator indices at the fork boundary
    +
    +The guard changes how a pending deposit is applied, so the outcome of a `0x00` deposit that is finalized but still pending at activation depends on when it is applied. On one branch it can be applied in the last epoch b
  eip-8483.md: +143 -68 lines
    @@ -16 +16 @@
    -This EIP adds an [EIP-7685](./eip-7685.md) request type and a predeploy contract with which the execution address in a validator's withdrawal credentials can commit 72 bytes of post-quantum (PQ) material for that valida
    +This EIP adds an [EIP-7685](./eip-7685.md) request type and a predeploy contract with which the execution address in a validator's withdrawal credentials can commit 80 bytes of post-quantum (PQ) material for that valida
    @@ -83 +83,2 @@
    -3. `pq_data`: `Bytes72`
    +3. `pq_data`: `Bytes80`
    +4. `sweep_threshold`: `Bytes2`
    @@ -92 +93,6 @@
    -Each record is 140 bytes (`source_address ++ validator_pubkey ++ pq_data`), and `request_data` is the concatenation of all dequeued records in queue order.
    +Each record is 150 bytes (`source_address ++ validator_pubkey ++ pq_data ++ sweep_threshold`), and `request_data` is the concatenation of all dequeued records in queue order.
    +
    +A request is either a registration or a consolidation:
    +
    +* In a registration, the first 32 bytes of `pq_data` are not all zero. The request registers `pq_data` and `sweep_threshold` for the validator with `validator_pubkey`.
    +* In a consolidation, the first 32 bytes of `pq_data` are zero, and its last 48 bytes are the BLS public key of a target. The request asks for the validator with `validator_pubkey` to be consolidated into that target at
    @@ -96,5 +102,6 @@
    -The contract has the same queue design as the [EIP-7251](./eip-7251.md) consolidation request contract, with one more storage slot per queued request to hold the larger record. It accepts registrations before the fork t
    -
    -1. Add PQ registration request: a call from any address other than `SYSTEM_ADDRESS` with exactly `2014` bytes of calldata.
    -2. Fee getter: a call from any address other than `SYSTEM_ADDRESS` with empty calldata returns the current fee.
    -3. System process: a call from `SYSTEM_ADDRESS` dequeues the PQ registration requests for the current block.
    +The contract has the same queue design as the [EIP-7251](./eip-7251.md) consolidation request contract, with one more storage slot per queued request to hold the larger record. It accepts registrations before the fork t
    +
    +1. Add registration: a call from any address other than `SYSTEM_ADDRESS` with exactly `2394` bytes of calldata.
    +2. Add consolidation: a call from any address other than `SYSTEM_ADDRESS` with exactly `128` bytes of calldata.
    +3. Fee getter: a call from any address other than `SYSTEM_ADDRESS` with empty calldata returns the current fee.
    +4. System process: a call from `SYSTEM_ADDRESS` dequeues the PQ registration requests for the current block.
    @@ -104 +111 @@
    -The `2014` byte input of a PQ registration request is:
    +The `2394` byte input of a registration is:
    @@ -109,6 +116,17 @@
    -| `48:120` | `pq_data` | 72 bytes of post-quantum material |
    -| `120:2014` | `signature` | 1894-byte leanXMSS proof of possession |
    -
    -A request whose proof of possession does not verify MUST revert.
    -
    -The contract records `msg.sender` as `source_address`. It does not check that the BLS public key belongs to a validator or that `msg.sender` controls it.
    +| `48:128` | `pq_data` | 80 bytes of post-quantum material, starting with the 40-byte leanXMSS public key |
    +| `128:130` | `sweep_threshold` | Custom sweep threshold in ETH, little-endian as in [EIP-8148](./eip-8148.md) |
    +| `130:2394` | `signature` | 2264-byte leanXMSS proof of possession |
    +
    +A registration MUST revert if its proof of possession does not verify, or if its `pq_data` starts with 32 zero bytes, which mark a consolidation.
    +
    +The `128` byte input of a consolidation is:
    +
    +| Bytes | Field | Description |
    +| - | - | - |
    +| `0:48` | `validator_pubkey` | 48-byte BLS public key of the validator |
    +| `48:80` | `pq_data[0:32]` | 32 zero bytes, which mark the request as a consolidation |
    +| `80:128` | `pq_data[32:80]` | 48-byte BLS public key of the validator to consolidate into |
    +
    +A consolidation has the layout of a registration without its last two fields. It sends no PQ material, so the first 32 bytes of `pq_data` are zero and its other 48 bytes hold the target. A consolidation MUST revert if t
    +
    +The contract records `msg.sender` as `source_address`. It does not check that either BLS public key belongs to a validator, that the target of a consolidation is another validator, or that `msg.sender` controls the vali
    @@ -118 +136 @@
    -If the call data input to the contract is exactly `2014` bytes, perform the following:
    +If the call data input to the contract is exactly `2394` bytes, perform the following:
    @@ -121,7 +139,15 @@
    -2. Ensure the trailing signature is a valid leanXMSS proof of possession, as defined below
    -3. Insert a PQ registration request into the queue for the source address, validator public key and PQ data. The signature is not stored
    ... 198 more diff lines

## Pages
  ef-plan.txt: +915 -243 lines
    @@ -5 +5 @@
    -> Last updated: 13 Dec 2026
    +> Last updated: 16 Dec 2026
    @@ -12 +12 @@
    -> AI and quantum computing are changing the security assumptions of the digital world, from banks to browsers. Ethereum will be ready.
    +> AI and quantum computing are changing the security assumptions of the digital world, from banks to browsers. Most ETH holders don't need to do anything today.
    @@ -15 +15 @@
    -- Last updated: 13 Dec 2026
    +- Last updated: 16 Dec 2026
    @@ -21,11 +20,0 @@
    -
    -### Upcoming public calls
    -
    -Ethereum has always been built in the open. The calls where its upgrades are debated and decided are public, and anyone can listen in, read the agenda and contribute.
    -
    -- **All Core Devs: Testing (ACDT) #107** (14 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/acdt/), [Agenda](https://github.com/ethereum/pm/issues/2342)
    -- **RPC Standards #40** (14 Dec 2026, 16:00 UTC). [Forkcast](https://forkcast.org/calls/rpc/), [Agenda](https://github.com/ethereum/pm/issues/2347)
    -- **PQ-CL Breakout #10** (15 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2344)
    -- **PQAI Community Call: App and Wallet Impact** (15 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/), [Agenda](https://github.com/ethereum/pm/issues/2343)
    -
    -Call schedule: https://forkcast.org/calls/. All events: https://pq.ethereum.org/events/
    @@ -58,3 +47,14 @@
    -- 13 Dec 2026, Research: [leanVM updates its proof protocol](https://pq.ethereum.org/updates/#rec-31)
    -- 13 Dec 2026, Research: [Key registration draft revises fees and proofs](https://pq.ethereum.org/updates/#rec-30)
    -- 12 Dec 2026, Research: [PQ Orbit revises its fork transition](https://pq.ethereum.org/updates/#rec-29)
    +- 16 Dec 2026, Research: [Four clients finalize in local PQ Orbit tests](https://pq.ethereum.org/updates/#rec-50)
    +- 16 Dec 2026, Research: [Two signature-related proposals are published](https://pq.ethereum.org/updates/#rec-48)
    +- 16 Dec 2026, Research: [Registration draft adopts the shared 80-byte request field](https://pq.ethereum.org/updates/#rec-47)
    +
    +### Upcoming public calls
    +
    +Ethereum has always been built in the open. The calls where its upgrades are debated and decided are public, and anyone can listen in, read the agenda and contribute.
    +
    +- **All Core Devs: Execution (ACDE) #251** (17 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/acde/), [Agenda](https://github.com/ethereum/pm/issues/2336)
    +- **PQ-CL Breakout #11** (18 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2351)
    +- **All Core Devs: Testing (ACDT) #108** (21 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/acdt/), [Agenda](https://github.com/ethereum/pm/issues/2348)
    +- **All Core Devs: Consensus (ACDC) #194** (22 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/acdc/), [Agenda](https://github.com/ethereum/pm/issues/2346)
    +
    +Call schedule: https://forkcast.org/calls/. All events: https://pq.ethereum.org/events/
    @@ -77 +77 @@
    ... 1203 more diff lines
  hegota-devnet-0.md: no change
  forkcast-pqai.json: +1 -1 lines
    @@ -306 +306 @@
    - "lastUpdated": "2026-12-10",
    + "lastUpdated": "2026-12-11",
  lean-sphincs-README.md: +9 -8 lines
    @@ -18,2 +18,2 @@
    -| EVM execution    | ≤ 91,330 gas on Cancun (warm call, any input; 900 Keccak-256 calls)    |
    -| EVM calldata     | 461,720 gas floor (after Glamsterdam; absorbs execution)               |
    +| EVM execution    | ~80.9k gas on Prague (warm call, 80,827–80,905 measured; 900 Keccak-256 calls) |
    +| EVM calldata     | 469,912 gas floor (after Glamsterdam; absorbs execution)               |
    @@ -25 +25 @@
    -A cold call from another contract adds 2,500 gas on Cancun. On Glamsterdam,
    +A cold call from another contract adds 2,500 gas on Prague. On Glamsterdam,
    @@ -39,3 +39,4 @@
    -reference implementations. The verifier is generated by [evm/gen.py](evm/gen.py)
    -from [scripts/scheme.py](scripts/scheme.py), and [scripts/check.py](scripts/check.py)
    -checks that the generated files stay consistent.
    +reference implementations. The standalone Geas verifier ([evm/asm/main.eas](evm/asm/main.eas))
    +is assembled with pinned `geas v0.3.3` via [evm/Makefile](evm/Makefile) into [evm/bytecode/](evm/bytecode/),
    +with typed Solidity wrappers in [evm/src/](evm/src/) and Foundry tests in [evm/test/](evm/test/).
    +[scripts/check.py](scripts/check.py) checks that the bytecode, wrapper, and Lean statement checks stay consistent.
    @@ -46 +47 @@
    -(cd evm && forge test)                           # EVM verifier tests (Foundry)
    +(cd evm && make test)                            # check Geas assembly/bytecode and run Foundry tests
    @@ -48 +49 @@
    -python3 scripts/check.py                         # generated files, gas.json, and formal/BUILT (needs pycryptodome)
    +python3 scripts/check.py                         # bytecode, wrapper, and formal/BUILT

## Repos
  ethereum/lean-sphincs: 10 new commits
    d06a1ad 2026-12-17 Quantum random permutation model and SUF-CMA security (single- and multi-user) (#113)
    743ec11 2026-12-17 docs: say why notions are stated relative to π and where its choice is made (#124) (#126)
    8aa38aa 2026-12-17 Docs: describe the games in `Model/` in full sentences, and their seed as sampled (#121)
    7776b32 2026-12-17 docs: modeling guidelines for security statements (#112)
    99e1585 2026-12-17 evm: replace Solidity verifier with standalone Geas assembly (#120)
    80d234e 2026-12-16 Model: name the components of game results instead of out.2.1 (#122)
    127faea 2026-12-16 Move budget constraints into probability in correctness and cost models (#116)
    8a409a9 2026-12-16 Docs: name external dependencies, the model, and a proof device (#115)
    27c690a 2026-12-14 Revise signing request limits in audit-scope.md
    34833cf 2026-12-14 Improve the multi-user security docs and statements (rebased) (#110)
  yoavw/bunker_mode_account: no change (5a74bbe)
  ethereum/pq-chain-analysis: 30+ new commits
    87bd582 2026-12-17 Merge pull request #3373 from skylenet/work/2409-batch-16
    7083085 2026-12-17 Merge pull request #3371 from skylenet/work/3219-batch-6
    4c45f0a 2026-12-17 Merge pull request #3377 from ethereum/caspar/caspar-3359-3323
    c2b68e4 2026-12-17 Merge pull request #3367 from skylenet/work/3292-batch-3
    a598dbd 2026-12-17 Merge pull request #3370 from skylenet/work/3293-batch-5
    34ab213 2026-12-17 Back the team names on the RTFKT linker and YieldNest withdrawer candidates (#3323)
    2e5b41c 2026-12-17 findings: confirm two Safe module paths of #3333, LOW (#3359)
    55030ca 2026-12-17 Merge pull request #3363 from ethereum/work/3290-batch-1
    4e8b7bd 2026-12-17 review: reader-88 queue files before sync
    72467de 2026-12-17 Merge remote-tracking branch 'upstream/main' into work/2409-batch-15
    f4ce3b4 2026-12-17 review: reader-88 queue files before sync
    2f2f149 2026-12-17 Merge pull request #3365 from ethereum/work/3280-batch-2
  rahul-kothari/pq-frames: first look, head 57163f2
  unattended-backpack/aseity: first look, head 4565d90
  clawdbotatg/wedgie-pq: no change (e40b3c7)
  clawdbotatg/wedgie-pqsafe: no change (4b9da4f)

## Watched EIP pull requests
  #12845 Update EIP-8141: Use SSZ with tree hashes: OPEN -> OPEN, updated 2026-12-17
  #12854 Update EIP-8151: lower gas to fix possible hardcoded gas: OPEN draft -> MERGED, updated 2026-12-15

## New EIP pull requests touching PQ
  #12962 OPEN 2026-12-17 Update EIP-8483: use standalone leanXMSS verifier and update bytecodes
  #12960 OPEN 2026-12-17 Update EIP-8151: add informative wallet and application migration note
  #12959 OPEN 2026-12-17 Update EIP-8151: clarify migrated account code in motivation
  #12958 OPEN 2026-12-17 Update EIP-8141: Drop the signature hash from TXPARAM
  #12955 OPEN 2026-12-17 Add EIP: P-384 and P-521 verifiers for proof frames
  #12954 OPEN 2026-12-17 Update EIP-8141: Take the signing hash with SHAKE256
  #12953 OPEN 2026-12-17 Add EIP: State Conditions for Frame Transactions
  #12952 OPEN 2026-12-17 Add EIP: eth/XX - Relay Frame Validity Conditions
  #12951 OPEN 2026-12-17 Update EIP-8141: document replay through an address collision
  #12949 OPEN 2026-12-16 Update EIP-8151: Use a `VOUCH` precompile instead of TSTORE
  #12947 OPEN 2026-12-16 Update EIP-7851: allow SETSELFDELEGATE in initcode
  #12946 OPEN 2026-12-16 Update EIP-8141: ban SELFDESTRUCT in frame transactions
  #12945 OPEN 2026-12-16 Add EIP: SLH-DSA protocol verifiers for proof frames
  #12938 OPEN 2026-12-16 Update EIP-8141: Add default code flag and plain set-delegate
  #12934 MERGED 2026-12-15 Update EIP-8337: Lean proof that reference algorithm is sound and complete
  #12933 OPEN 2026-12-15 Update EIP-8558: match the pq-orbit consensus spec
  #12932 OPEN 2026-12-15 Update EIP-8141: Verify 40-byte leanSPHINCS messages without padding
  #12931 MERGED 2026-12-15 Update EIP-8141: Extend the canonical signing hash to 40 bytes
  #12930 OPEN 2026-12-15 Update EIP-8141: Allow variable-length keys and messages in proof frames
  #12927 MERGED 2026-12-14 Update EIP-8483: 80-byte PQ data and consolidations without PQ material

## Call agendas (ethereum/pm)
  #2351 2026-12-15 PQ-CL Breakout #11, December 18, 2026
  #2350 2026-12-15 EIP Editing Office Hour (EIP + ERC ) Meeting #122, December 15, 2026
  #2349 2026-12-15 <call name> <call #>, <call date>
  #2348 2026-12-14 All Core Devs - Testing (ACDT) #108, December 21, 2026

## Research forums
  NEW https://ethresear.ch/t/26431 2026-12-14 Batch-verifying 128 FIPS 205 SLH-DSA signatures in one STARK proof on Ethereum mainnet (38.3k gas/sig)
  NEW https://ethresear.ch/t/26439 2026-12-15 Who authorized the key that signed this transaction?
  NEW https://ethresear.ch/t/26443 2026-12-15 What should native SLH-DSA verification cost? Timings on three CPUs and hash counts for all twelve FIPS 205 pa
  NEW https://ethresear.ch/t/26444 2026-12-15 Verifying leanVM's Rust Verifier in Verus (Z3/SMT)
  NEW https://ethresear.ch/t/26451 2026-12-16 160-Bit leanSPHINCS Parameter Cliffs: 17 vs. 18 FORS Trees, 16+6+6 Hypertrees, and the 5x Calldata-Floor Overh
  NEW https://ethresear.ch/t/26462 2026-12-17 The GF(2^192) 160-Bit Soundness Wall in leanVM and leanPCS (MULFIELD)
  3 new replies: https://ethresear.ch/t/26324 Quantum Recoverability, Formally Verified in Lean
  1 new replies: https://ethresear.ch/t/26345 State of stealth payment readiness across 22 Ethereum wallets
  1 new replies: https://ethresear.ch/t/26386 Identifying nodes with post-quantum keys
  1 new replies: https://ethresear.ch/t/26391 Distributed validator middlewares and post-quantum signatures
  NEW https://ethereum-magicians.org/t/30787 2026-12-15 Relayed token signatures after migration to post-quantum accounts: results from hegota-devnet-0
  NEW https://ethereum-magicians.org/t/30788 2026-12-15 ERC: Relayable Vouches for Restricted ecRecover
  NEW https://ethereum-magicians.org/t/30789 2026-12-15 EIP Editing Office Hour (EIP + ERC ) Meeting #122, December 15, 2026
  NEW https://ethereum-magicians.org/t/30792 2026-12-15 PQ Stealth Key Derivation: m/5564/schemeId/role/index (draft ERC)
  NEW https://ethereum-magicians.org/t/30793 2026-12-15 PQ-CL Breakout #11, December 18, 2026
  NEW https://ethereum-magicians.org/t/30795 2026-12-16 P2P networking #13 December 16, 2026
  NEW https://ethereum-magicians.org/t/30803 2026-12-16 PQ Stealth Account Bootstrap: spend a stealth address with one frame transaction (draft ERC)
  8 new replies: https://ethereum-magicians.org/t/30375 ERC-8499: Hash-Based Key Derivation from BIP-39
  7 new replies: https://ethereum-magicians.org/t/30718 The fastest path to pqai consensus: pq-orbit
  7 new replies: https://ethereum-magicians.org/t/30740 E-SHRINCS: Ephemeral-Key Post-Quantum Accounts for Ethereum
  7 new replies: https://ethereum-magicians.org/t/30775 Why 160 bits should be Ethereum's long-term security level
  3 new replies: https://ethereum-magicians.org/t/30776 Notes on comparison between leanSPHINCS vs Bonsai vs SHRINCS
  1 new replies: https://ethereum-magicians.org/t/30778 EIP-8559: leanXMSS Signing Protection Interchange

## Not covered by this script
  X posts (needs Austin's browser), Austin's recorded calls (scribe), company blogs.

Saved as the new baseline.
