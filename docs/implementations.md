# Implementations

Code you can read today. As of 2026-12-10; the leanSPHINCS numbers as of 2026-12-14. Everything here comes from the public repos.

Nothing here is audited. Nothing here is for real funds.

## leanSPHINCS — `ethereum/lean-sphincs`

https://github.com/ethereum/lean-sphincs (repo created Dec 7, Apache-2.0 or MIT)

The signature scheme for user accounts. README says: "Under audit. Do not use in production."

**What is in it**

- The scheme spec in Lean 4, with a proof of its security. The Lean spec is the authority.
- A Python reference signer: `evm/sphincs.py`.
- A Solidity reference verifier: `evm/src/LeanSphincs.sol`.

**Numbers (README, commit `b8baf1b`, Dec 14)**

The repo moved to 20-byte hashes on Dec 14 ([lean-sphincs #90](https://github.com/ethereum/lean-sphincs/pull/90)). Everything got a little bigger.

| | Now (Dec 14) | Dec 10 to Dec 14 |
|---|---|---|
| Signature | 6,772 bytes | 5,646 bytes |
| Public key | 40 bytes | 36 bytes |
| Secret seed | 32 bytes | 32 bytes |
| Security | 159-bit | 143 bits |
| Signatures per key, standard users | 130,687 | 340,000 |
| Signatures per key, automated users | 33,981,680 | 32.61M until Dec 14 |
| Verify on chain, execution | about 80,800 gas (900 Keccak calls; Geas assembly since Dec 17; exactly 7,108 bytes of calldata since Dec 17, #128) | about 83K gas |
| Verify on chain, calldata | 469,912 gas floor after Glamsterdam | about 390K |
| Construction | FORS k=17 a=10, hypertree 20+5+5, WOTS+C v=40 w=16 T=375 | FORS k=16 a=10, hypertree 18+5+5, WOTS+C v=36 w=16 T=340 |

**Two sets again.** EIP-8141 was aligned to this repo on Dec 11 at 5,646 bytes, 36-byte key, 21,200 gas for the native check. The repo then moved on Dec 14 and the EIP has not followed yet (no pull request as of Dec 14). The change is proposed: the repo merged it and Vitalik argues for it ([post](https://ethereum-magicians.org/t/why-160-bits-should-be-ethereums-long-term-security-level/30775)), but ACDT #106 picked 144-bit over 160 on Dec 7 and no call record reverses that yet. See [tech.md](tech.md).

**Signing limits count requests.** The README says the limit counts every signing request, "including repeated requests and requests that return no signature", and that the reference signer and verifier "do not enforce the limits". A wallet has to count. The limit is soft: going 10x over drops security from about 160 bits to about 144 ([Vitalik, Dec 14](https://ethereum-magicians.org/t/notes-on-comparison-between-leansphincs-vs-bonsai-vs-shrincs/30776)).

**Two profiles.** "Standard" keeps 2^10 leaves of the top tree (Vitalik calls it pruned mode, "the mode we expect most people to use"): 130,687 signatures, about 629K hashes to make a key. "Automated" keeps the whole 2^20 tree: about 34M signatures, about 644M hashes to make a key. Signing is about 85K hashes either way once the trees are cached.

**What pruning is.** The signer builds only part of the top tree and fills the rest with cheap stand-in hashes ("surrogates"). The stand-ins hold no keys, so those leaves can never sign: fewer signatures per key, far less work. The signer retries the signature's random value until the message lands on a kept leaf (about 1,000 cheap tries for the standard profile). The verifier is the same either way. The profile is part of the key, so a standard key and an automated key from one seed are different keys. The idea is Conduition's [hypertree pruning paper](https://github.com/conduition/hypertree-pruning-paper), cited in the repo's `formal/Scheme/Spec.lean`; the paper says it also works on standard SLH-DSA without changing the signature format (read Dec 15).

The calldata is the real cost before Hegotá: about 470K gas per signature after Glamsterdam, against about 81K to run the check.

**Dec 17–18 changes** (repo commits, read Dec 19):

- The Geas verifier now accepts only the exact 7,108-byte ABI call (40-byte key, 40-byte message, 6,772-byte signature) and reverts on anything else ([#128](https://github.com/ethereum/lean-sphincs/pull/128), [#138](https://github.com/ethereum/lean-sphincs/pull/138)). So each accepted input has one encoding.
- **Seed phrase:** a recipe to derive the key from a BIP-39 phrase is merged ([#117](https://github.com/ethereum/lean-sphincs/pull/117)); see [wallets](wallets.md). The audit scope lists wallet seed derivation as out of scope.
- **Audit scope widened** ([#135](https://github.com/ethereum/lean-sphincs/pull/135)): multi-user security, quantum security (including Keccak-f[1600] against quantum attackers) and seed recovery are now in. Before, the first two were excluded.
- The Lean proofs gained an independent checker run over all 17 headline statements ([#71](https://github.com/ethereum/lean-sphincs/pull/71)).

## pq-frames — `rahul-kothari/pq-frames`

https://github.com/rahul-kothari/pq-frames (created Dec 11, MIT, by Rahul Kothari). Read Dec 14. Run on a local node built from the devnet's client image, not on a live devnet. A proof of concept, not audited.

**What it shows:** Uniswap's Permit2, the mainnet bytecode with no change, moving tokens for an account whose only key is leanSPHINCS. Someone else sends the transaction and pays the gas.

**How:**

- The user signs the permit off-chain with leanSPHINCS and hands it to a relayer.
- The relayer's transaction carries that signature in a proof frame. The protocol checks it before anything runs.
- Permit2 sees the owner has code, so it calls the account's `isValidSignature` (ERC-1271).
- The account answers with `HASCLAIM`: "does this transaction prove my key signed this hash?" The signature bytes Permit2 passes are empty.

**What it found** ([write-up](https://github.com/rahul-kothari/pq-frames/blob/main/docs/poc1-pq-permit2.md)):

- The app needs no change. The wallet must have `isValidSignature`, answered with `HASCLAIM`.
- `isValidSignature` is true only inside the transaction that carries the proof. `eth_call` halts, so an order book must check leanSPHINCS off-chain itself, and a relayer cannot simulate first.
- A failed attempt still costs the sender about 1.2M gas for the proofs.
- Permit2 cannot move ETH. The wallet needs its own function for that.
- Permit2's digest does not name the owner. One key on two accounts means a permit for one works on the other.
- Each signed message is another 5.7 KB proof.

See [what the `ecRecover` change breaks](ecrecover-impact.md#two-kinds-of-permit) for why Permit2 is the easy case.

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

**Scheme.** The `ethereum/lean-sphincs` scheme and its verifier bytes at commit `1758c48`: 5,646-byte signatures, 340,000 signatures per key. Upstream changed the verifier again later on Dec 10 (`28e21de`); these builds have not moved to it, or to the 6,772-byte set of Dec 14. Not the 7,740-byte set that was in EIP-8141.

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

**Checked with a model checker (Dec 19).** Three problems in the app logic, none in the crypto: [formal-checks.md](formal-checks.md).

## Aseity — `unattended-backpack/aseity`

**An edge case, listed as interesting, not as a likely path.** The implementations above are the ones people are more likely to use (Austin's view, Dec 14).

https://github.com/unattended-backpack/aseity (created Dec 9, by Tim Clancy, strong copyleft license). Read Dec 14: the README, `docs/parity.md` and `ark/README.md`. Not audited; no audit is mentioned anywhere in the repo.

**What it is:** Tim Clancy's description is "application-layer 8288 as a trustless L2 with forced inclusion, running on Fusaka today." It does at the contract level what [EIP-8288](tech.md#aggregation-eip-8288) wants the protocol to do: fold many leanVM proofs into one recursive STARK and check that one proof on L1. No fork needed.

**How** (from the README):

- A hub contract on mainnet holds "machines". A machine is a leanVM program plus its state.
- Anyone creates a machine. Anyone posts a message to a machine's queue on L1, through the machine's vault contract.
- Forced inclusion ([`Hub.sol`](https://github.com/unattended-backpack/aseity/blob/master/contracts/src/hub/Hub.sol), read Dec 14): the queue is ordered and timestamped. Operators can also feed a machine batched messages that skip the queue, which is cheaper. But once a queued message has waited 30 minutes (`DEADLINE`), the hub skips any settlement that carries batched messages and has not consumed it. So an operator must take your message, in order, or the machine stops.
- An operator proves what each machine did with its messages and folds every proof into one STARK. Anyone can send the transactions that settle it.
- The operator holds no keys. It can only prove what the chain already holds. Anyone can rebuild a machine's state from L1 logs; the frontend does it in the browser.
- The verifier is leanVM's Rust verifier ported to Solidity, split into six stages to fit under the gas limit.

**Live on mainnet:** hub at [`0x00000000e1dc444350cac1d4ba4fb7346a6c5cd7`](https://etherscan.io/address/0x00000000e1dc444350cac1d4ba4fb7346a6c5cd7), frontend at https://aseity.gwei.domains. Two machines: a Brainfuck interpreter, and toy coins owned by leanSPHINCS keys.

**Cost** (the README's numbers, not checked onchain by me):

- Posting a message: 96,000 to 335,000 gas.
- Settling: 110 to 130 million gas over about 18 transactions, the same for any number of machines and messages.

That settle cost is why EIP-8288 wants the proof checked by the protocol. It also shows a leanVM proof can be checked in the EVM today, at a price.

**Against EIP-8288** ([`docs/parity.md`](https://github.com/unattended-backpack/aseity/blob/master/docs/parity.md)): the repo tracks its own gaps. It added "facts", proofs that are true whatever else happened, like 8288's dependencies. Any program can state one without being a machine, and an L1 contract can read it. The 16-machine limit per settlement is gone.

**Also in the repo:** [`ark/`](https://github.com/unattended-backpack/aseity/tree/master/ark), a leanSPHINCS-only ERC-4337 account (EntryPoint v0.9). It uses the `ethereum/lean-sphincs` verifier unchanged, on the 5,646-byte set, about 83,000 gas per check. No ECDSA owner, no guardian, no upgrade path; `rotate` swaps the key or the scheme. A third no-fork PQ account next to the two above.
