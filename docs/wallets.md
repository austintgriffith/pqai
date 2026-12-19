# Wallet standards and wallet readiness

*As of 2026-12-10; seed phrase section updated 2026-12-19 (ERC-8499 rewrite added that evening). Public sources only. Re-checked against the original texts on Dec 10. "No plan" rows rest on one tracker; nobody can prove an absence.*

**Short version:** the protocol side is specified. The wallet side is not. A leanSPHINCS seed-phrase recipe exists since Dec 18, but no wallet ships it yet. There is no wallet RPC for PQ signing, and no hardware vendor has shipped leanSPHINCS.

## Seed phrase to key

**Update Dec 18: the leanSPHINCS repo now has one.** [ethereum/lean-sphincs #117](https://github.com/ethereum/lean-sphincs/pull/117), merged Dec 18. A wallet convention, not part of the audited scheme.

- 24-word BIP-39 phrase → SLIP-0010, hardened steps only, HMAC-SHA512, no elliptic curve.
- Path `m/44'/1272979177'/account'/0'/index'`. The number is the CRC-32 of "leanSPHINCS".
- After a restore, the wallet moves to the next index before signing again, because the phrase does not carry the count of signatures already made.
- It is not ERC-8499. It goes against SatoshiLabs' stated choice not to extend SLIP-0010.

The three older drafts below define no leanSPHINCS key.

| Standard | Covers | How | Status |
|---|---|---|---|
| [ERC-8517](https://eips.ethereum.org/EIPS/eip-8517) | Validators and builders only (leanXMSS) | Hardened tree at `m/5326/3600/<chain_id>/<role>/<account>`. Says use 24 words. | Draft (created Nov 24) |
| [ERC-8499](https://github.com/ethereum/ERCs/blob/master/ERCS/erc-8499.md) | User keys, hash-based | No tree, no path. One hash step per (purpose, account, key type). **Forbids BIP-32.** No chain field, so one key for all chains. Defines only the 12 NIST SLH-DSA sets. | Draft (merged Nov 27) |
| [SLIP-0027](https://github.com/satoshilabs/slips/blob/master/slip-0027.md) | ML-DSA, SLH-DSA, XMSS, LMS | Label paths. From SatoshiLabs (Trezor). Nothing Ethereum-specific. | Draft (merged Dec 1) |

- **Update Dec 17: ERC-8499 is being rebuilt on SatoshiLabs' drafts.** Andrew Kozlik (SatoshiLabs) opened [SLIP-0028](https://github.com/satoshilabs/slips/pull/2136), one path layout for all chains. The ERC-8499 author opened a [draft rewrite](https://github.com/ethereum/ERCs/pull/2391): SLIP-0021 for symmetric keys, SLIP-0027 for key generation, SLIP-0028 for paths, and ERC-8499 only for Ethereum account types, rotation, discovery and recovery. It breaks the earlier ERC-8499 derivation. Both are drafts asking for wallet feedback ([forum post](https://ethereum-magicians.org/t/erc-8499-hash-based-key-derivation-from-bip-39/30375), Dec 17). Neither mentions the lean-sphincs recipe, which uses SLIP-0010; so there are still two roads.
- Before that rewrite, ERC-8499 and SLIP-0027 gave **different keys from the same phrase** (my reading: the two derive in different ways and neither mentions the other).
- The ERC-8499 author says leanSPHINCS "once its parameters settle" would define its own key type ([forum post](https://ethereum-magicians.org/t/erc-8499-hash-based-key-derivation-from-bip-39/30375), Nov 13). Nobody has.
- SatoshiLabs on extending the older SLIP-0010: "We deliberately chose not to extend SLIP-10 for post-quantum schemes." ([PR comment](https://github.com/satoshilabs/slips/pull/2117))
- Every prototype uses its own recipe today. The third-party leanSPHINCS app for the Ledger Nano S+ (below) uses a random seed with no link to the phrase at all; uninstalling the app loses the key.
- The [Bunker Mode](implementations.md) path (`…/9999'/…`) is for ordinary ECDSA keys, not PQ keys.

**Result before Dec 18: restore your phrase in a different wallet and you got a different PQ key.** The lean-sphincs recipe fixes this only once wallets adopt it.

## Other wallet-facing standards

| Area | State |
|---|---|
| Address | Still 20 bytes. No live proposal for longer addresses. |
| Wallet RPC (EIP-1193) | No PQ signing method. A dapp can't ask which scheme an account uses. |
| Frames tooling | ERC-7902 maps `wallet_sendCalls` capabilities onto frames. Gas estimation and simulation RPC for frames is "underspecified", a library author's remark relayed by ([eip8141.io](https://eip8141.io/developer-tooling)). |
| ERC-4337 | Every PQ account today is a 4337 account. 4337 "isn't directly compatible with frames, so they'll need a second migration soon after" (ACDT #106 chat). |
| ERC-7579 modules | ERC-8286 maps modules onto frames. No leanSPHINCS module found. |
| Big signatures | **Safe's transaction service caps signatures at 5,000 bytes, so it refuses leanSPHINCS owners.** Issue open since Dec 4, no reply. Tested with dummy signatures. ([issue](https://github.com/safe-global/safe-transaction-service/issues/3152)) |
| Key rotation | ERC-8403 covers add, rotate, revoke for frame accounts. Doesn't mention PQ. |
| Counting signatures | No standard. A restored phrase brings no count, and a leanSPHINCS key has a limit. |
| WalletConnect, ENS | Nothing public. |

## Hardware wallets

| Vendor | What exists | Source |
|---|---|---|
| Ledger | ML-KEM and ML-DSA in the SDK since June, experimental. 2027: hardened SDK and a new device with PQ accelerators. **Nothing on leanSPHINCS.** Expects industry to converge on ML-DSA. | [Ledger, Dec 3](https://www.ledger.com/blog-preparing-post-quantum-cryptography) |
| Ledger, measured | ML-DSA-44 signs in 1.1 s. Falcon-512 in 0.8 s. Falcon-1024 doesn't fit in RAM. | [Ledger Donjon, Feb](https://www.ledger.com/blog-quantum-computing-threat-to-blockchain) |
| Trezor | Safe 7 "quantum-ready" covers boot, firmware updates and device checks. **Not transaction signing.** It "can run post-quantum updates, but these updates don't exist yet." | [FAQ](https://trezor.io/guides/trezor-devices/trezor-safe-7/trezor-safe-7-faqs), [Going quantum](https://trezor.io/guides/trezor-devices/trezor-safe-7/going-quantum) |
| Keystone | No plan found (tracker). An outside developer's Falcon port needs a ~40K buffer against a documented 16K RAM limit; it has not been run on a device and Keystone has not replied. Multi-KB signatures over animated QR are untested (about 20 frames by my arithmetic). | [issue](https://github.com/KeystoneHQ/keystone3-firmware/issues/2063), [Guardian tracker](https://guardian.security/blog/quantum-resistant-crypto-list/) |
| GridPlus, Tangem | Nothing. | [Guardian tracker](https://guardian.security/blog/quantum-resistant-crypto-list/) |
| OneKey | Firmware checked with ML-DSA. For signing: "we'll follow fast". | [X, Oct 9](https://x.com/OneKeyHQ/status/2108560489076961376) |

**leanSPHINCS on a Ledger Nano S+** (third-party proof of concept, [repo](https://github.com/nconsigny/lean-sphincs-HW-PoC)):

- Current app has not run on a real device. Modelled: about 50 s to make a key, 18–29 s to sign (the slower figure has fault protection on), about 35 s for the first signature in each new part of the key.
- Measured on a real device, older parameter set: 11.3 s to sign, 90.8 s to make a key.
- It uses a 5,826-byte signature, a third size next to the EIP's 7,740 and the repo's 5,646.

Plain SLH-DSA-128s is much slower: 53–120 s to sign across Ledger, Trezor, Jade and BitBox ([Blockstream, Aug 19](https://blog.blockstream.com/hardware-wallets-post-quantum-signatures)).

Compare: [Austin's builds](implementations.md) measure about 19 s per leanSPHINCS signature on a virtual RP2040.

## Software wallets

- **MetaMask:** will publish a PQAI roadmap "over the coming months". No dates, no scheme named. It wants one cross-chain standard for turning today's seed phrase into a PQ key, and says users "should not have to change how they use MetaMask" ([Joseph Lubin, Dec 11](https://x.com/ethereumJoseph/status/2131403618687267123)). A promise, not a shipped feature. At the [community call](calls.md), Dec 15, Ryan McPeck asked for three things: a keystore or external keys in EIP-8141, a higher verify gas cap, and one key derivation standard.
- **Wait for the standard:** at the same call Ansgar would "very strongly urge" wallets not to ship PQ accounts until the wallet standard is agreed. An offering live "in January at some point" makes sense, he said. A canonical PQ account (frames plus ERC-4337) is being built by EF and Ethlabs with MetaMask and others. On Dec 18 the EF plan page added the same advice for wallet teams: join the standard work, and a wallet that ships early "risks being incompatible with the rest". Forkcast's wallet page (Dec 18) links an experimental draft of that account, [kassandraoftroy/lean-account](https://github.com/kassandraoftroy/lean-account).
- **Key derivation:** a BIP32 derivation standard for leanSPHINCS was promised on that call for the leanSPHINCS repo. Not found published as of Dec 17. A stealth-key variant was drafted the same day ([thread](https://ethereum-magicians.org/t/30792), one author).
- **Rabby, Phantom, Trust:** "No public plan" per the [Guardian tracker](https://guardian.security/blog/quantum-resistant-crypto-list/) (Dec 6). Rainbow: nothing found.
- **Ambire:** the only wallet with shipped PQ transaction signing, per a [22-wallet survey](https://ethresear.ch/t/state-of-stealth-payment-readiness-across-22-ethereum-wallets/26345) (Dec 5, one author's scoring). It supports the PQ1 hardware wallet, which signs with SPHINCS+ through an ERC-4337 account ([Ambire PR](https://github.com/AmbireTech/extension/pull/36), merged Nov 24).
- **Safe:** says a Safe can "change how it verifies approvals without moving funds or changing its address" ([X, Dec 7](https://x.com/safe/status/2129947381273612686)). Its backend rejects the signatures today.
- **Base:** PQ signatures in Q1 2027, "starting with NIST-standardized post-quantum signatures" ([Base](https://www.base.org/blog/post-quantum-roadmap), Dec 4). leanSPHINCS is not a NIST standard.
- Mislav Javor (Ethlabs, ACDT #106, Dec 7, proposed): a shared keystore for PQ keys that 4337 accounts and frame accounts both use.

## Code that exists (none audited)

| Repo | What |
|---|---|
| [ethereum/lean-sphincs](https://github.com/ethereum/lean-sphincs) | Reference verifier and signer. Under audit. |
| [ethlabs-org/PQAI-Accounts](https://github.com/ethlabs-org/PQAI-Accounts) | leanSPHINCS 4337 account with a one-time ECDSA recovery key, a bunker account, a 7702 sweeper. Uses the older 7,740-byte set. A transfer is 339K gas. Validation gas on frames: about 25.6K with the built-in verifier. With a contract verifier (before the built-in one exists) it is about 113.6K, over the 100K public-mempool cap. |
| [yoavw/bunker_mode_account](https://github.com/yoavw/bunker_mode_account) | See [implementations](implementations.md). |
| [ethereum/kohaku pq-account](https://github.com/ethereum/kohaku/blob/master/packages/pq-account/README.md) | Hybrid ECDSA plus ML-DSA or Falcon. 1.7M to 8.4M gas. |
| [ZKNOX](https://github.com/ZKNoxHQ) | Falcon and ML-DSA verifiers, a hybrid Ledger app. |

## Gaps

1. No leanSPHINCS key type in any derivation standard.
2. No account-discovery rule: after a restore, how does a wallet find your PQ accounts?
3. No wallet RPC for PQ signing.
4. No way to track a key's signature count across devices.
5. No hardware vendor has announced leanSPHINCS. Ledger expects ML-DSA. Base says NIST schemes first.
6. No measured signing time on real hardware for the current parameters.
7. Old infrastructure has size caps nobody has tested, beyond the one Safe issue.
