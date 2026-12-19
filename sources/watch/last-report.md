# What's new, 2026-12-19 19:23 UTC
Last saved look: 2026-12-17 16:20 UTC

## Core dev calls
  34 calls since 2026-11-14; 0 new files

## Hegotá board (Forkcast)
  Hegota 1930: Proposed (acde/250, 2026-12-03) -> Declined (acde/251, 2026-12-17)
  Hegota 3298: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 4758: Considered (acde/247, 2026-10-08) -> Proposed (acde/251, 2026-12-17)
  Hegota 5920: Considered (acde/247, 2026-10-08) -> Declined (acde/251, 2026-12-17)
  Hegota 7668: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 7709: Considered (acde/247, 2026-10-08) -> Declined (acde/251, 2026-12-17)
  Hegota 7851: Declined (acde/245, 2026-09-10) -> Scheduled (acde/251, 2026-12-17)
  Hegota 7906: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 7907: Proposed (acde/247, 2026-10-08) -> Declined (acde/251, 2026-12-17)
  Hegota 7979: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 8077: Considered (acde/247, 2026-10-08) -> Declined (acde/251, 2026-12-17)
  Hegota 8116: Considered (acde/247, 2026-10-08) -> Proposed (acde/251, 2026-12-17)
  Hegota 8131: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 8148: Considered (acdc/190, 2026-10-29) -> Declined (acde/251, 2026-12-17)
  Hegota 8151: Considered (acde/247, 2026-10-08) -> Scheduled (acde/251, 2026-12-17)
  Hegota 8163: Considered (acde/246, 2026-09-24) -> Scheduled (acde/251, 2026-12-17)
  Hegota 8173: new -> Declined (acde/251, 2026-12-17)
  Hegota 8250: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 8253: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 8272: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 8279: Considered (acde/246, 2026-09-24) -> Declined (acde/251, 2026-12-17)
  Hegota 8298: Considered (acde/247, 2026-10-08) -> Declined (acde/251, 2026-12-17)
  Hegota 8360: Considered (acde/247, 2026-10-08) -> Declined (acde/251, 2026-12-17)
  Hegota 8368: Proposed (acde/243, 2026-08-13) -> Declined (acde/251, 2026-12-17)
  Hegota 8372: Proposed (acde/243, 2026-08-13) -> Declined (acde/251, 2026-12-17)
  Hegota 8455: Proposed (acde/250, 2026-12-03) -> Declined (acde/251, 2026-12-17)
  Hegota 8456: Proposed (acde/250, 2026-12-03) -> Declined (acde/251, 2026-12-17)
  Hegota 8555: new -> Declined (acde/251, 2026-12-17)
  Hegota 8562: new -> Proposed (acde/251, 2026-12-17)

## EIP texts
  eip-7851.md: +22 -10 lines
    @@ -63 +63 @@
    -- `code` is not a 23-byte delegation indicator starting with `0xef0100` or `0xef0101` (including regular deployed contracts, empty accounts, and accounts under construction).
    +- `code` is not a 23-byte delegation indicator starting with `0xef0100` or `0xef0101` (including regular deployed contracts and empty accounts), unless `authority` is being created.
    @@ -66 +66,3 @@
    -Otherwise, let `indicator` be `0xef0101 || delegate_address`. If `indicator` differs from the pending delegation indicator of `authority`, or from `code` if none is pending, charge `SETSELFDELEGATE_WRITE_GAS`. Record `i
    +An account is being created from the start of its initcode, run by a `CREATE`, `CREATE2`, or contract-creation transaction, until that creation completes. Its code is then empty, so only its initcode frame and the frame
    +
    +If the instruction does not halt, let `indicator` be `0xef0101 || delegate_address`. If `authority` is not being created, and `indicator` differs from the pending delegation indicator of `authority`, or from `code` if n
    @@ -70 +72 @@
    -Pending delegation indicators are written when a top-level frame ends without reverting and without an exceptional halt: `code(authority)` of every account for which an indicator is pending is set to that indicator, and
    +Pending delegation indicators are written when a top-level frame ends without reverting and without an exceptional halt: `code(authority)` of every account for which an indicator is pending is set to that indicator, and
    @@ -72 +74 @@
    -Until the write, `code(authority)` is unchanged for every observer. `EXTCODESIZE`, `EXTCODEHASH`, and `EXTCODECOPY` of `authority` observe the indicator the account still holds, without following it. Calls that target `
    +Until the write, `code(authority)` is unchanged for every observer. `EXTCODESIZE`, `EXTCODEHASH`, and `EXTCODECOPY` of `authority` observe the indicator the account still holds, without following it. Calls that target `
    @@ -76,0 +79,2 @@
    +
    +When the initcode of an account completes successfully and a delegation indicator is pending for that account, the creation does not deposit the returned data. If the returned data is empty, the creation deposits the pe
    @@ -92 +96,3 @@
    -For [ERC-7562](./eip-7562.md) user-operation validation and [EIP-8141](./eip-8141.md) frame-transaction validation-prefix execution, `SETSELFDELEGATE` should be banned, as `SELFDESTRUCT` is. Because an account with `0xe
    +A node that admits a transaction to its public mempool first simulates the part of it that decides validity: the validation phase of an [ERC-7562](./eip-7562.md) user operation, or the validation prefix of an [EIP-8141]
    +
    +An account with `0xef0101 || delegate_address` can still change its delegate with `SETSELFDELEGATE`. Rules that restrict accounts with mutable code should therefore treat it as they treat an account with an EIP-7702 del
    @@ -100 +106 @@
    -`SETSELFDELEGATE` records the new indicator, and the protocol writes it when the top-level frame ends. Code that an account holds therefore never changes while a top-level frame executes, which is the case today. A cont
    +`SETSELFDELEGATE` records the new indicator, and the protocol writes it when the top-level frame ends. Code that an existing account holds therefore never changes while a top-level frame executes, which is the case toda
    @@ -106 +112 @@
    -An account without code cannot execute `SETSELFDELEGATE`. The default code of [EIP-8141](./eip-8141.md) defines a separate set-delegate operation that writes an ECDSA-disabled delegation for such an account, at `SETSELF
    +`SETSELFDELEGATE` in initcode lets a contract-created account start as an ECDSA-disabled delegation to a shared wallet implementation. The account then holds 23 bytes of code instead of a copy of the wallet code or a pr
    @@ -108 +114,5 @@
    -`SETSELFDELEGATE_ACCESS_GAS` and `SETSELFDELEGATE_WRITE_GAS` are `WARM_ACCESS` and `ACCOUNT_WRITE` of [EIP-8038](./eip-8038.md): the instruction accesses the current account, which is already warm, and its code hash is 
    +In an account that is being created, the instruction works as it does in a delegated account, also in a frame that the initcode enters with `DELEGATECALL`, so initcode can install the delegation from a shared setup libr
    +
    +An existing account without code cannot execute `SETSELFDELEGATE`. The default code of [EIP-8141](./eip-8141.md) defines a separate set-delegate operation that writes an ECDSA-disabled delegation for such an account, at
    +
    +`SETSELFDELEGATE_ACCESS_GAS` and `SETSELFDELEGATE_WRITE_GAS` are `WARM_ACCESS` and `ACCOUNT_WRITE` of [EIP-8038](./eip-8038.md): the instruction accesses the current account, which is already warm, and its code hash is 
    @@ -112 +122 @@
    -Existing `0xef0100 || delegate_address` delegations are unchanged. Clients that implement this EIP must recognize `0xef0101 || delegate_address` as a delegation for execution and as an ECDSA-disabled authority for valid
    +Existing `0xef0100 || delegate_address` delegations are unchanged. Clients that implement this EIP must recognize `0xef0101 || delegate_address` as a delegation for execution and as an ECDSA-disabled authority for valid
    @@ -124 +134 @@
    -`SETSELFDELEGATE` accepts any non-zero `delegate_address` that an EIP-7702 authorization accepts, and delegated code resolution stops after one indirection as under EIP-7702. A delegate that is a precompile, or an addre
    +`SETSELFDELEGATE` accepts any non-zero `delegate_address` that an EIP-7702 authorization accepts, and delegated code resolution stops after one indirection as under EIP-7702. A delegate that is a precompile, or an addre
    @@ -138,0 +149,2 @@
    +An ECDSA-disabled account created with `SETSELFDELEGATE` in initcode has no ECDSA key, and its storage, which holds its signer configuration, was written first by its initcode. Its delegate can let the account change th
    +
  eip-8141.md: +49 -32 lines
    @@ -37 +37 @@
    -| `FRAME_TX_INTRINSIC_COST`  | `12000`           |
    +| `FRAME_TX_INTRINSIC_COST`  | `9000`            |
    @@ -38,0 +39 @@
    +| `PROOF_FLOOR_GAS_PER_BYTE` | `48`              |
    @@ -255,2 +255,0 @@
    -A protocol verifier address may be the beneficiary of `SELFDESTRUCT`. The balance transfer neither invokes the verifier nor establishes a claim. The usual `SELFDESTRUCT` gas and block access list rules apply to the bene
    -
    @@ -309 +308 @@
    -The canonical 32-byte signature hash and its 40-byte extension use the same signing preimage. `keccak40` is the first 40 output bytes of the Ethereum Keccak-256 sponge, in squeeze order. Use Keccak-f[1600] with a 136-by
    +The canonical 32-byte signature hash is the first 32 bytes of the 40-byte signature hash. `shake256(data, n)` is the first `n` bytes of the SHAKE256 output of `data`, as specified in FIPS 202, so `shake256(preimage, 40)
    @@ -321 +320 @@
    -    return keccak40(bytes([FRAME_TX_TYPE]) + rlp(elided))
    +    return shake256(bytes([FRAME_TX_TYPE]) + rlp(elided), 40)
    @@ -343 +342 @@
    -JSON-RPC uses this hash for transaction submission, lookup, and the `transactionHash` fields of receipts and logs. The two-item list is only a hash preimage: the [EIP-2718](./eip-2718.md) transaction trie still stores t
    +JSON-RPC uses this hash for transaction submission, lookup, and the `transactionHash` fields of receipts and logs. The two-item list is only a hash preimage: the [EIP-2718](./eip-2718.md) transaction trie still stores t
    @@ -506,0 +506,4 @@
    +##### `SELFDESTRUCT`
    +
    +In a frame transaction, executing `SELFDESTRUCT` (`0xFF`) at any call depth reverts the current EVM call frame with empty return data, before it reads the stack or charges gas. Other transaction types are unaffected.
    +
    @@ -555,3 +558,8 @@
    -content_bytes = sum(len(rlp(frame)) for frame in tx.frames)
    -
    -calldata_floor_gas = FRAME_TX_INTRINSIC_COST + FLOOR_GAS_PER_BYTE * content_bytes
    +def frame_floor_gas(frame):
    +    # A protocol verifier accepts only a valid proof of one fixed length, so its proof cannot carry arbitrary data.
    +    proof_bytes = 0
    +    if frame.mode == PROOF and frame.target in (SECP256K1_VERIFIER, LEANSPHINCS_VERIFIER):
    +        proof_bytes = len(frame.data) - claim_length(frame.data)
    +    return FLOOR_GAS_PER_BYTE * (len(rlp(frame)) - proof_bytes) + PROOF_FLOOR_GAS_PER_BYTE * proof_bytes
    +
    +calldata_floor_gas = FRAME_TX_INTRINSIC_COST + sum(frame_floor_gas(frame) for frame in tx.frames)
    @@ -562 +570 @@
    -`frame_tx_intrinsic_gas` is the transaction's intrinsic cost in the sense of [EIP-2780](./eip-2780.md). It is derivable from the transaction fields alone, with no state access. It is charged entirely in the execution di
    +`frame_tx_intrinsic_gas` is the transaction's intrinsic cost in the sense of [EIP-2780](./eip-2780.md). It is derivable from the transaction fields alone, with no state access. It is charged entirely in the execution di
    @@ -630,2 +637,0 @@
    -
    -EIP-8037 assigns no state-gas refill to `SELFDESTRUCT`, including when it deletes a contract created earlier in the transaction. Such an operation therefore does not modify the creating frame's `gas_used.state`.
    @@ -755 +761 @@
    -Steps 1 and 2 revert. A charge that its pool cannot cover halts the frame exceptionally, which consumes its execution gas. `delegate` is not accessed. `frame.value` is handled at frame entry as for any frame ([Behavior]
    +Steps 1 and 2 revert. A charge that its pool cannot cover halts the frame exceptionally, which consumes its execution gas. `delegate` is not accessed. `frame.value` is handled at frame entry as for any frame ([Behavior]
    @@ -843 +848,0 @@
    -| 0x08    | `TXPARAM_SIG_HASH`                 | `compute_sig_hash(tx)` as a big-endian integer                                                                               |
    @@ -847 +851,0 @@
    -| 0x10    | `TXPARAM_SIG_HASH_LAST32`          | `compute_sig_hash_40(tx)[8:40]` as a big-endian integer                                                                       |
    @@ -915 +919 @@
    -`HASCLAIM(verifier, offset, length)` pops three words, top first. It pushes `1` if a proof frame's resolved target, left-padded to 32 bytes, equals `verifier` and the memory slice `[offset, offset + length)` equals `res
    +`HASCLAIM(verifier, offset, length)` pops three words, top first. Let `slice` be the memory slice `[offset, offset + length)` and `sig_hash_40 = compute_sig_hash_40(tx)`. It pushes `1` if `claim_length(slice) == length`
    @@ -927 +931 @@
    -- The slice includes both length bytes and excludes the proof. A zero message in memory is literal, not a sentinel. To write the 32-byte signature hash at `p`, use `MSTORE(p, TXPARAM(0x08))`. For the 40-byte hash, also 
    +- The slice includes both length bytes and excludes the proof. As in a proof frame, a `msg` of exactly 32 or 40 zero bytes stands for the signature hash of the same length, so code tests for a signature over the transac
    @@ -1037 +1041 @@
    -6. The sum of `limits.execution` values across the validation prefix, including its `proof` frames, must not exceed `MAX_VERIFY_GAS`. Additionally, the sum of `limits.state` values across the validation prefix must not 
    +6. The sum of `limits.execution` values across the validation prefix, including its `proof` frames, must not exceed `MAX_VERIFY_GAS`. Intrinsic gas is not part of any frame's `limits.execution`, so the cost of frame `da
    @@ -1069 +1073 @@
    -- execution performs a state write, except inside the first `deploy` frame for (a) `CREATE`, `CREATE2`, or `SETDELEGATE` operations that install code at `tx.sender`, or (b) `SSTORE`s to `tx.sender`'s storage
    +- execution performs a state write, except inside the first `deploy` frame for (a) `CREATE`, `CREATE2`, `SETDELEGATE`, or `SETSELFDELEGATE` operations that install code at `tx.sender`, or (b) `SSTORE`s to `tx.sender`'s 
    @@ -1073 +1077 @@
    ... 54 more diff lines
  eip-8151.md: +11 -16 lines
    @@ -22 +22 @@
    -EOAs can use [EIP-7702](./eip-7702.md) as a bridge to post-quantum authorization. After migration, the account has regular deployed code instead of an EIP-7702 delegation indicator `0xef0100 || delegate_address`, so [EI
    +EOAs can use [EIP-7702](./eip-7702.md) as a bridge to post-quantum authorization. After migration, the account holds non-empty code other than an EIP-7702 delegation indicator `0xef0100 || delegate_address`, so [EIP-360
    @@ -77,0 +78,2 @@
    +These costs apply to calls to the `ecRecover` precompile only. [EIP-8037](./eip-8037.md) defines `EXECUTION_PER_AUTH_BASE_COST` as a sum that includes `PRECOMPILE_ECRECOVER` for recovering the authority of an [EIP-7702]
    +
    @@ -103,14 +105 @@
    -A node should limit how many pending transactions may depend on any one recovered address, so that one code adoption cannot invalidate an unbounded number of transactions. The limit is split in two by the digest passed 
    -
    -- A recovery whose digest is the transaction's canonical signature hash, as returned by `TXPARAM(0x08)`, counts against a reserved share; recoveries over other digests cannot use it. Only the holder of that key can prod
    -- A recovery over any other digest counts against a separate, smaller share. When this share is full, nodes may keep the transactions with the highest fees.
    -
    -The split exists because a recovery over any other digest needs nothing new from the key holder. Anyone holding one signature made with a key, for example from an earlier transaction, can pass it to `ecRecover` again in
    -
    -The split covers every recovery in the validation prefix, including those in a `deploy` frame or a `pay` frame. Recoveries in a `pay` frame are made by the paymaster's own code. They are counted apart from recoveries in
    -
    -#### Canonical Paymaster Signer
    -
    -A node that handles a canonical paymaster `pay` frame without tracing it, for example by direct evaluation, does not see the paymaster's `ecRecover` call. It should add the paymaster's signer to the transaction's signer
    -
    -Like any `pay` frame recovery, the signer counts once per paymaster. A canonical paymaster has no cap on its number of pending transactions, so one code adoption by its signer invalidates all of them. Their number is bo
    +A node should limit how many pending transactions may depend on any one recovered address, so that one code adoption cannot invalidate an unbounded number of transactions. When the limit is full, nodes may keep the tran
    @@ -134 +123 @@
    -The base cost of `ecRecover` is lowered from `3000` to `3000 - 2 * WARM_ACCESS = 2800` gas, which is charged before recovery. A failed recovery stops there. Only the charge of the precompile changes. The signature recov
    +The base cost of `ecRecover` is lowered from `3000` to `3000 - 2 * WARM_ACCESS = 2800` gas, which is charged before recovery. A failed recovery stops there. The reduction offsets the code check that this EIP adds to the
    @@ -157,0 +147,4 @@
    +### Choosing the Pending Transaction Limit
    +
    +A node that raises its [pending transaction limit](#pending-transaction-limit) can admit more transactions that depend on the same recovered address, but may have to revalidate more transactions when that address's code
    +
    @@ -166,0 +160,2 @@
    +
    +Signatures made before migration (e.g., outstanding permits) may still recover the expected address off chain. If the account fails the [account code check](#account-code-check) at verification time, `ecRecover` returns
  eip-8483.md: +114 -50 lines
    @@ -11 +11 @@
    -requires: 7002, 7251, 7685, 7732
    +requires: 7002, 7251, 7685, 7732, 7928, 7997
    @@ -16 +16 @@
    -This EIP adds an [EIP-7685](./eip-7685.md) request type and a predeploy contract with which the execution address in a validator's withdrawal credentials can commit 80 bytes of post-quantum (PQ) material for that valida
    +This EIP adds an [EIP-7685](./eip-7685.md) request type and a predeploy contract with which the execution address in a validator's withdrawal credentials can commit 80 bytes of post-quantum (PQ) material for that valida
    @@ -44,0 +45 @@
    +| `LEANXMSS_VERIFIER_ADDRESS` | `0x0435CdB9d078c10dD7bf49838f916C1A260c8483` | Address of the standalone leanXMSS verifier contract ([EIP-7997](./eip-7997.md) `CREATE2` address with salt `5845599`) |
    @@ -53 +54 @@
    -| `VALIDATOR_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS` | `TBD` | Where to call and store relevant details about the validator PQ registration request mechanism |
    +| `VALIDATOR_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS` | `0x8874C93c00294137fc7f76089058d1cdf40A8483` | Where to call and store relevant details about the validator PQ registration request mechanism ([EIP-7997](./eip-7
    @@ -61 +62 @@
    -| `BUILDER_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS` | `TBD` | Where to call and store relevant details about the builder PQ registration request mechanism |
    +| `BUILDER_PQ_REGISTRATION_REQUEST_PREDEPLOY_ADDRESS` | `0xB02e5E352e1aBbD14eBB6968110CAc90270b8483` | Where to call and store relevant details about the builder PQ registration request mechanism ([EIP-7997](./eip-7997.
    @@ -109 +110 @@
    -Calls that match none of these cases MUST revert.
    +Calls that match none of these cases MUST revert. Every revert returns empty data (the strings in `require()` below are comments only). Successful add calls return empty data.
    @@ -116 +117 @@
    -| `48:128` | `pq_data` | 80 bytes of post-quantum material, starting with the 40-byte leanXMSS public key |
    +| `48:128` | `pq_data` | 80 bytes of post-quantum material, starting with the 40-byte leanXMSS public key (`P` (20 bytes) `++` `root` (20 bytes)) |
    @@ -118 +119 @@
    -| `130:2394` | `signature` | 2264-byte leanXMSS proof of possession |
    +| `130:2394` | `signature` | 2264-byte leanXMSS proof of possession (`leaf_index` (4 bytes, big-endian) `++` `R` (20 bytes) `++` 80 × 20-byte chain values `++` 32 × 20-byte Merkle siblings) |
    @@ -151 +152,3 @@
    -The proof of possession is a leanXMSS signature at any leaf index by the public key in `pq_data[0:40]`. The signed message is `keccak256(POP_DOMAIN ++ chain_id.to_bytes(32, 'big') ++ validator_pubkey ++ pq_data[0:40]) +
    +The proof of possession is a leanXMSS signature at any leaf index by the 40-byte public key in `pq_data[0:40]` (`P (20 bytes) ++ root (20 bytes)`). The signed message is `keccak256(POP_DOMAIN ++ chain_id.to_bytes(32, 'b
    +
    +The contract does not verify the signature inline. After checking the inhibitor, calldata length, fee, and 32-zero-byte prefix, it calls `LEANXMSS_VERIFIER_ADDRESS` via `STATICCALL`, forwarding all available gas, with A
    @@ -156,0 +160 @@
    +VERIFY_SELECTOR = keccak256("verify(bytes,bytes,bytes)")[0:4]  # 0xde8f50a1
    @@ -161,2 +165,3 @@
    -    A leanXMSS signature at any leaf by xmss_pubkey over
    -    keccak256(POP_DOMAIN ++ chain_id.to_bytes(32, 'big') ++ bls_pubkey ++ xmss_pubkey) ++ b'\x00' * 8.
    +    Verify a leanXMSS signature at any leaf by xmss_pubkey over
    +    keccak256(POP_DOMAIN ++ chain_id.to_bytes(32, 'big') ++ bls_pubkey ++ xmss_pubkey) ++ b'\x00' * 8
    +    via STATICCALL to the standalone leanXMSS verifier contract.
    @@ -165 +170,4 @@
    -    return leanxmss_verify(xmss_pubkey, message, signature)
    +    # Three dynamic bytes arguments (offsets 0x60, 0xc0, 0x120), 2,596 bytes total.
    +    calldata = VERIFY_SELECTOR ++ abi_encode(xmss_pubkey, message, signature)
    +    success, returndata = staticcall(gas(), LEANXMSS_VERIFIER_ADDRESS, calldata)
    +    return success and len(returndata) == 32 and returndata == uint256(1).to_bytes(32, 'big')
    @@ -231 +239 @@
    -When the input to the contract is length zero and the caller is not `SYSTEM_ADDRESS`, interpret this as a get request for the current fee, i.e. the contract returns the result of `get_fee()`. The call MUST carry no valu
    +When the input to the contract is length zero and the caller is not `SYSTEM_ADDRESS`, interpret this as a get request for the current fee, i.e. the contract returns the result of `get_fee()` as a 32-byte big-endian word
    @@ -246 +254 @@
    -* The call has a dedicated gas limit of `30_000_000`. Dequeuing `MAX_VALIDATOR_PQ_REGISTRATION_REQUESTS_PER_BLOCK` requests uses about 13,200,000 gas.
    +* The call has a dedicated gas limit of `30_000_000`. Dequeuing `MAX_VALIDATOR_PQ_REGISTRATION_REQUESTS_PER_BLOCK` requests uses about 11,000,000 gas.
    @@ -324,12 +332,12 @@
    -The bytecode below predates the interface specified above. It expects a `2064` byte input with 72 bytes of `pq_data`, a `target_pubkey` and a 1894-byte proof of possession, and it has no consolidation input. It will be 
    -
    -Runtime bytecode:
    -
    -```
    -0x3373fffffffffffffffffffffffffffffffffffffffe14610393575f547fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff14610459576601c6bf526340003661081014606357366104595734610459575f5260205ff35b3410610459577f2fe
    -```
    -
    -Init code (deploys the runtime code and writes no storage):
    -
    -```
    ... 132 more diff lines

## Pages
  ef-plan.txt: +891 -313 lines
    @@ -5 +5 @@
    -> Last updated: 16 Dec 2026
    +> Last updated: 18 Dec 2026
    @@ -8 +8 @@
    -Every page of the site in Markdown, in the order below. Each page is also at its own address: https://pq.ethereum.org/index.md, https://pq.ethereum.org/for-you.md, https://pq.ethereum.org/plan.md, https://pq.ethereum.or
    +Every page of the site in Markdown, in the order below. Each page is also at its own address: https://pq.ethereum.org/index.md, https://pq.ethereum.org/for-you.md, https://pq.ethereum.org/plan.md, https://pq.ethereum.or
    @@ -15 +15 @@
    -- Last updated: 16 Dec 2026
    +- Last updated: 18 Dec 2026
    @@ -19,0 +20,2 @@
    +- Link: https://pq.ethereum.org/#start
    +
    @@ -23,0 +26,2 @@
    +- Link: https://pq.ethereum.org/#h-what-to-do
    +
    @@ -24,0 +29,2 @@
    +
    +- Link: https://pq.ethereum.org/#holding-eth
    @@ -34,0 +41,2 @@
    +- Link: https://pq.ethereum.org/#h-what-to-do
    +
    @@ -40,0 +49,2 @@
    +- Link: https://pq.ethereum.org/#h-before
    +
    @@ -47,3 +57,5 @@
    -- 16 Dec 2026, Research: [Four clients finalize in local PQ Orbit tests](https://pq.ethereum.org/updates/#rec-50)
    -- 16 Dec 2026, Research: [Two signature-related proposals are published](https://pq.ethereum.org/updates/#rec-48)
    -- 16 Dec 2026, Research: [Registration draft adopts the shared 80-byte request field](https://pq.ethereum.org/updates/#rec-47)
    +- Link: https://pq.ethereum.org/#h-latest
    +
    +- 18 Dec 2026, Research: [The VOUCH instruction is published as a draft](https://pq.ethereum.org/updates/#rec-61)
    +- 18 Dec 2026, Research: [The Frames draft lowers the base transaction cost](https://pq.ethereum.org/updates/#rec-60)
    +- 18 Dec 2026, Research: [Key registration draft adds the standalone verifier](https://pq.ethereum.org/updates/#rec-59)
    @@ -52,0 +65,2 @@
    +- Link: https://pq.ethereum.org/#h-calls
    +
    @@ -55,2 +68,0 @@
    -- **All Core Devs: Execution (ACDE) #251** (17 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/acde/), [Agenda](https://github.com/ethereum/pm/issues/2336)
    -- **PQ-CL Breakout #11** (18 Dec 2026, 14:00 UTC). [Forkcast](https://forkcast.org/calls/pqcl/), [Agenda](https://github.com/ethereum/pm/issues/2351)
    @@ -57,0 +70 @@
    ... 1386 more diff lines
  hegota-devnet-0.md: no change
  forkcast-pqai.json: +137 -373 lines
    @@ -2,302 +1,0 @@
    - "decisions": [
    -  {
    -   "call": {
    -    "label": "ACDE #249",
    -    "path": "acde/249",
    -    "url": "/calls/acde/249/"
    -   },
    -   "concerns": [
    -    "walletDevs",
    -    "appDevs",
    -    "layer2s",
    -    "toolingInfra"
    -   ],
    -   "detail": "EIP-8141 is the Hegotá headliner (ACDE #245). At ACDE #249, replacing frames with a single built-in post-quantum transaction type was dropped for lack of support.",
    -   "status": "decided",
    -   "title": "Frame transactions are the vehicle"
    -  },
    -  {
    -   "call": {
    -    "label": "ACDT #105",
    -    "path": "acdt/105",
    -    "url": "/calls/acdt/105/"
    -   },
    -   "concerns": [
    -    "walletDevs",
    -    "toolingInfra"
    -   ],
    -   "detail": "Of four designs for carrying post-quantum signatures in a frame transaction, the PROOF frame was selected for the next devnet, with leanSPHINCS, unaggregated.",
    -   "status": "decided",
    -   "title": "PROOF frames carry the signature, on the next devnet"
    -  },
    -  {
    -   "call": {
    -    "label": "ACDT #106",
    -    "path": "acdt/106",
    -    "url": "/calls/acdt/106/"
    -   },
    -   "concerns": [
    -    "walletDevs",
    ... 511 more diff lines
  lean-sphincs-README.md: +5 -4 lines
    @@ -18 +18 @@
    -| EVM execution    | ~80.9k gas on Prague (warm call, 80,827–80,905 measured; 900 Keccak-256 calls) |
    +| EVM execution    | ~80.8k gas on Prague (warm call, 80,783–80,861 measured; 900 Keccak-256 calls) |
    @@ -47,3 +47,4 @@
    -(cd evm && make test)                            # check Geas assembly/bytecode and run Foundry tests
    -(cd formal && lake exe cache get && lake build)  # Lean 4 proofs, axioms, and statement checks
    -python3 scripts/check.py                         # bytecode, wrapper, and formal/BUILT
    +(cd evm && make test)                                     # check Geas assembly/bytecode and run Foundry tests
    +(cd formal && lake exe cache get && lake build)           # Lean 4 proofs, axioms, and statement checks
    +(cd formal && lake comparator)                            # sandboxed statement, axiom, and kernel check (needs bwrap)
    +python3 scripts/check.py                                  # bytecode, wrapper, and Lean check consistency

## Repos
  ethereum/lean-sphincs: 9 new commits
    8cc0d76 2026-12-18 evm: revert on invalid ABI bytes length (#138)
    f8271c9 2026-12-18 audit scope: add multi-user, quantum and seed-recovery questions (#135)
    78a024d 2026-12-18 formal: add lake comparator challenge for all 17 headline statements (#71)
    6d62508 2026-12-18  wallet: derive the leanSPHINCS key-generation seed from a BIP-39 recovery phrase (#117)
    da3cf13 2026-12-18 ci: skip Lean on non-Lean changes and cache Lake builds (#131)
    4f563c5 2026-12-18 Avoid Classical.choice in Spec.verify root check (mirror of PR #100) (#133)
    aa96d6b 2026-12-18 evm: test a signature that takes the first randomizer (#94)
    ba93f9f 2026-12-17 chore: remove formal/BUILT and scripts/check.py --built (#129)
    5e06f77 2026-12-17 evm: require exact 7,108-byte canonical calldatasize in Geas verifier (#128)
  yoavw/bunker_mode_account: no change (5a74bbe)
  ethereum/pq-chain-analysis: 30+ new commits
    d8b2813 2026-12-19 Merge pull request #3783 from skylenet/work/3451-batch-11
    184e0cd 2026-12-19 Merge pull request #3784 from ethereum/work/3739-channel-adjudicators
    bcf8873 2026-12-19 Merge pull request #3782 from skylenet/work/3657-batch-a-disputed
    7603cd2 2026-12-19 Merge pull request #3775 from skylenet/work/3660-batch11
    1705eb9 2026-12-19 Merge pull request #3765 from skylenet/work/3660-batch10
    74f0aef 2026-12-19 Discover #3739: four channel contracts where a migrated party voids the answer to its dispute
    e402a8c 2026-12-19 Merge remote-tracking branch 'origin/main' into work/3657-batch-a-disputed
    f974cf0 2026-12-19 Merge pull request #3767 from skylenet/work/3692-pq26-stack-gates
    a2bf22b 2026-12-19 Merge remote-tracking branch 'origin/main' into work/3660-batch11
    24f5179 2026-12-19 Merge pull request #3751 from skylenet/work/3660-batch9
    8f99b83 2026-12-19 Merge remote-tracking branch 'origin/main' into work/3657-batch-a-disputed
    84585f5 2026-12-19 Merge pull request #3764 from skylenet/work/3714-nontoken-token-gates
  rahul-kothari/pq-frames: no change (57163f2)
  unattended-backpack/aseity: no change (4565d90)
  clawdbotatg/wedgie-pq: no change (e40b3c7)
  clawdbotatg/wedgie-pqsafe: no change (4b9da4f)

## Watched EIP pull requests
  #12845 Update EIP-8141: Use SSZ tree hashes: OPEN -> OPEN, updated 2026-12-19

## New EIP pull requests touching PQ
  #12991 OPEN 2026-12-19 Update EIP-8141: restrict public propagation to self-paying senders
  #12984 OPEN 2026-12-18 Update EIP-8141: add forward compatibility section
  #12983 OPEN 2026-12-18 Update EIP-7851: separate vouching from EIP-8151
  #12982 MERGED 2026-12-18 Update EIP-8560: Disable attester slashings until Izar
  #12981 OPEN 2026-12-18 Update EIP-8141: replace state gas with reservoir gas 
  #12980 MERGED 2026-12-18 Update EIP-8151: illustrate the per-address pending transaction limit
  #12979 OPEN 2026-12-18 Update EIP-8483: gas figures for 2,394-byte registrations
  #12978 MERGED 2026-12-18 Update EIP-8483: add a fixed BAL allowance for system items
  #12975 OPEN 2026-12-17 Update EIP-8141: delegate to the default code with a key in state
  #12974 CLOSED 2026-12-17 Update EIP-8141: use the signature hash as the transaction hash
  #12973 CLOSED 2026-12-17 Update EIP-8141: price protocol verifier signatures at a signature floor
  #12972 CLOSED 2026-12-17 Update EIP-8141: keep data costs out of MAX_VERIFY_GAS
  #12971 MERGED 2026-12-17 Update EIP-7851: include ERC-7562 deployment frame in mempool exception
  #12969 MERGED 2026-12-17 Update EIP-8337: link the files its Lean pages name
  #12967 MERGED 2026-12-17 Update EIP-8151: drop `TXPARAM(0x08)` digest split and canonical paymaster rule
  #12966 MERGED 2026-12-17 Update EIP-8141: lower FRAME_TX_INTRINSIC_COST to 9000
  #12965 MERGED 2026-12-17 Add EIP: VOUCH Instruction for ecRecover
  #12964 MERGED 2026-12-17 Update EIP-8151: Specify that the authorization recovery cost is unchanged

## Call agendas (ethereum/pm)
  #2353 2026-12-19 All Core Devs - Execution (ACDE) #252, December 29, 2026
  #2352 2026-12-18 PQ-CL Breakout #12, December 22, 2026

## Research forums
  NEW https://ethresear.ch/t/26464 2026-12-17 Zero-DKG Hash-Only Post-Quantum Threshold Quorums on Today's EVM (4.69M gas, t*=5 break-even)
  NEW https://ethresear.ch/t/26467 2026-12-18 ERC-8556: Post-Quantum Privacy Pool for Ethereum
  NEW https://ethresear.ch/t/26471 2026-12-18 SLH-DSA Capability Fragments: delegated spending classes inside standard FIPS 205 signatures
  NEW https://ethresear.ch/t/26474 2026-12-18 Pricing EIP-8563 (KECCAKF1600) for ZK-EVMs and Hegota SHAKE256-320: The 17W/4 Coupling Invariant
  NEW https://ethresear.ch/t/26475 2026-12-18 leanFAEST: FAEST Post-Quantum Signature in leanVM
  1 new replies: https://ethresear.ch/t/26324 Quantum Recoverability, Formally Verified in Lean
  1 new replies: https://ethresear.ch/t/26356 A plausible, much faster path towards PQ-EL key rotation exists. And here's what it'll cost us
  1 new replies: https://ethresear.ch/t/26382 Post-quantum soundness of leanVM: a 58-bit bound in a two-oracle QROM, and what is still open
  2 new replies: https://ethresear.ch/t/26462 The GF(2^192) 160-Bit Soundness Wall in leanVM and leanPCS (MULFIELD)
  NEW https://ethereum-magicians.org/t/30827 2026-12-17 Add EIP: keccak-f opcode
  NEW https://ethereum-magicians.org/t/30828 2026-12-17 EIP-8565: VOUCH Instruction for ecRecover
  NEW https://ethereum-magicians.org/t/30829 2026-12-17 Reference benchmark and worst-case vectors for PQ signature precompiles (EIP-8051, EIP-8355, EIP-8538)
  NEW https://ethereum-magicians.org/t/30833 2026-12-18 ERC-8569: Threshold Quorum Verifiers
  NEW https://ethereum-magicians.org/t/30836 2026-12-18 ERC-8568: Swarm Entropy Framework
  NEW https://ethereum-magicians.org/t/30838 2026-12-18 PQ-CL Breakout #12, December 22, 2026
  1 new replies: https://ethereum-magicians.org/t/30375 ERC-8499: Hash-Based Key Derivation from BIP-39
  3 new replies: https://ethereum-magicians.org/t/30776 Notes on comparison between leanSPHINCS vs Bonsai vs SHRINCS
  1 new replies: https://ethereum-magicians.org/t/30778 EIP-8559: leanXMSS Signing Protection Interchange
  2 new replies: https://ethereum-magicians.org/t/30793 PQ-CL Breakout #11, December 18, 2026

## Not covered by this script
  X posts (needs Austin's browser), Austin's recorded calls (scribe), company blogs.

Saved as the new baseline.
