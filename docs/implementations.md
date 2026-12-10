# Implementations

Code you can read today. As of 2026-12-10. Everything here comes from the public repos.

Neither is audited. Neither is for real funds.

## leanSPHINCS — `ethereum/lean-sphincs`

https://github.com/ethereum/lean-sphincs (public since Dec 7, Apache-2.0 or MIT)

The signature scheme for user accounts. README says: "Under audit. Do not use in production."

**What is in it**

- The scheme spec in Lean 4, with a proof of its security. The Lean spec is the authority.
- A Python reference signer: `evm/sphincs.py`.
- A Solidity reference verifier: `evm/src/LeanSphincs.sol`.

**Numbers (README and `evm/gas.json`, commit `1758c48`, Dec 10)**

| | |
|---|---|
| Signature | 5,646 bytes |
| Public key | 36 bytes |
| Secret seed | 32 bytes |
| Security | 143-bit |
| Signatures per key | 340,000 (standard users) / 32,610,000 (automated users) |
| Verify on chain, execution | at most 82,988 gas (812 Keccak calls) |
| Verify on chain, calldata | 390,040 gas floor after Glamsterdam |
| Construction | FORS k=16 a=10, hypertree 18+5+5, WOTS+C v=36 w=16 T=340 |

**Two parameter sets exist.** EIP-8141 still says 7,740-byte signatures and a 32-byte key, at 13,200 gas when the protocol checks it natively. The repo says 5,646 and 36. Which one ships is open. See [tech.md](tech.md).

The calldata is the real cost before Hegotá: about 390K gas per signature, against about 83K to run the check.

## Bunker Mode Account — `yoavw/bunker_mode_account`

https://github.com/yoavw/bunker_mode_account (public since Dec 9, MIT, by Yoav Weiss)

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
