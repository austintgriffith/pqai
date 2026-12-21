# Index

Read this first, every session. It says what is known and where it lives. Last updated 2026-12-21, after ACDT #108, the default account merging into EIP-8141, and Toni's account post.

Keep it short. When a fact here changes, change it here and in the doc it points to.

## Session start

1. `python3 tools/whats_new.py` — syncs calls and reports everything that changed since the last look. Read the new entries in `sources/calls/INDEX.md`. Run with `--save` once the changes are in the docs.
2. Check the private index (`private/INDEX.md`) and Austin's recorded calls for new PQ meetings.
3. Fold anything new into `docs/`, update this file and `FACTS.md`, run `python3 tools/check_docs.py`, commit.

## The state of things (2026-12-19)

| Topic | Now | Source | Detail |
|---|---|---|---|
| Glamsterdam | Mainnet Jan 26, 2027, confirmed Dec 17. No PQ content. | ACDE #251 | `docs/forks.md` |
| Hegotá | PQ only. Execution scope mostly settled Dec 17. Spec freeze aimed for Dec 29. No mainnet date; target said at ACDT #108 is March, release candidates early February. Justin Drake warned the consensus layer may have to go first; Vitalik in the call chat: BN254 is most attackable, then BLS12-381, then secp256k1, "CL ASAP". | ACDE #251 | `docs/hegota-scope.md` |
| Hegotá: in | Frames EIP-8141 with leanSPHINCS, EIP-7851 retire the old key, EIP-8151 ecRecover, EIP-8483 validator key registration, EIP-8163, EIP-8365, EIP-8015. All scheduled. | ACDE #251, ACDC #193 | `docs/hegota-scope.md` |
| Hegotá: out | 20 EIPs declined Dec 17, including keyed nonces, recent roots, transaction assertions, SETCODEFROM. Also EIP-8148, RESERVOIR, CALLSTATUS. Earlier: FOCIL, EIP-8334, 8383, 8411. | ACDE #251, ACDC #193 | `docs/hegota-scope.md` |
| Hegotá: open | A second signature scheme (SLH-DSA, ML-DSA, P-384/521): default out, final round Dec 29. Circle asked for ML-DSA-65. A Keccak-f[1600] opcode (EIP-8563): default in. SELFDESTRUCT: ACDT #108 (Dec 21) dropped the frame ban for devnet-1 and put in EIP-4758 (SELFDESTRUCT only sends the balance; ephemeral contracts break). Formal scheduling pending. VOUCH in devnet-1 "for now". Reservoir gas in frames and the SSZ tree hash wait for devnet-2. Which hash is the transaction ID: the change to the signing hash was closed unmerged. | ACDE #251, ACDT #108, EIPs #12946, #12974 | `docs/hegota-scope.md` |
| EIP-8141 text, Dec 17–19 | Signing hash is 40 bytes of SHAKE256, not Keccak. `TXPARAM` no longer returns it. Base cost 9,000 (was 12,000). Built-in verifier signature bytes 48 gas (was 64). Still on the 5,646-byte set; the 160-bit change is an open PR. | EIPs #12954, #12958, #12966, #12919 | `docs/hegota-scope.md` |
| Default account | A simple account for all users. Runs no contract code: it delegates to `0x8141` and the protocol checks the key in its storage (EIPs #12975, **merged Dec 21**). An EOA moves in with one transaction and keeps its address. A new account gets an address from its PQ key through the EIP-7997 `CREATE2` factory: same on every chain, can receive funds first, no ECDSA key ever. The text has no ERC-1271 and no NFT hooks. Toni's Dec 21 post (widely shared) plans ERC-1271 and vouching in the default code and puts the key in the shared Keystore; no PRs for that yet. Two rival drafts from Forshtat (Dec 20). Open: who can migrate an account once ECDSA is forgeable. RLP or SSZ decided Dec 29. | EIP-8141, ethresear.ch 26495 | `docs/hegota-scope.md` |
| `ecRecover` change | EIP-8151 gas lowered Dec 15: 3,000 warm, 5,900 cold. The vouch is now its own instruction, VOUCH (EIP-8565, Dec 18). Relayed `permit` reverts for a migrated payer on devnet-0; ERC-1271 paths work. Fixes for the relayed case are drafts. | EIPs #12854, #12965, magicians 30787 | `docs/ecrecover-impact.md` |
| Killing the old key | EIP-7851 SETSELFDELEGATE, scheduled Dec 17. Since Dec 17 a new contract can run it in its constructor, so an account can start with no ECDSA key. EIP-8298 SETCODEFROM declined. | ACDE #251, EIPs #12947 | `docs/tech.md` |
| Izar (was I\*) | Consensus fork. Validators move to leanXMSS. Path not chosen: pq-gasper or pq-orbit; orb-devnet-0 live since Dec 17. Headliner decided in January. EF calendar: April 2027 if pq-orbit, August if pq-gasper. | ACDC #193, EF plan page | `docs/forks.md` |
| Slashing | Attester slashings off from Glamsterdam until Izar; proposer slashings stay. Agreed at PQ-CL #11 (Dec 18), to be ratified Dec 22. Registration fee kept at 0.0005 ETH. | PQ-CL #11, EIP-8560 | `docs/calls.md` |
| leanSPHINCS | Repo moved to 160-bit on Dec 14: 6,772-byte signature, 40-byte key, 130,687 signatures per key. EIP-8141 still has the Dec 11 set (5,646 bytes, 21,200 gas to check); devnet-1 draft proposes 23,500 for the new set. Under audit; scope widened Dec 18 to quantum and multi-user security. | `ethereum/lean-sphincs` #90, EIPs #12912 | `docs/implementations.md` |
| Cost per send | About 290K gas for a PQ send under the EIP-8141 text of Dec 19 (signature bytes at 48 gas, base 9,000; the EIP's own figure). About 345K if it follows the repo to 6,772 bytes. The signature's bytes are the cost, not the check. Not measured on a devnet yet. | EIP-8141, EIPs #12919, my arithmetic | `docs/tech.md` |
| Security level | Vitalik proposes 160 bits for all of Ethereum, over time (Dec 14). leanSPHINCS and leanXMSS first, leanVM next (192-bit field). ACDT #106 had picked 144. ACDT #107 (Dec 14): called "the new standard", "tentative soft consensus", no objection, no formal decision. | magicians 30775, ACDT #107 | `docs/tech.md` |
| leanXMSS | 2,264-byte signatures and 40-byte keys at 160-bit (EIP-8483, Dec 17). Without aggregation, 4K–16K attesters. | EIP-8483, ACDC #193 | `docs/tech.md` |
| Accounts today | Two no-fork options: a leanSPHINCS smart account, or the Bunker Mode Account. Neither audited. | public repos | `docs/implementations.md` |
| Threat | Order of attackability stated on Dec 17 (Vitalik, ACDE #251 chat): BN254, BLS12-381, secp256k1. No method public. AI labs say models found weaknesses. EF says treat BN254 as insecure; no break shown. Tornado Cash holds about $399M (Dec 10). | Drake, EF | `docs/threat.md` |
| Wallets | leanSPHINCS seed-phrase recipe merged Dec 18 (SLIP-0010 path, lean-sphincs #117); no wallet ships it. ERC-8499 is being rebuilt on SatoshiLabs' SLIP-0027/0028 (draft, Dec 17); the two still differ. No wallet RPC, no hardware vendor shipping it. MetaMask promises a roadmap "over the coming months" (Dec 11) and asked for a keystore in EIP-8141 (Dec 15). Ansgar asks wallets to wait for the wallet standard; a canonical PQ account is being built. Safe's backend rejects signatures over 5,000 bytes. | lean-sphincs #117, ERC-8499, Safe issue | `docs/wallets.md` |
| Sign-in (SIWE) | Offline address recovery is wrong after migration: the old key still signs. Apps must check on chain. A wallet that answers ERC-1271 only with `HASCLAIM` cannot sign in; nothing specifies the fix. SIWE library update proposed for end of January. | Jalil Wahdat Dec 17, EIP-8141 | `docs/sign-in.md` |
| Custody | Nobody has announced PQ signing on Ethereum. MPC can't easily do hash-based signatures. Circle plans to freeze unmigrated USDC accounts at its switch and says it needs a NIST scheme; on Dec 17 Circle asked core devs for ML-DSA-65; built-in ML-DSA is default out, decided next week. | company posts | `docs/custody.md` |
| L2s | Each picked a different scheme. Sync-committee bridges have no plan. | L2 posts, EIP-8530 | `docs/l2s-bridges.md` |
| Other chains | Ethereum and Bitcoin hash-only; most others lattice. | pqtracker | `docs/other-chains.md` |
| Advice, per audience | Under ~$10M: do nothing. Custodians: move off exposed keys in 8–12 weeks. `0x00` validators: convert now. Table of who does what, when. | Drake Dec 3, EF, EIPs | `docs/who-does-what.md` |

## Next dates

| Date | What |
|---|---|
| Dec 22–24 | hegota-devnet-1: spec release Dec 21–22, launch mid-week. 160-bit sets, SHAKE256 hash, VOUCH, EIP-4758. |
| Dec 22 | ACDC #194, 14:00 UTC. A Tuesday; moved from Dec 24. Ratify attester slashings off. pq-orbit deep dive; it may be picked as Izar headliner if unanimous. |
| Dec 22 | PQ-CL #12 ([pm #2352](https://github.com/ethereum/pm/issues/2352)): same slot as ACDC #194. PQ-CL breakouts paused until Jan 5. |
| Dec 28 | ACDT #109, 14:00 UTC. |
| Dec 29 | ACDE #252, 14:00 UTC ([pm #2353](https://github.com/ethereum/pm/issues/2353)). A Tuesday. Spec freeze aimed. RLP or SSZ. Final round on extra signature verifiers and EIP-8563. |
| Jan 26, 2027 | Glamsterdam mainnet |

## Where things live

| File | What |
|---|---|
| `README.md` | Short version for a reader |
| `docs/what-is-pqai.md` | The term, the goal, the moving deadline |
| `docs/threat.md` | What is at risk and why now |
| `docs/forks.md` | Glamsterdam, Hegotá, Izar, J\* |
| `docs/ecrecover-impact.md` | What EIP-8151 breaks and what stays exposed without it, from the EF's chain analysis |
| `docs/hegota-scope.md` | What ACDE #251 decided: in, out, still open, and the interop decisions |
| `FACTS.md` | The key numbers and dates, one row each. Change here first. |
| `docs/frames.md` | Frames explained simply. Start here for EIP-8141. |
| `docs/leansphincs.md` | leanSPHINCS explained simply. Start here for the account signature. |
| `docs/leansphincs-video.md` | Outline and analogy for a 90-second leanSPHINCS explainer video |
| `docs/tech.md` | Schemes, EIP table, seed phrase to PQ key, glossary |
| `tools/check_docs.py` | Flags broken links and old values listed in `FACTS.md` |
| `docs/implementations.md` | leanSPHINCS repo, Bunker Mode Account, Austin's builds |
| `docs/formal-checks.md` | TLA-ts model checks of wedgie.dev and Instant Wallet PQ code: 3 problems found, how; 2 fixed. Models in `tools/tla/`. |
| `docs/bn254.md` | Curve status, exposed apps, what replaces it |
| `docs/sign-in.md` | Sign-In with Ethereum after PQ: why offline checks break, how a PQ signature gets checked, what is open |
| `docs/wallets.md` | Seed-phrase standards, wallet RPC gaps, hardware and software wallet status |
| `docs/l2s-bridges.md` | Each L2's plan, rollup size problem, light clients and bridges, blobs |
| `docs/other-chains.md` | Bitcoin, Solana and the rest; hash vs lattice; NIST and regulators |
| `docs/custody.md` | Exchanges, custodians, stablecoin issuers: what each has said, and the MPC problem |
| `docs/who-does-what.md` | Users, wallets, exchanges, whales, stakers, core devs, app devs |
| `docs/calls.md` | Core dev calls digest: decided / agreed / open |
| `docs/research.md` | ethresear.ch and Ethereum Magicians posts digest |
| `docs/timeline.md` | Dated log, newest first |
| `docs/open-questions.md` | What is open, what I have not verified |
| `RESOURCES.md` | Every good source and what it is good for |
| `sources/calls/INDEX.md` | All 32 calls since Nov 10 with decisions. Transcripts next to it. |
| `sources/eips/` | Primary EIP texts, first fetched Dec 10, refreshed by `tools/whats_new.py --save` (last Dec 19; 8560 and 8565 added) |
| `sources/interop/` | Matt's Berlin (Eisblume) decision log, saved Dec 19 |
| `sources/forums/` | Full text of PQ forum threads, saved by `tools/whats_new.py` when it finds one |
| `sources/tweets/` | 26 full tweets and an index of 83 from the X search |
| `tools/sync_calls.py` | Pulls new call files, rebuilds the call index |
| `tools/whats_new.py` | One command: what changed since the last look. State in `sources/watch/`. |
| `private/INDEX.md` | Index of private material. Gitignored. Never copied to public docs. |

## Where to get the latest

| What | How |
|---|---|
| Core dev calls | `python3 tools/sync_calls.py` |
| Call agendas | `gh issue list --repo ethereum/pm` |
| Forkcast, everything else | `https://forkcast.org/llms.txt` |
| Forkcast PQAI plan, per audience | `https://forkcast.org/api/pqai.json` (copy of Dec 9 in `sources/forkcast/`) |
| Research | `python3 tools/whats_new.py` reads both forums: new threads by title or text, and new replies on threads the docs link to. Text lands in `sources/forums/`. |
| EIP text | `https://raw.githubusercontent.com/ethereum/EIPs/master/EIPS/eip-<n>.md` |
| Code | `ethereum/lean-sphincs`, `yoavw/bunker_mode_account`, `unattended-backpack/aseity`, `clawdbotatg/wedgie-pq` |
| X | Austin's browser, when he shares a tab |

## Not done

- Run `python3 tools/whats_new.py` (not run since Dec 21 morning) and fold changes into `docs/`.
- Read [EIPs PR #12993](https://github.com/ethereum/EIPs/pull/12993) (Forshtat, default account) and add it to the default account section of `docs/hegota-scope.md`.
- ACDC #194 is Dec 22, 14:00 UTC (on the calendar): transcribe and write it up the same day.
- Read [Antonio Sanso's post](https://x.com/asanso/status/2133564920021020885) that Vitalik linked in the ACDE #251 chat, when Austin shares an X tab. It may back the "BLS before secp256k1" order. Then update `docs/threat.md` and `docs/bn254.md`, which are still dated Dec 10.
