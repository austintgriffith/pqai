# hegota-devnet-0 spec

:::info
:mega: **Launch target: Friday 2026-12-11** ([ACDT #106](https://forkcast.org/calls/acdt/106/?summary=notes), reaffirmed [PQ-CL #8](https://forkcast.org/calls/pqcl/008/?summary=notes); `bogota-devnet-3` skipped). First joint **Hegotá** (Bogota EL + Heze CL) PQ-readiness devnet; scope tracks [PQ-EL #1](https://forkcast.org/calls/pqel/001/?summary=notes) ([pm#2334](https://github.com/ethereum/pm/issues/2334)), pending [ACDC #193](https://github.com/ethereum/pm/issues/2322) (Dec 10) and [ACDE #251](https://github.com/ethereum/pm/issues/2336) (Dec 17).
:::

:::info
:checkered_flag: **Scope.** Combines the rescoped **Heze** CL fork (EIP-8483, EIP-8015, EIP-8365; FOCIL removed from Heze specs) with the PQ-only **Bogota** EL subset: EIP-8141 Frame Transactions with unaggregated `leanSPHINCS` (`PROOF` frames, empty `nonce_keys` reserved in payload, `PROOF_COMMIT_FLAG` removed), **EIP-7851 (`SETSELFDELEGATE`)** for ECDSA-disabled EOA delegation (replacing EIP-8298), EIP-8151 (`ecRecover` restriction), and the EL system contracts and execution requests for EIP-8483. Non-PQ EL companion EIPs from `bogota-devnet-2` are excluded.
:::

:::warning
:boom: **Blocking dependencies:** **EIP-8483** is aligned across both layers on 144-bit single-tree `leanXMSS` from [leanVM `bindings-v0.23.0-beta.3`](https://github.com/leanEthereum/leanVM/releases/tag/bindings-v0.23.0-beta.3) (36B pk / 1,894B sig) with validator `pq_data` `Bytes72` and builder `pq_data` `Bytes36`: `consensus-specs` [`v1.7.0-beta.6`](https://github.com/ethereum/consensus-specs/tree/v1.7.0-beta.6) ([PR-5980](https://github.com/ethereum/consensus-specs/pull/5980) merged), the EIP ([PR-12896](https://github.com/ethereum/EIPs/pull/12896) merged 2026-12-10, `03b1c726`), [sys-asm#60](https://github.com/ethereum/sys-asm/pull/60) (`fa4dbd6`) and [EELS#4084](https://github.com/ethereum/execution-specs/pull/4084) (`4463bdd`), the last three with byte-identical contract bytecode. **Still open:** `sys-asm#60` and `EELS#4084` are not merged. `leanSPHINCS` 5,646B in `beta.3` is pending EIP-8141 alignment, alongside the pending async EL decision on [PR-12845](https://github.com/ethereum/EIPs/pull/12845) (SSZ).
:::

## EIP List for hegota-devnet-0

| EIP | Title | Layer | Status |
|-|-|:-:|:-:|
| [EIP-8483](https://eips.ethereum.org/EIPS/eip-8483) [`spec@03b1c726`](https://github.com/ethereum/EIPs/blob/03b1c726/EIPS/eip-8483.md) | Post-Quantum Material Registration (validator `0x02` compounding-credential and builder `leanXMSS` pre-registration via EL system contracts and execution requests; 36B `leanXMSS` pk, 1,894B proof of possession, validator `pq_data` 72B in a 2,014B request, builder `pq_data` 36B in a 1,978B request, predeploy addresses `TBD`) | CL + EL | :new: |
| [EIP-8015](https://eips.ethereum.org/EIPS/eip-8015) [`spec@0ebff04b`](https://github.com/ethereum/EIPs/blob/0ebff04bf89b696d51ebf2ff9d029940ef3ed693/EIPS/eip-8015.md) | Remove `deposit` and `eth1data` fields | CL | :new: |
| [EIP-8365](https://eips.ethereum.org/EIPS/eip-8365) [`spec@718595d7`](https://github.com/ethereum/EIPs/blob/718595d75a86eafcf6f005c2b79e23ef941381e5/EIPS/eip-8365.md) | Disallow new `0x00` validators | CL | :new: |
| [EIP-8141](https://eips.ethereum.org/EIPS/eip-8141) [`spec@d44d2fd4`](https://github.com/ethereum/EIPs/blob/d44d2fd4d748a6b5620529e377349d865e9fc7f0/EIPS/eip-8141.md) | Frame Transaction: unaggregated `leanSPHINCS` (`7740`-byte sigs in `d44d2fd4`; pending 144-bit parameter update to [`bindings-v0.23.0-beta.3`](https://github.com/leanEthereum/leanVM/releases/tag/bindings-v0.23.0-beta.3) `5646`-byte sigs) via `PROOF` frames (`mode=3`, `0x81a1` to `0x81a3`, `HASCLAIM` `0xb4`, `MAX_VERIFY_GAS` stays `100_000`, `PROOF_COMMIT_FLAG` removed, empty `nonce_keys` reserved in payload; [PR-12714](https://github.com/ethereum/EIPs/pull/12714), [PR-12848](https://github.com/ethereum/EIPs/pull/12848), [PR-12852](https://github.com/ethereum/EIPs/pull/12852) merged) | EL | :up: |
| [EIP-7851](https://eips.ethereum.org/EIPS/eip-7851) [`spec@2531ce09`](https://github.com/ethereum/EIPs/blob/2531ce094ea203db1999382143aa12b081b524e1/EIPS/eip-7851.md) | Code-Controlled EOA Delegation (`SETSELFDELEGATE`, provisional `0xA7`, `9,500` gas): ECDSA-disabled delegation prefix `0xef0101`, deferred update, halt non-delegated accounts, mempool rules ([PR-12810](https://github.com/ethereum/EIPs/pull/12810) merged; replaces EIP-8298) | EL | :new: |
| [EIP-8151](https://eips.ethereum.org/EIPS/eip-8151) [`spec@78597b80`](https://github.com/ethereum/EIPs/blob/78597b809ff30dec636687e60885710b3d227972/EIPS/eip-8151.md) | Account Code Restricted `ecRecover`: pure-context `STATICCALL` halt ([EELS#4140](https://github.com/ethereum/execution-specs/pull/4140) merged) + transient-storage vouching ([PR-12862](https://github.com/ethereum/EIPs/pull/12862) merged); impact analysis in [pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis/tree/main/findings) | EL | :up: |

**Key:**
- :new: New to the joint Hegotá devnet series
- :up: Updated relative to prior standalone Bogota devnets

Pins point to `ethereum/EIPs` HEAD on 2026-12-08 (EIP-8483 re-pinned on 2026-12-10 after `PR-12888` and `PR-12896`) and will be re-pinned once consensus and execution test releases are cut.

**Out of scope for `hegota-devnet-0`:**
- **CL:** EIP-7805 (FOCIL; removed from Heze specs in [consensus-specs#5927](https://github.com/ethereum/consensus-specs/pull/5927), formal Hegotá removal scheduled for ACDC 2026-12-10), EIP-8198 (Quick Slots; DFI), EIP-8148 (custom sweep threshold), EIP-8334, EIP-8411. Additional CL candidates going to ACDC 2026-12-10: consolidation churn increase (Glamsterdam unchanged), disallowing new `0x01` deposits, credential-change contract, and slashing soft-fork / cap proposals.
- **EL:** EIP-8298 (`SETCODEFROM`; dropped in favour of EIP-7851 at PQ-EL Breakout #1), EIP-7906 (Transaction Assertions), EIP-8250 (Keyed Nonces; empty `nonce_keys` field reserved in EIP-8141 payload via [PR-12852](https://github.com/ethereum/EIPs/pull/12852)), EIP-8272 (Recent Roots), EIP-4758 (Deactivate `SELFDESTRUCT`), EIP-8253 (Bump nonce of zero-nonce storage accounts), EIP-7709 (withdrawal requested at ACDT #106, pending ACDE), EIP-8163 (directed to ACDE), EIP-8360 (`TCREATE`), EIP-7668, EIP-3298, EIP-8288 (STARK aggregation; separate devnet series).

## Specs & Test Releases

**Consensus Layer**
- [x] `consensus-specs` [`v1.7.0-beta.6`](https://github.com/ethereum/consensus-specs/tree/v1.7.0-beta.6) tagged 2026-12-10 at [`dbc6c68e`](https://github.com/ethereum/consensus-specs/tree/dbc6c68e3607c217009fcec8ef56db3461978ff7/specs/heze) (Heze: EIP-8015, EIP-8365 and EIP-8483 with validator `pq_data` `Bytes72` / builder `Bytes36` on the 36B `leanXMSS` key); release notes and test vectors are still publishing :hourglass:

**Execution Layer**
- [ ] EELS test release for `hegota-devnet-0` (EIP-8141 `PROOF` frames + `EELS#4141` + [`eips/bogota/eip-7851`](https://github.com/ethereum/execution-specs/tree/eips/bogota/eip-7851) + EIP-8151 + EIP-8483 system contracts and requests) :hourglass:
- [ ] Hive test suite for `hegota-devnet-0` :hourglass:

**Early Client Images & Readiness**
- **Lodestar (CL):** `ethpandaops/lodestar:hegota-devnet-0` available for early testing.
- **Prysm (CL):** Heze EIP-8483 implementation ready in review ([prysm#18028](https://github.com/OffchainLabs/prysm/pull/18028)).
- **Nimbus (CL):** Targeting Friday 2026-12-11 directly on trunk.
- Scheduled image builds enabled for all EL and CL `hegota-devnet-0` branches ([eth-client-docker-image-builder#475](https://github.com/ethpandaops/eth-client-docker-image-builder/pull/475), merged).

## Spec PRs & Dependencies

**Consensus Specs (Heze)**
- [PR-5927 - Remove EIP-7805 from Heze](https://github.com/ethereum/consensus-specs/pull/5927) Merged :heavy_check_mark:
- [PR-5933 - Move EIP-8483 to Heze](https://github.com/ethereum/consensus-specs/pull/5933) Merged :heavy_check_mark:
- [PR-5956 - Let a validator update the second half of its PQ registration](https://github.com/ethereum/consensus-specs/pull/5956) Merged :heavy_check_mark:
- [PR-5980 - Update PQ data to be `Bytes72` and `Bytes36`](https://github.com/ethereum/consensus-specs/pull/5980) Merged :heavy_check_mark:

**Execution Specs & System Contracts**
- [EELS#4125 - Move EIP-8141 `PROOF` frame mode to 3](https://github.com/ethereum/execution-specs/pull/4125) Merged :heavy_check_mark: (`46827ec9`)
- [EELS#4141 - EIP-8141: implement `EIPs#12848` and `EIPs#12852`](https://github.com/ethereum/execution-specs/pull/4141) Merged :heavy_check_mark: (`bd53f1b3`, 2026-12-08)
- [`eips/bogota/eip-7851`](https://github.com/ethereum/execution-specs/tree/eips/bogota/eip-7851) (`eec70724`, 2026-12-08): EIP-7851 `SETSELFDELEGATE` spec, framework (`0xA7` provisional, `9,500` gas), and tests ready
- [PR-12888 - Update EIP-8483: update to 144-bit single-tree leanXMSS and clarify system call order](https://github.com/ethereum/EIPs/pull/12888) Merged :heavy_check_mark:
- [PR-12896 - Update EIP-8483: increase validator pq_data to 72 bytes](https://github.com/ethereum/EIPs/pull/12896) Merged :heavy_check_mark:
- [EELS#4084 - Add EIP-8483 post-quantum material registration](https://github.com/ethereum/execution-specs/pull/4084) Open :exclamation: (`4463bdd`, 36B `leanXMSS`, validator `pq_data` 72B; bytecode identical to the EIP and `sys-asm#60`, provisional predeploys `0x0000A087E18201ADFAB5F03B33CB571F7E158344` validator / `0x00001d225e8c1148b8f9C412a514727f9808ee20` builder)
- [sys-asm#60 - Add EIP-8483 PQ registration contracts](https://github.com/ethereum/sys-asm/pull/60) Open :exclamation: (`fa4dbd6`, 36B `leanXMSS`, validator `pq_data` 72B, built against `bindings-v0.23.0-beta.3`)
- [EELS#4140 - Halt a pure-context `STATICCALL` to `ECRECOVER`](https://github.com/ethereum/execution-specs/pull/4140) Merged :heavy_check_mark: (`fbc5b8c9`, 2026-12-08, on `eips/bogota/eip-8151`)

**Async Decisions for `hegota-devnet-0`**
- [PR-12862 - Update EIP-8151: let a rejected account vouch for single signatures](https://github.com/ethereum/EIPs/pull/12862) Merged :heavy_check_mark: (`78597b80`, 2026-12-09)
- [PR-12845 - Update EIP-8141: Use SSZ with Keccak-256 tree hashes](https://github.com/ethereum/EIPs/pull/12845) Open / [EELS#4145](https://github.com/ethereum/execution-specs/pull/4145) Draft :exclamation: (**not yet decided** whether `hegota-devnet-0` includes SSZ; must use standard SHA-256 SSZ if adopted)

**Excluded from `hegota-devnet-0` (revisit for `hegota-devnet-1`)**
- [PR-12858 - Update EIP-7851: ban `DELEGATECALL`/`CALLCODE` to `SETSELFDELEGATE`](https://github.com/ethereum/EIPs/pull/12858) Declined for `devnet-0`

**Other Open EIP PRs (not yet decided)**
- [PR-12854 - Update EIP-8151: lower gas to fix possible hardcoded gas](https://github.com/ethereum/EIPs/pull/12854) Draft (gas repricing handled async; `devnet-0` follows current EIP-8151 gas unless changed)
- [PR-12853 - Update EIP-8141, EIP-7851: add a set-delegate operation to the default code](https://github.com/ethereum/EIPs/pull/12853) Draft
- [PR-12860 - Update EIP-8151: apply the account code check in `HASCLAIM`](https://github.com/ethereum/EIPs/pull/12860) Draft

## Testing Focus

- **EIP-8483 (CL + EL end-to-end):** Validator and builder PQ material registration via the EL system contracts (`sys-asm#60`), execution-layer request extraction and CL state processing, `leanXMSS` proof-of-possession verification, per-block request limits, and registration cleanup on exit or consolidation.
- **EIP-8015 & EIP-8365 (CL):** Block processing without legacy `deposit` and `eth1data` fields (deposits via EIP-6110 only); rejection of new `0x00` validator deposits whilst existing `0x00` validators continue operating.
- **EIP-8141 `PROOF` frames + `leanSPHINCS` (`d44d2fd4`, EL):** Unaggregated `leanSPHINCS` verification in Type `0x06` frame transactions (`mode=3`, claim-only protocol verifiers `0x81a1` to `0x81a3`, `HASCLAIM` `0xb4`, `PROOF_COMMIT_FLAG` removed, empty `nonce_keys` `[]` reserved in payload) without non-PQ companion EIPs (`7906`, `8250`, `8272`).
- **EIP-7851 + EIP-8151 (EL):** Full EOA-to-PQ migration from EIP-7702 (`0xef0100`) to ECDSA-disabled delegation (`0xef0101 || delegate_address`) via deferred `SETSELFDELEGATE` (`0xA7` provisional), permanent ECDSA retirement with code-controlled delegate rotation, and `ecRecover` restriction for accounts with code (including public mempool validation rules).
- **Joint CL + EL fork transition:** Clean Gloas/Amsterdam to Heze/Bogota activation across multi-client pairings.

## Pre-launch Checklist

- [x] `EIPs#12848`, `EIPs#12852` (`d44d2fd4`), and `EELS#4141` (`bd53f1b3`) merged
- [x] `consensus-specs` `PR-5927`, `PR-5933`, and `PR-5956` merged
- [x] `eips/bogota/eip-7851` spec and tests ready (`eec70724`)
- [x] `hegota-devnet-0` added to [eth-client-docker-image-builder](https://github.com/ethpandaops/eth-client-docker-image-builder/pull/475)
- [x] `EIPs#12862` (`78597b80`, EIP-8151 vouching) merged
- [x] `EIPs#12888` (`05c188b0`, EIP-8483 on 36B `leanXMSS`) merged
- [x] `consensus-specs` `PR-5980` merged (Heze `pq_data` on the 36B `leanXMSS` key, `Bytes72` / `Bytes36`)
- [x] `EIPs#12896` (`03b1c726`, EIP-8483 validator `pq_data` 72B) merged
- [ ] EIP-7851 opcode number finalized (`0xA7` provisional) and DFI reversal ratified at [ACDE #251](https://github.com/ethereum/pm/issues/2336) (2026-12-17)
- [ ] Async Discord decision on EIP-8141 SHA-256 SSZ (`PR-12845` / `EELS#4145`) closed
- [ ] `leanVM` [`bindings-v0.23.0-beta.3`](https://github.com/leanEthereum/leanVM/releases/tag/bindings-v0.23.0-beta.3) `leanXMSS` adopted (`sys-asm#60` and `EELS#4084` merged)
- [x] `consensus-specs` Heze pre-release tagged ([`v1.7.0-beta.6`](https://github.com/ethereum/consensus-specs/tree/v1.7.0-beta.6), 2026-12-10)
- [ ] `hegota-devnet-0` EELS test release and Hive fixtures published
- [ ] At least three EL and three CL `hegota-devnet-0` images passing spec tests and local Kurtosis interop (`ethpandaops/lodestar:hegota-devnet-0` available)
- [ ] Tooling updated (`ethereum-genesis-generator`, `dora`, `spamoor` with `d44d2fd4` encoding, `EIP-7851`, `leanSPHINCS`, and EIP-8483 registration scenarios)

## Local Testing

Kurtosis template (once `hegota-devnet-0` images are published):

```yaml
participants_matrix:
  el:
    - el_type: geth
      el_image: ethpandaops/geth:hegota-devnet-0
    - el_type: besu
      el_image: ethpandaops/besu:hegota-devnet-0
    - el_type: nethermind
      el_image: ethpandaops/nethermind:hegota-devnet-0
    - el_type: reth
      el_image: ethpandaops/reth:hegota-devnet-0
    - el_type: erigon
      el_image: ethpandaops/erigon:hegota-devnet-0
    - el_type: ethrex
      el_image: ethpandaops/ethrex:hegota-devnet-0
  cl:
    - cl_type: lighthouse
      cl_image: ethpandaops/lighthouse:hegota-devnet-0
    - cl_type: prysm
      cl_image: ethpandaops/prysm:hegota-devnet-0
    - cl_type: teku
      cl_image: ethpandaops/teku:hegota-devnet-0
    - cl_type: lodestar
      cl_image: ethpandaops/lodestar:hegota-devnet-0
    - cl_type: nimbus
      cl_image: ethpandaops/nimbus-eth2:hegota-devnet-0
    - cl_type: grandine
      cl_image: ethpandaops/grandine:hegota-devnet-0

network_params:
  gloas_fork_epoch: 0
  heze_fork_epoch: 1

additional_services:
  - dora
  - spamoor
```

***

Previous EL devnet spec: https://notes.ethereum.org/@ethpandaops/bogota-devnet-2 (`bogota-devnet-3` skipped)
Previous Heze devnet spec (FOCIL): https://notes.ethereum.org/@ethpandaops/heze-devnet-2
