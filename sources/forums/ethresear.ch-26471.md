# SLH-DSA Capability Fragments: delegated spending classes inside standard FIPS 205 signatures

https://ethresear.ch/t/26471 , fetched 2026-12-19, 1 posts

bernalli | 2026-12-18 16:52:28 UTC | #1

## Summary

I describe a way to give many delegates (session keys, agents, devices) independent signing authority under a single SLH-DSA-SHA2-128s public key, such that:

* every delegate signature is an ordinary 7,856-byte FIPS 205 signature that the unmodified on-chain verifier accepts;
* the contract can derive, from the signature itself, which delegate ("fragment") produced it;
* no fragment needs its own on-chain registration.

The idea is to hand each delegate one XMSS subtree of the SLH-DSA hypertree, certified once by the class key holder. The delegate grinds the signature randomizer `R` until `H_msg` routes the signature into its own subtree. On chain, a small policy executor extracts the fragment ID from `H_msg`, applies per-fragment nonces and revocation bits and a class-wide native-ETH budget, and calls the existing verifier.

This is a research PoC on testnet only. It has not been audited, and I have no completed security proof for the delegated setting. Section 4 lists the limitations. Some of them, such as the tumbling-window bound and the lack of coercion resistance, are significant.

Code: [`examples/fragments/`](https://github.com/glaux-eth/slh-dsa-verifier/tree/main/examples/fragments) · Guide: [`docs/CAPABILITY_FRAGMENTS.md`](https://github.com/glaux-eth/slh-dsa-verifier/blob/main/docs/CAPABILITY_FRAGMENTS.md) · Tests: [`test/fragments/`](https://github.com/glaux-eth/slh-dsa-verifier/tree/main/test/fragments) · Reference signer: [`scripts/fragments/`](https://github.com/glaux-eth/slh-dsa-verifier/tree/main/scripts/fragments) · Vectors: [`vectors/fragments/`](https://github.com/glaux-eth/slh-dsa-verifier/tree/main/vectors/fragments)

## 1. Starting point: an unchanged verifier

Everything here sits on top of [`src/GlauxSlhVerifier.sol`](https://github.com/glaux-eth/slh-dsa-verifier/blob/main/src/GlauxSlhVerifier.sol), the Pure SLH-DSA-SHA2-128s verifier I discussed in an [earlier thread](https://ethresear.ch/t/26347). Its scope is frozen at `v0.1.0`:

* 2,058-byte runtime and 2,086-byte initcode. The runtime Keccak-256 is `0xe12f5699…b4207039`.
* 120 SLOC, plus 7 SLOC for the interface.
* Zero storage slots. Its only external call target is the SHA-256 precompile at `0x02`.
* Entry point `verifyPure(bytes,bytes,bytes,bytes)` (selector `0x3187b2d4`), which takes a 32-byte key, a context of 0–255 bytes, the message and a 7,856-byte signature.

The fragment work does not modify the verifier. The fragment test suite asserts the locked runtime code hash at test time, and the executor rechecks the verifier's code hash on every call.

## 2. Construction

### 2.1 Hypertree recap

SLH-DSA-SHA2-128s uses n = 16, h = 63, d = 7 (so h' = 9), a = 12, k = 14 and w = 16. A signature has this layout:

| Offset | Content | Size |
|----|----|---:|
| 0 | `R` | 16 B |
| 16 | FORS signature, 14 trees × (16 + 12·16) B | 2,912 B |
| 2,928 + 704·L | XMSS signature for layer L = 0…6 (35 WOTS+ chains + 9 auth nodes, 16 B each) | 704 B each |

`H_msg(R, PK.seed, PK.root, M')` yields the FORS message digest, a 54-bit `idx_tree` and a 9-bit `idx_leaf`. Layer 0 signs the FORS public key. The root of layer 6 is `PK.root`.

### 2.2 Fragments

Fix a layer `j`. The layer-`j` XMSS tree at address `t` sits above every `idx_tree` whose top `s_j = 54 − 9j` bits equal `t`. I define:

```
fragmentId = idx_tree >> 9j
```

The PoC supports two layers:

| Layer `j` | Prefix `s_j` | Fragments per class | Upper chain carried in every signature |
|---:|---:|---:|---:|
| 5 | 9 bits | 512 | 704 B |
| 4 | 18 bits | 262,144 | 1,408 B |

Each layer uses its own class keypair, so a `j = 4` executor never accepts a `j = 5` signature. The test suite checks this.

### 2.3 Issuance (off chain, once per fragment)

1. The delegate generates its own `SK.seed_f` and `SK.prf_f` under the class's public `PK.seed`. It computes the root of its layer-`j` tree at address `fragmentId`.
2. The issuer signs that root once with the parent WOTS+ leaf at layer `j + 1`. It returns the upper authentication chain, which is the XMSS signatures for layers `j+1 … 6`, `704 · (6 − j)` bytes in total.
3. The issuer never exports `SK.seed` and refuses a second certification for the same fragment ID.

This works because SLH-DSA verification never checks how a tree's keys were derived. It only checks that the authentication path reaches `PK.root`. A delegate-generated subtree whose root has been signed by the issuer's layer-`(j+1)` WOTS+ key chains to `PK.root` exactly like a tree derived from `SK.seed`.

### 2.4 Delegate signing

For a framed message `M' = 0x00 || len(ctx) || ctx || M`, the delegate evaluates keyed candidates:

```
R_i = PRF_msg(SK.prf_f, addrnd_i, M'),   addrnd_i = HMAC(addrnd_key, "glaux/fragment/addrnd" || i)
```

It accepts the first candidate whose `idx_tree >> 9j == fragmentId`. It then signs FORS and layers `0 … j` with its own seed and appends the certified upper chain. The result is a standard signature under the class public key. A uniformly distributed candidate lands in a given fragment with probability `2^-s_j`, so the expected search is 512 candidates for `j = 5` and 262,144 for `j = 4`.

### 2.5 On-chain executor

[`SlhFragmentPolicyExecutor`](https://github.com/glaux-eth/slh-dsa-verifier/blob/main/examples/fragments/SlhFragmentPolicyExecutor.sol) is set up at construction and cannot be reconfigured afterwards. It pins:

* the verifier and its code hash;
* the class key `pkCap` and `fixedLayerJ ∈ {4, 5}`;
* a controller `account`;
* an optional `pqRoot()` pin and an optional duress commitment;
* the class policy: `maxPerCallValue`, `periodBudget` and `periodSeconds`.

The signed request is:

```
abi.encodePacked(block.chainid, address(this), nonce, to, value, tag, data)
```

It uses the context `glaux.slh-capability-fragment.v1`. Fragment extraction recomputes the first MGF1 block of `H_msg` and shifts:

```
bytes32 inner  = sha256(abi.encodePacked(r, pkCap, bytes1(0x00), uint8(ctx.length), ctx, message));
bytes32 digest = sha256(abi.encodePacked(r, bytes16(pkCap), inner, bytes4(0)));
idxTree    = (uint256(digest) >> 32) & ((1 << 54) - 1);
fragmentId = idxTree >> (9 * fixedLayerJ);
```

`executeFragment` runs these steps in order:

1. Check the `pqRoot` pin.
2. Recheck the verifier code hash.
3. Extract `fragmentId`.
4. Check the per-fragment nonce.
5. Check the revocation bit.
6. Call `verifyPure`. If it returns `false`, the executor reverts.
7. Consume the nonce.
8. Branch:
   * If the request is a duress request or the executor is frozen, take the silent path.
   * Otherwise, check the target, enforce the per-call cap and period budget, call the target, and revert everything if that call fails.

Steps 3–5 use the fragment ID before verification. This only lets bad requests fail cheaply. Any later failure reverts the whole transaction, so the ID only affects state once `verifyPure` has accepted the signature.

## 3. Measurements

All figures come from the committed gas test. They exclude transaction intrinsic gas and calldata fees. A probe contract measures each external call from a fresh call frame, including argument encoding and call overhead.

| Measurement | Prague (warm) | Osaka (isolated, cold) |
|----|---:|---:|
| `verifyPure`, vector A (`j=5`) | 856,821 | 856,821 |
| `verifyPure`, vector D (`j=4`) | 791,036 | 793,536 |
| `fragmentOf`, standalone call, A | 5,775 | 8,275 |
| `executeFragment`, first spend, A | 946,291 | 955,291 |
| Fragment test suite | 21/21 | 21/21 |

Conditions for the `executeFragment` figure:

* A spends 1 ETH with empty calldata.
* The nonce goes from 0 to 1 and `periodSpent` starts at zero, so the test pays for first-time storage writes.
* The recipient is cold.
* The `pqRoot` pin and the duress commitment are both disabled.

On Prague, earlier calls in the test have already warmed the verifier and executor. Under the isolated Osaka profile, each call starts cold. Rerunning Prague with `--isolate` reproduces all four Osaka gas figures. The standalone `fragmentOf` figure includes call overhead, so it is not the extra cost of extraction inside `executeFragment`.

Both profiles compile the verifier for Prague and produce identical bytecode. To confirm which hardfork actually runs the tests, the suite executes `CLZ(1)`: the call fails on Prague and returns 255 on Osaka.

Search work for the committed vectors (the candidate counts are deterministic; times come from one run of the standard-library Python generator and cover the search only):

| Vector | Role | `j` | Prefix | Candidates | Search time |
|----|----|---:|---:|---:|---:|
| A | normal spend | 5 | 9 bits | 991 | 0.003 s |
| B | sibling of A | 5 | 9 bits | 646 | 0.002 s |
| C | duress | 5 | 9 bits | 169 | 0.001 s |
| D | separate class | 4 | 18 bits | 138,607 | 0.462 s |

Correctness evidence:

* The Python reference verifier matches 14/14 verdicts in the NIST ACVP Pure SLH-DSA-SHA2-128s group. These are samples only and carry no FIPS certification.
* The Python and EVM verifiers accept all four positive vectors.
* Both verifiers reject 5/5 negative controls:
  * `crossFragmentSplice`: A's lower layers combined with B's upper chain;
  * `ungroundRandomizer`: a genuine keyed `R` whose `idx_tree` falls outside A's prefix;
  * `forsMutation`: one byte changed inside the FORS signature;
  * `lowerXmssMutation`: one byte changed inside the delegate's lower XMSS layers;
  * `wrongContext`: A's exact signature presented under another context.

## 4. Limitations

### 4.1 Direct issuance only

Subordinate delegation is forbidden and out of scope in v1. A fragment holder cannot certify sub-fragments. The executor pins exactly one class key and one layer.

### 4.2 Issuer obligations that the contract cannot enforce

* The class key must never produce ordinary SLH-DSA signatures. An ordinary signature could reuse a parent WOTS+ leaf that already certified a fragment root.
* Each fragment ID may be certified only once, including across issuer restarts. The PoC tracks issued IDs in memory only.

### 4.3 FORS binding, grinding cost and concentration

`H_msg` derives both the FORS digest and the tree and leaf coordinates from `R`, the public key and the framed request. Verification rebuilds the FORS public key at those coordinates and authenticates it through the hypertree. A matching prefix alone therefore authorizes nothing.

Grinding cost limits the usable layers. The expected search is `2^s_j` candidates, or `2^(s_j+1)` if a design also fixes one independent digest bit. Going one layer below `j = 4` adds 9 prefix bits and multiplies the expected work by 512. That makes `j ∈ {4, 5}` the practical range explored here.

There is also a FORS concern that I have not quantified. All of a fragment's signatures land among the FORS instances under its own subtree: 2^(54 − s_j) values of `idx_tree` × 2^9 leaves = 2^(63 − s_j) instances. That is 2^54 for `j = 5` and 2^45 for `j = 4`, compared with 2^63 for the full key. For FORS-reuse purposes, a fragment behaves like a smaller key. I have not derived the resulting security level as a function of how many signatures a fragment issues. I treat this as an open item, not as a bound I can state.

### 4.4 Zero enrollment does not mean zero storage

"Zero enrollment" means no per-fragment registration and no enrollment transaction. The executor still keeps state:

* `fragmentNonce` per fragment;
* a revocation bitmap;
* `periodStart`, `periodSpent` and `frozen`;
* an optional `pinnedPqRoot`.

A fragment's first spend writes its nonce slot. Policy can only be set per class: every fragment shares the same per-call cap and period budget, so one fragment can use the class's whole period budget, subject to the per-call cap.

### 4.5 Tumbling-window bound

Budget periods are fixed windows anchored at deployment. Across a window boundary, a class can spend up to `2 · periodBudget` by exhausting one window just before it closes and the next just after it opens. The boundary test shows a smaller case. With a 2 ETH budget, A spends 1 ETH one second before the boundary, and B spends the full 2 ETH at the boundary: 3 ETH in one second. Limiting such bursts would need a different policy, such as a sliding window.

### 4.6 The duress freeze offers no coercion resistance

A duress request is one whose signed `tag` and fragment ID open the public commitment `keccak256(abi.encodePacked(tag, fragmentId))`. It freezes the executor without reverting. It and every later verified request consume a nonce and move no value.

This protects nothing against an informed coercer:

* The coercer chooses the tag before signing.
* Anyone with the calldata can compute the fragment ID with `fragmentOf` and check the commitment offline before broadcasting.
* `frozen` is public, and the effect can be seen by simulating the call or comparing gas use.
* The event's indexed `fragmentId` differs unless the signer reuses their normal fragment for duress. The fixture uses distinct IDs: 292 for A and 451 for C.

### 4.7 The class key must not be registered as an ordinary signer

Each delegate holds a valid signing path under `pkCap`, and the delegate chooses the context it signs. It can therefore produce an ordinary empty-context signature for any 32-byte hash. The verifier accepts it, and so does the [ERC-7913 adapter](https://github.com/glaux-eth/slh-dsa-verifier/blob/main/examples/Erc7913SlhVerifier.sol), which calls `verifyPure(key, "", hash, sig)` and does no fragment check.

So if a class key is registered as an ERC-7913 signer or a Safe owner, every fragment holder gets full signer authority there. A class key should only be pinned in an executor that enforces fragment policy. The adapter's own guidance is to use a dedicated key, and that applies doubly here.

### 4.8 ERC-4337 and ERC-7562

A packed UserOperation carrying the raw signature is 8,320 B when ABI-encoded as a single argument with empty `initCode`, `callData` and `paymasterAndData`. That is over the 8,192 B canonical-mempool limit. Solidity verification also exceeds the 500,000-gas validation ceiling. In addition, execution reads external state (`pqRoot()` and the verifier's `codehash`).

The intended path is a direct transaction or a relayer. A bundler can only be used if it explicitly accepts both the larger envelope and the validation gas.

### 4.9 Atomicity, EIP-150 and expiry

If the target call fails, the transaction reverts and both the nonce and budget writes are rolled back. But `Request` has no `minGas` field, and EIP-150 can cap the gas forwarded to the target. A target that still returns success with reduced gas consumes the nonce.

Requests also have no expiry. A request that reverted can be resubmitted as long as its nonce is current and its fragment is not revoked.

### 4.10 Asset scope

The caps only meter `req.value`. Arbitrary calldata can move tokens or use approvals without spending native ETH, so the executor must never hold tokens or external approvals.

The controller can call `withdraw` to recover native ETH at any time, including while frozen or after a root rotation.

### 4.11 Status

* The code is unaudited.
* The verifier's testnet deployments are marked `canonical: false`.
* All fixture keys are derived from a public test seed.
* The ACVP check covers Pure verification only.
* There is no completed security proof for the delegated setting.

## 5. Comparison

**ECDSA session keys** have compact signatures and flexible grants. They need either a registered grant or an owner-signed permission carried with the request, and their security is classical only.

**A custom post-quantum signature extension** could carry explicit policy fields and avoid prefix grinding. It would need new verifier and signer support, plus its own security review.

**A STARK-wrapped policy** can express richer predicates and can hide witness data. It needs a prover and an on-chain proof verifier.

Fragments sit at one point in this space. The verifier and the signature format stay exactly as standardized. The costs are off-chain issuance, grinding and an approximately 8 KB signature in every request.

## 6. Reproduction

Requirements: Foundry 1.7.1, Solidity 0.8.28 and Python 3.11 or later. Run from the repository root.

```
# Check the verifier is unmodified (expect no output and SHA-256 671e2814…ba357)
git diff --exit-code v0.1.0 -- src/
shasum -a 256 src/GlauxSlhVerifier.sol

# Python reference: ACVP check, deterministic vector regeneration, byte comparison
python3 scripts/fragments/slh_fragments.py --check-acvp
python3 scripts/fragments/slh_fragments.py \
  --generate-vectors cache/fragments-docs/fragment_vectors.json \
  --verify-vectors cache/fragments-docs/fragment_vectors.json \
  --metrics-out cache/fragments-docs/metrics.json
cmp vectors/fragments/fragment_vectors.json cache/fragments-docs/fragment_vectors.json

# Fragment suite, Prague (warm) and Osaka (isolated); gas is printed with -vv
FOUNDRY_CONFIG=test/fragments/foundry.fragments.toml \
  forge test --offline --match-path 'test/fragments/*' --out out --cache-path cache/fragments-prague -vv
FOUNDRY_CONFIG=test/fragments/foundry.fragments.osaka.toml \
  forge test --offline --match-path 'test/fragments/*' --out out-osaka --cache-path cache/fragments-osaka -vv

# Prague with isolation (should reproduce the Osaka gas column)
FOUNDRY_CONFIG=test/fragments/foundry.fragments.toml \
  forge test --offline --match-path 'test/fragments/*' --out out --cache-path cache/fragments-prague --isolate -vv

# Bytecode parity and selector
python3 scripts/check_parity.py --out out
python3 scripts/check_parity.py --out out-osaka
cast sig 'verifyPure(bytes,bytes,bytes,bytes)'   # 0x3187b2d4
```

## 7. Questions I would value input on

1. **Security model.** What is the right game for a malicious delegate that holds a certified subtree under a shared `PK.seed`? In particular, can it forge outside its prefix, or affect sibling fragments, beyond the standard hypertree assumptions?
2. **FORS concentration.** Is there a clean bound on the security loss when one fragment's signatures are confined to 2^45 or 2^54 FORS instances, as a function of how many signatures it issues?
3. **Subordinate delegation.** What would a sound v2 look like, given that a sub-certification spends a WOTS+ leaf inside the delegate's subtree?
4. **ERC-4337 transport.** Is there a signature transport that fits within 8,192 B for this format without giving up the unmodified verifier?
5. **Spending policy.** Is a sliding-window or token-bucket budget worth the extra storage writes compared with the 2× tumbling bound?

-------------------------

