# Implementations

Code you can read today. As of 2026-12-10. Everything here comes from the public repos.

Neither is audited. Neither is for real funds.

## leanSPHINCS — `ethereum/lean-sphincs`

https://github.com/ethereum/lean-sphincs (repo created Dec 7, Apache-2.0 or MIT)

The signature scheme for user accounts. README says: "Under audit. Do not use in production."

**What is in it**

- The scheme spec in Lean 4, with a proof of its security. The Lean spec is the authority.
- A Python reference signer: `evm/sphincs.py`.
- A Solidity reference verifier: `evm/src/LeanSphincs.sol`.

**Numbers (README and `evm/gas.json`, commit `28e21de`, Dec 10)**

| | |
|---|---|
| Signature | 5,646 bytes |
| Public key | 36 bytes |
| Secret seed | 32 bytes |
| Security | 143-bit |
| Signatures per key | 340,000 (standard users) / 32,610,000 (automated users) |
| Verify on chain, execution | at most 82,952 gas (812 Keccak calls). |
| Verify on chain, calldata | 390,040 gas floor after Glamsterdam |
| Construction | FORS k=16 a=10, hypertree 18+5+5, WOTS+C v=36 w=16 T=340 |

**One parameter set now.** On Dec 11 EIP-8141 was changed to follow this repo: 5,646-byte signature, 36-byte key, 21,200 gas when the protocol checks it natively. The old 7,740-byte set is gone. See [tech.md](tech.md).

**Signing limits count requests.** The README now says the 340,000 limit counts every signing request, "including repeated requests and requests that return no signature", and that the reference signer and verifier "do not enforce the limits". A wallet has to count.

The calldata is the real cost before Hegotá: about 390K gas per signature, against about 83K to run the check.

## Bunker Mode Account — `yoavw/bunker_mode_account`

https://github.com/yoavw/bunker_mode_account (repo created Dec 9, MIT, by Yoav Weiss)

A smart account that keeps ECDSA but uses each key once. README: "Experimental. Not audited. Not formally verified. Not production-ready." It makes "no claim of quantum-proof security".

**How it works**

- It is an ERC-4337 account (EntryPoint v0.9.0) behind an upgradeable proxy, made by a CREATE2 factory.
- Every operation calls `rotateAndExecute(next, calls)`. The key that signed is retired for good and one new key takes over.
- The rotation happens in validation, so it sticks even if the call itself fails.
- A second key, kept offline, can recover the account.
- Keys come from the existing seed phrase on a hardened path, so Ledger and Trezor work with no new firmware.

**What it does not protect**

- The time between sending and landing. Once a signature leaves the wallet, the public key is known until the rotation confirms. An attacker fast enough to break a key in that window wins.
- A dropped or stuck transaction retires nothing. The wallet must track every signature it gave out.
- The hardware wallet screen shows a hash, not "rotate to key X". The repo ships a separate verifier tool for that.

**Offchain signatures**

The account never checks a signature for ERC-1271. A hash is valid only after `addSignedHash(hash)` is called on chain. So every permit, order or sign-in costs a transaction first. A registered hash cannot be removed.

**Key path**

`m/44'/60'/family'/9999'/chainId'/index'/role'/key'` — all hardened. Role `0'` is the emergency key, `1'` is the rotating key. Keys are per chain. `9999'` is proposed, not registered anywhere.

**Gas (local simulation, `docs/GAS_BENCHMARKS.md`)**

| | Gas |
|---|---|
| Plain SimpleAccount, second op | 85,950 |
| Bunker rotation, second op | 116,277 (about +30K) |
| First op that also deploys the account | 290,773 |

**Tested on** Trezor Model T and Ledger Nano S+ (done by the maintainer by hand). Other devices are untested. Nothing is deployed to a public network.

**Also in the repo:** an optional frame-transaction version (`NativeBunkerModeAccount`) tied to one EIP-8141 draft and one client; a CLI wallet; a recovery tool; a browser extension that is a test harness, not a wallet.

## How the two compare

| | leanSPHINCS account | Bunker Mode Account |
|---|---|---|
| Key type | New, hash-based | Today's ECDSA, used once |
| Quantum-safe | Yes, by design | No. Narrows the window only |
| Hardware wallets | Little support yet | Works today |
| Extra cost per transaction | About 390K gas calldata before Hegotá | About 30K gas |
| Offchain signatures | Through ERC-1271 | Each one needs an onchain transaction first |
| Needs a fork | No | No |

## Austin's builds — a hardware signer and a two-key Safe owner

Prototypes. Not audited by a person. Not for real funds. Facts below are from the public repos, as of Dec 10.

- [clawdbotatg/wedgie-pq](https://github.com/clawdbotatg/wedgie-pq) — C signer, contracts, tests
- [clawdbotatg/wedgie-pqsafe](https://github.com/clawdbotatg/wedgie-pqsafe) — the app that runs on the wedgie
- [clawdbotatg/wedgie-dev](https://github.com/clawdbotatg/wedgie-dev) — the wedgie.dev site (`/pq`, `/pqsafe`)
- [clawdbotatg/instant-wallet](https://github.com/clawdbotatg/instant-wallet), branch `pq`, `docs/PQ.md` — the browser wallet version

**The idea: a Safe owner that needs two keys.** `BothSigner` is a small contract that owns a Safe. A signature is good only if a P-256 key and a leanSPHINCS key both sign. A copied post-quantum key, or a bug in the new scheme's check, moves nothing without the other key.

**Scheme.** The `ethereum/lean-sphincs` scheme and its verifier bytes at commit `1758c48`: 5,646-byte signatures, 340,000 signatures per key. Upstream changed the verifier again later on Dec 10 (`28e21de`); these builds have not moved to it. Not the 7,740-byte set in EIP-8141.

**Contracts (Ethereum and Base)**

- Verifier (the EF's bytes): `0x141120F50842B1334d7237d300cc5Dd003eA28cD`
- Factory that makes the signers and a Safe 1.4.1 in one transaction: `0x5851516b5f65f1fDE632568F0dc6e35F81A8cc44`
- The verifier was rebuilt once already. A new build means a new address and an owner swap.

**The wedgie (hardware)**

- An RP2040 with a secure chip. The secure chip holds the seed and only derives from it; it never gives it out. No seed phrase, no backup.
- The RP2040 does the hashing. The post-quantum key is in its memory while signing.
- The secure chip's own P-256 key is the second key. One press signs with both.

| On the wedgie | Time | Measured on |
|---|---|---|
| leanSPHINCS: make the key | 2 to 3 minutes (the repos disagree) | virtual RP2040 |
| leanSPHINCS: one signature | about 19 seconds | virtual RP2040 |
| leanSPHINCS: sign in the app (signs twice and compares) | about 40 seconds | virtual RP2040 |
| SLH-DSA-128f: make the key / sign | 0.35 s / 8.2 s | real wedgie |
| SLH-DSA-128s: make the key / sign | 22.4 s / 170 s | real wedgie |

The leanSPHINCS numbers are from an emulated chip, not a real device.

**Why it signs twice.** One flipped bit during signing can leak enough to forge. In a test, 353 of 400 one-bit faults got past a single check. Signing twice and comparing catches them.

**Instant Wallet (browser)**

- Same contracts. The post-quantum secret is derived from the passkey, remade for each signature and never stored.
- An existing wallet upgrades in place: same address, one transaction that swaps the Safe's owner.
- Signing takes about 3 seconds on a laptop. No phone timing yet.
- Gas, measured on a Base fork: about 1.26M for the upgrade, about 0.40M for a send after it. The upgrade is offered on Ethereum only.

**What this shows about the migration**

- A post-quantum signer on small hardware works, but it is slow: minutes for a key, tens of seconds to sign.
- The scheme changed twice in a week (SLH-DSA, then leanSphincs-f on Dec 8, then leanSPHINCS on Dec 10). On the wedgie each change meant a new key and new Safes. The verifier was also rebuilt once; that only needs an owner swap, same address and keys.
- Before Hegotá, a post-quantum send costs roughly 400K gas.
