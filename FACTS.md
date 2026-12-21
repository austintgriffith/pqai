# Facts

The key numbers and dates, one row each. **Change a number here first, then in the docs.** `python3 tools/check_docs.py` reads the "Old values" column and flags any doc still using one.

Last checked 2026-12-21.

## Forks and dates

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| Glamsterdam mainnet | Jan 26, 2027 | Confirmed again at ACDE #251 (Dec 17) | ACDE #250, ACDC #193, ACDE #251 | |
| Glamsterdam on Hoodi | Dec 15, 2026 | Scheduled | ACDE #250 | |
| Hegotá execution scope | EIP-8141, 8483, 7851, 8151, 8163 scheduled. 20 EIPs declined. Extra signature verifiers, a Keccak-f[1600] opcode (EIP-8563) and EIP-8116 open until Dec 29. EIP-4758 goes into devnet-1 in place of the frame SELFDESTRUCT ban (ACDT #108, Dec 21); formal scheduling pending. | Decided Dec 17. Checked against Forkcast's decision list. | ACDE #251 | |
| Hegotá spec freeze | Aimed for the next ACDE, Tuesday Dec 29, 2026 | Stated aim, "cannot be guaranteed" | ACDE #251 | |
| Hegotá mainnet | No date. Working timeline from the Berlin interop: end of Q1 2027, client release cut early February. Views run to June. | Open; a working plan, not a call decision | ACDE #250, ACDT #106, [Eisblume log](https://hackmd.io/@matt/eisblume-decision-log) | |
| Izar | Consensus fork after Hegotá. Path not chosen (pq-gasper or pq-orbit). | Open | ACDC #193 | |
| hegota-devnet-0 | Launched Dec 14, three days late. 100% participation. Runs the old 144-bit signature sets. | Live | ACDT #107 | |
| hegota-devnet-1 | Spec release Dec 21–22, launch aimed mid-week (Dec 22–24). 160-bit sets, 40-byte SHAKE256 signing hash over RLP (linear, not tree), VOUCH (EIP-8565), EIP-4758 instead of the frame SELFDESTRUCT ban. Was aimed at Dec 18, then Dec 21. | Agreed at ACDT #108. Some EIP changes it lists are still open pull requests. | ACDE #251, ACDT #108, [devnet-1 spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-1) | |
| hegota-devnet-2 | Final gas values, after benchmarks on devnet-1. Would take any verifier or opcode approved by Dec 29. No date. | Expected | ACDT #107, ACDE #251 | |
| EF overall target | H1 2027 | EF statement. The "timeline review in January" line was removed from the page on Dec 11. | pq.ethereum.org | `review in January` |

## leanSPHINCS (user accounts)

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| Signature size, current | 6,772 bytes | Repo changed Dec 14 (lean-sphincs #90), under audit. Proposed; no call record yet. Was 5,646 from Dec 9. | `ethereum/lean-sphincs` | |
| Signature size, in EIP-8141 text | 5,646 bytes | Behind the repo again since Dec 14. Aligned Dec 11 (EIPs #12912); was 7,740 before. | EIP-8141, devnet spec | `still says 7,740` |
| Public key, current | 40 bytes | Repo changed Dec 14, under audit. Was 36. | `ethereum/lean-sphincs` | |
| Public key, in EIP-8141 text | 36 bytes. The claim now carries the key itself, not its hash (text of Dec 17). | Aligned Dec 11, behind the repo since Dec 14 | EIP-8141 | |
| Onchain verifier, gas to run | about 80,800 (80,783–80,861 measured on Prague, 900 Keccak calls); calldata floor 469,912 after Glamsterdam. Takes exactly 7,108 bytes of calldata. | Repo, Dec 18. Hand-written Geas assembly since Dec 17 (lean-sphincs #120); exact calldata size since #128. | `ethereum/lean-sphincs` README | `82,988`, `82,952`, `390,040`, `91,330`, `461,720`, `80,827–80,905`, `about 80,900` |
| Send from a smart account today | about 0.40M gas | Measured on a Base fork | instant-wallet `docs/PQ.md` | `367,119`, `370K` |
| Signatures per key | 130,687 (people), 33,981,680 (automated) | Repo, Dec 14, under audit. Was 340,000 / 32.61M. Going 10x over only drops security from about 160 to about 144 bits (Vitalik, Dec 14). | repo README, magicians 30776 | `32.61 million` |
| Signatures per key, in EIP-8141 text | 340,000 / 32,610,000 | Aligned Dec 11, behind the repo since Dec 14 | EIP-8141 | |
| Security level | 159-bit (20-byte hashes). Called "160". | Repo, Dec 14. Vitalik proposes 160 bits as the long-term level for all of Ethereum. ACDT #106 had picked 144 over 160 on Dec 7. ACDT #107 (Dec 14): Kev called 160 "the new standard for the Ethereum protocol"; Vitalik: "tentative soft consensus". Nobody objected; no formal decision. | repo README, magicians 30775 | `143-bit` |
| Check cost, built in | 21,200 gas (830 Keccak permutations) | Draft. Was 13,200 before Dec 11. | EIP-8141 | `13,200` |
| Signing hash for leanSPHINCS, in EIP-8141 text | 40 bytes of SHAKE256 (FIPS 202). The 32-byte hash is its first 32 bytes, so it is no longer plain Keccak-256. `TXPARAM` no longer returns either hash; code asks for "a signature over this transaction" with an all-zero message. | Draft text since Dec 17 ([EIPs #12954](https://github.com/ethereum/EIPs/pull/12954), [#12958](https://github.com/ethereum/EIPs/pull/12958)). 40 bytes since Dec 15 (#12931). | EIP-8141 | `Keccak sponge` |
| Verify gas cap for the public mempool | 100,000 | Staying for now | EIP-8141, PQ-EL #1 | |

## Cost of a send

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| PQ send, old 7,740-byte signature | about 516,000 gas (Ethlabs measured 518,881) | No longer the EIP's set | PQAI-Accounts README | `520K` |
| PQ send, 5,646-byte signature | about 290,000 gas. Was about 384,000. | EIP-8141's own figure since Dec 19: signature bytes at 48 gas, base cost 9,000. | EIP-8141 | `384,000`, `384K` |
| PQ send, 6,772-byte signature | about 345,000 gas. Was about 456,000. | My arithmetic, Dec 19, from the EIP's new rules. Only if EIP-8141 follows the repo ([EIPs #12932](https://github.com/ethereum/EIPs/pull/12932), open). | EIP-8141 rules, repo sizes | `456,000`, `456K` |
| Price of signature bytes | 48 gas per byte (`PROOF_FLOOR_GAS_PER_BYTE`), for proofs checked by the two built-in verifiers only. Everything else stays at 64. Until aggregation (EIP-8288). | In the EIP text since Dec 19 ([EIPs #12919](https://github.com/ethereum/EIPs/pull/12919)). Interop plan of Dec 17. Benchmarks on devnet-1. | EIP-8141 | `Not in the EIP yet` |
| Frame transaction base cost | 9,000 gas (`FRAME_TX_INTRINSIC_COST`). Was 12,000. The 3,000 for one ECDSA check is now paid in the proof frame instead. | In the EIP text since Dec 18 ([EIPs #12966](https://github.com/ethereum/EIPs/pull/12966)). Provisional, to be benchmarked. | EIP-8141 | |
| ECDSA send as a frame transaction | about 24,000 gas. Was about 27,000 before the base cost fell to 9,000. | My arithmetic | EIP-8141 | `27,000` |
| PQ send through ERC-4337 today | 339,190 gas (7,740-byte set) | Measured by Ethlabs | PQAI-Accounts README | |
| Aggregated (EIP-8288) | 33,000 gas per signature plus base costs | Draft, not in Hegotá | EIP-8288 | |
| `ecRecover` after EIP-8151 | 5,900 gas cold, 3,000 warm (3,000 today). Base cost lowered to 2,800. | Draft text since Dec 15 ([EIPs #12854](https://github.com/ethereum/EIPs/pull/12854)) | EIP-8151 | `6,100`, `3,200 warm` |
| Vouch for one old signature | VOUCH instruction, EIP-8565: opcode `0xa5`, 100 gas. Lasts the whole transaction, across frames. Replaces the transient-storage slot. | Draft, merged Dec 18 ([EIPs #12965](https://github.com/ethereum/EIPs/pull/12965)). In the devnet-1 draft. | EIP-8565 | |

## Validators

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| leanXMSS signature | 2,264 bytes at 160-bit. Was 1,894 at 144-bit (calls said "1.8 KiB"). | EIP-8483 text, Dec 17 | EIP-8483 | `1,556` |
| leanXMSS public key | 40 bytes. Was 36. | EIP-8483 text, Dec 17 | EIP-8483 | |
| Registration request | One 80-byte field: PQ data, or zeros plus a target validator's BLS key to ask for consolidation | Decided at PQ-CL #10 (Dec 15); in the EIP since Dec 14 (EIPs #12927) | PQ-CL #10, EIP-8483 | `72 bytes:` |
| leanXMSS key lifetime | 2^32 slots, single tree | Decided for devnets | PQ-CL #7 | |
| Who can register | `0x01` and `0x02` validators. `0x00` must convert first. | Draft text since Dec 14 (EIPs #12861). Was `0x02` only. | EIP-8483 | |
| Registration fee | Fixed 0.0005 ETH per request, before and after the fork | Kept at PQ-CL #11 (Dec 18). An analysis there put the best fee at 0.003 ETH; not adopted. May come back Dec 22. | EIP-8483, PQ-CL #11 | `then a moving fee` |
| Registration contract addresses | Validator `0x8874C93c00294137fc7f76089058d1cdf40A8483`, builder `0xB02e5E352e1aBbD14eBB6968110CAc90270b8483`, leanXMSS verifier `0x0435CdB9d078c10dD7bf49838f916C1A260c8483` | Draft text since Dec 18 ([EIPs #12962](https://github.com/ethereum/EIPs/pull/12962)). The live devnet-0 uses the earlier contract. | EIP-8483 | |
| Attester slashings | Off from Glamsterdam (Jan 26) until Izar. Blocks with one are invalid. Proposer slashings stay. | Agreed at PQ-CL #11 (Dec 18), to be ratified on the next consensus call. In EIP-8560 ([EIPs #12982](https://github.com/ethereum/EIPs/pull/12982), merged). Was a cap of one validator per slashing. | PQ-CL #11, EIP-8560 | |
| Registration proof | leanXMSS signature at any leaf | Draft text. Contract bytecode fixed to match on Dec 14 (EIPs #12925). | EIPs #12923 (Dec 13) | `first one-time slot` |
| Unregistered at the switch | Exited. Withdrawal delay 16,384 epochs, about 73 days. | Breakout design | PQ-CL #2 | `72 day` |
| `0x00` validators left | about 9,200 (Aug 2026), roughly 300,000 ETH | | EIP-8365, EIP-8433 | |
| Attesters without aggregation | 4,000 to 16,000 | Estimate | ACDC #193 | |

## Migration

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| Retire-the-key EIP | EIP-7851 SETSELFDELEGATE. Scheduled for Hegotá on Dec 17, straight from declined. Since Dec 17 the text also lets a new contract run it in its constructor, so an account can start life with no ECDSA key. | Decided. Constructor rule is draft text ([EIPs #12947](https://github.com/ethereum/EIPs/pull/12947)). | ACDE #251, EIP-7851 | `Still formally declined` |
| `ecRecover` change | EIP-8151, scheduled for Hegotá on Dec 17 | Decided | ACDE #251 | |
| leanSPHINCS seed phrase | 24 words → SLIP-0010 hardened, path `m/44'/1272979177'/account'/0'/index'` | Merged in the lean-sphincs repo Dec 18. No wallet ships it yet. | [lean-sphincs #117](https://github.com/ethereum/lean-sphincs/pull/117) | |
| Default account address | Existing EOA: keeps its address. New account: `CREATE2` address from the PQ key via the EIP-7997 factory, same on every chain. Key in storage at `KEY_SLOT`; account delegates to `0x8141`. | In the EIP text (merged Dec 21) | EIP-8141, EIPs #12975 | Not derived from the PQ key (Dec 19) |
| Disabled-key code prefix | `0xef0101` | Draft | EIP-7851 | |
| Opcode | `0xA7`, provisional. EIP-8298 claims the same. | Open | devnet spec | |
| Permit tokens that still accept the old key | 359 of 406 | Third-party census, Dec 6 | ethresear.ch 26358 | |

## BN254

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| Status of the curve | "Treat as insecure." No break shown. | EF statement, Dec 6 | EF blog | `considered broken`, `BN254 is broken` |
| Tornado Cash balance | $398.7M on Dec 10 ($443.8M on Dec 7) | Moves daily | ETHBEAT | |

## Things that were wrong before

These phrases should not come back.

| Fact | Value | Status | Source | Old values |
|---|---|---|---|---|
| Ledger signing time | Modelled 18–29 s, nothing measured on current parameters | | PoC README | `14 seconds` |
| XRPL scheme | Not chosen | | XRPL Foundation | `ML-DSA-44 leading` |
| EIP-8479 | Open pull request, not merged | | EIPs #12604 | `Draft. Planned for Izar` |
| ERC-8291 | Open pull request in the ERCs repo | | ERCs #2362 | `EIP-8291` |
| Coinbase 2027 goal | "As close to 100% as possible" | | Coinbase | `all by end of 2027` |
