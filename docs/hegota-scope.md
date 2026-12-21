# Hegotá scope after ACDE #251

*As of 2026-12-17; EIP text changes to Dec 19 added on Dec 19. ACDE #251 met on Dec 17 and settled most of the execution scope ([agenda](https://github.com/ethereum/pm/issues/2336), [recording](https://youtube.com/watch?v=5zvvIdZe5fw)).*

*Source note: written from my own machine transcript of the recording, then checked on Dec 17 against [Forkcast](https://forkcast.org/calls/acde/251/)'s transcript, chat and decision list (`sources/calls/acde/2026-12-17_251/`). Times in brackets point into the YouTube recording; Forkcast's timestamps run about three minutes later.*

## Short version

- **In:** frames (EIP-8141), key registration (EIP-8483), retire-the-old-key (EIP-7851), the `ecRecover` change (EIP-8151), and a reserved opcode (EIP-8163).
- **Out:** 20 EIPs declined in one batch, plus RESERVOIR, CALLSTATUS and EIP-8148.
- **Left open until Dec 29 at the latest:** whether to add any signature scheme next to leanSPHINCS, a Keccak-f[1600] opcode (EIP-8563), and SELFDESTRUCT. **Update Dec 21 (ACDT #108):** devnet-1 drops the frame SELFDESTRUCT ban and uses EIP-4758 instead.
- **Since the call (Dec 17–19):** the EIP texts took most of the interop decisions. See [EIP text changes](#eip-text-changes-dec-1719).
- **The order of attack, from the call chat (Vitalik):** BN254, then BLS12-381, then secp256k1. "CL ASAP is the main conclusion."
- **Spec freeze** is the aim for the next ACDE, Tuesday Dec 29. No mainnet date was set.

## Scheduled

| EIP | What | Decision on Dec 17 |
|---|---|---|
| 8141 | Frame transactions, leanSPHINCS in PROOF frames | Stays scheduled. Headliner. |
| 8483 | Register a PQ validator key | Stays scheduled |
| 7851 | SETSELFDELEGATE, retire the old key | **Moved from declined straight to scheduled.** Ben Adams, champion of the rival EIP-8298, supported it. [0:37] |
| 8151 | `ecRecover` stops working for migrated accounts | **Scheduled**, no objection. The chair: start here if you want to know how the fork affects your app. [0:38] |
| 8163 | Reserve the EXTENSION opcode | Scheduled. Informational; nothing to implement. [0:39] |

The consensus side was settled at ACDC #193: EIP-8365 and EIP-8015 are scheduled too.

## Declined

All in one batch at the end of the call [1:21–1:41].

| EIP | What |
|---|---|
| 8250 | Keyed nonces |
| 8272 | Recent roots |
| 7906 | Transaction assertions |
| 8298 | SETCODEFROM |
| 8360 | TCREATE |
| 3298 | Remove storage-clear refund |
| 5920 | PAY opcode |
| 7668 | Remove bloom filters |
| 7709 | BLOCKHASH from storage |
| 7979 | Call and return opcodes |
| 8077 | Announce transactions with nonce |
| 8131 | Transaction content floor |
| 8253 | Bump nonce of zero-nonce accounts |
| 8279 | Block access list byte floor |
| 1930 | Gas-guaranteed call variants |
| 7907 | Meter contract code size |
| 8173 | EVM control flow (informational). Read out in the batch; not in Forkcast's list of 19. |
| 8368 | A gas recalibration (title unclear in the audio) |
| 8372 | Normalized state gas limit |
| 8555 | State gas refill on SELFDESTRUCT |

Also declined:

- **EIP-8455 RESERVOIR and EIP-8456 CALLSTATUS.** To be looked at again for Izar. [1:19]
- **EIP-8148 custom sweep threshold.** Expected back in Izar, maybe in a cut-down form: set the threshold when registering PQ material or creating a validator. [0:18–0:21]

Keyed nonces and recent roots got no promise for later. The chair said many of these EIPs will "most likely" come in the fork after, through a separate scoping process.

## Left open

Marked "proposed", with the default stated for each.

| Item | Default | What is open |
|---|---|---|
| SLH-DSA verifier ([EIPs #12945](https://github.com/ethereum/EIPs/pull/12945)) | Out | The chair asked for an answer early next week. Forkcast records one final round on Dec 29. |
| ML-DSA-44 verifier | Out | Same |
| P-384 / P-521 verifier ([EIPs #12955](https://github.com/ethereum/EIPs/pull/12955)) | Out | Same |
| Keccak-f[1600] opcode, EIP-8563 | In | Gas numbers due on its pull request before Dec 29 (Kev, Sirius, Nico). Not in devnet-1. |
| 4758 Deactivate SELFDESTRUCT | In devnet-1 (ACDT #108, Dec 21) | Replaces the frame ban. Formal scheduling at ACDC or ACDE. See below |
| 8116 Replace cumulative receipt fields | Out | Frames may need a receipt change anyway |

### Other signature schemes

The question: should the protocol check any scheme other than leanSPHINCS natively, so it is cheaper? Any scheme already works as a contract verifier. This is only about gas. [0:40–1:18]

- **Matt (lightclient), for:** wants at least one NIST scheme for institutional users.
- **Circle (Mira Belenkiy), for:** needs ML-DSA-65 for regulatory reasons. HSMs take "three to five years" to support a new scheme, so only SLH-DSA or ML-DSA are realistic for them soon. If nothing is built in, they want at least an audited SLH-DSA contract. [0:49, 1:01]
- **Vitalik, against:** a built-in verifier stays forever, and the benefit is short. Aggregation (EIP-8288) is "months" away and supports every scheme with no signature bytes on chain. Users would migrate twice. He prefers a Keccak-f[1600] opcode, which makes any Keccak-based scheme cheap in the EVM. [0:46, 0:58]
- **Nico, against:** an SLH-DSA contract verifier is about 300K gas. That is two to three times a leanSPHINCS send. HSM owners can pay that. HSMs will not support leanSPHINCS, but hardware wallets should. [1:05–1:09]
- **Antonio Sanso, against lattice for now:** wait until the cryptanalysis settles. [1:10]
- **The chair:** Ethereum still recommends caution on ML-DSA. The question is only whether to help users who already chose it. [1:11]

Outcome: all three verifiers default out, the opcode defaults in, and the call asked for cost numbers before next week. Anyone who needs one of these was asked to say so now.

### SELFDESTRUCT

- The frames spec makes SELFDESTRUCT **revert inside a frame transaction**. Old-style transactions are unchanged. The reason given is replay attacks in frames. [1:27]
- Jochem Brouwer: making an opcode revert has never been done and is "very destructive". He would sooner deactivate it for all transactions. Maria Silva: the decision felt rushed. [1:30, 1:37]
- The chair wanted this pulled into its own EIP so app developers see it. No support. It stays inside EIP-8141.
- EIP-4758 stays "proposed" as a fallback until everyone agrees the frames behaviour is safe.

**Update Dec 21 (ACDT #108): the ban is dropped for devnet-1; EIP-4758 goes in.** Jochem Brouwer's proposal, no objection. SELFDESTRUCT then only sends the balance, in every transaction, so frames can't be replayed. The ban had also blocked sending ETH without running the receiver's code (about 89% of live uses; Solady's force-send fallback relies on it). Cost: contracts that self-destruct and redeploy at the same address break in Hegotá; TCREATE is not coming this fork. The EIP text still has the ban until a PR lands. From my own transcript, [recording](https://youtube.com/watch?v=3aVP708fl0w) [0:45–1:08].

## Decisions from the Berlin interop

Matt (lightclient) read a decision log from three days of in-person work. Pull requests are still landing. [0:23–0:28]

| Topic | Decision |
|---|---|
| Default account | A real, simple account for all users, not only a migration step. Users can delegate to it to turn off their ECDSA key. |
| ERC-1271 | Tentative. Left out of the first EIP text ([EIPs #12975](https://github.com/ethereum/EIPs/pull/12975)). |
| Proof frame | Usable with the default account |
| Keystore | Used in the public mempool if all teams support it. Whether the default account uses it is open. |
| Signature bytes | Lower the floor to 48 or 50 gas per byte. A leanSPHINCS send drops from about 450K gas to about 300K. |
| Base cost | 9,000 gas proposed for a frame transaction. Needs benchmarks. |
| Signing hash | 40 bytes, to match 160-bit security |
| Transaction ID | The signing hash becomes the ID users see. The witness can be altered without changing the transaction. |
| Encoding | devnet-1 uses SHAKE256 with 40-byte output over RLP. RLP or SSZ is decided at the next ACDE. |

**Update Dec 18:** Derek Chiang (Ethlabs) [describes the default account](../sources/tweets/2026-12-18-decentrek-default-account-custodians.md) as the logic an account with no code runs when it sends a frame transaction. It checks signatures with whatever schemes the chain supports, so leanSPHINCS with no contract code. Accounts can be existing EOAs (after EIP-7851) or new "empty accounts" made through CREATE2 factories, so no ECDSA key at all. It supports SETSELFDELEGATE, so a user can move to a full smart account later. The same address on chains without frames is unsolved; a cross-chain wrapper is being built. His reading, not the EIP text yet.

**Update Dec 19: the written log and the EIP text.** Matt published the [Eisblume decision log](https://hackmd.io/@matt/eisblume-decision-log) ([copy](../sources/interop/eisblume-decision-log.md)), with notes added Dec 17 from the recordings. His EIP change for the default account is [EIPs #12975](https://github.com/ethereum/EIPs/pull/12975) (open, Dec 17). What they say, beyond the table above:

- **The default account does not make an address from the PQ key.** "PQ key lives in storage (or the keystore), never in code; default code does not derive the address from the key." So there is no true leanSPHINCS EOA. You get there from an EOA (EIP-7851) or a contract that calls SETSELFDELEGATE in its constructor, which is now allowed, with the public key in the initcode so the address follows from it.
- **How it works in the EIP text:** an account delegates to a reserved address, `0x8141`, which holds no code. The protocol then checks the key in the account's storage at a fixed slot (`KEY_SLOT`): verifier address plus key, the full 40-byte leanSPHINCS key in two slots. A new set-key step turns ECDSA off and sets or rotates the key. Set-delegate still moves the account to a wallet's code later.
- **No way back to ECDSA** once the key is off.
- **ERC-1271 and the token receiver hooks** are left out of the PR "since those are still tentative".
- **Keystore:** "broadly support" means wallets covering about 80% of users (about three wallets). The wallet group has 1–2 weeks to present in-account vs keystore. The key layout is standardized either way.
- **Public mempool, first version:** only transactions where the sender pays its own gas. Paymasters and deployments during validation are out of the public mempool, not out of the protocol ([EIPs #12991](https://github.com/ethereum/EIPs/pull/12991), open Dec 19).
- **EIP-8151:** ships with a VOUCH opcode ([EIPs #12965](https://github.com/ethereum/EIPs/pull/12965), merged).
- **Working timeline:** Hegotá at the end of Q1 2027, client release cut in early February. A working plan, not a call decision.

**The debate, Dec 19:** Ryan McOso (MetaMask) [says](../sources/tweets/2026-12-19-mcoso_-leansphincs-eoa-address.md) the default account is "not really an improvement" without seed phrase → leanSPHINCS key → address in the protocol. The log above says no to that for now. Derek Chiang has said in public that the account still needs an EOA or a factory to exist.

**Update Dec 21: the text is merged, and Toni's write-up goes further.** Two things landed the same morning, and they don't fully agree.

*The EIP text* ([EIPs #12975](https://github.com/ethereum/EIPs/pull/12975), merged Dec 21; read from `eip-8141.md` the same day):

- Key in the account's own storage at `KEY_SLOT`, as above. No keystore.
- **A new account's address does follow from its PQ key**, through a factory. Initcode writes the key and runs `SETSELFDELEGATE(0x8141)`; it is deployed with the EIP-7997 `CREATE2` factory and a fixed salt. The address commits to the key, is the same on every chain with that factory, and can receive funds before it exists. No ECDSA key is ever made. This answers much of McOso's objection, though not in the protocol itself.
- That first transaction deploys during validation, so it can't use the public mempool. Later ones can.
- **No ERC-1271, no NFT receiver hooks.** A call to the account runs empty code. A safe transfer of an ERC-721 or ERC-1155 to it reverts.

*Toni Wahrstätter's post* ([ethresear.ch 26495](https://ethresear.ch/t/26495), Dec 21, [saved](../sources/forums/ethresear.ch-26495.md); widely shared on X). Thanks lightclient, Derek, Vitalik and Mislav. He says the default-code parts are "sketches, as there aren't PRs for these changes yet."

- **Migration is one transaction, five frames:** old key proves (frame 0), new leanSPHINCS key proves (1), default code approves (2), the account writes its key row (3), set-delegate to `0x8141` (4). Both keys sign the full signing hash. Frames 3 and 4 are atomic, so the account can't end up with ECDSA off and no key. Same address, balances, history.
- **The key goes in the Keystore**, a shared contract (ERC draft) with one row per key naming its verifier. The merged text says account storage instead.
- **The default code is planned to answer ERC-1271 and to vouch**, both in the account's own transaction and when a relayer calls it with a PROOF frame over the exact `(hash, v, r, s)`. So `permit`, ERC-3009 and Permit2 would keep working. Not in the text.
- New accounts: same `CREATE2` path as the text.
- Size: leanSPHINCS proof about 6.7 kB; a whole ECDSA transfer as a frame transaction about 260 bytes. EIP-8288 aggregation won't ship in Hegotá; "possibly already in I\*".

**Two more drafts, Dec 20,** from Alex Forshtat, both marked early WIP and partly AI-written by him: a [smart-account-like default account](https://github.com/ethereum/EIPs/pull/12993) (ERC-1271, NFT hooks, keystore, optional 2-of-2 ECDSA + leanSPHINCS) and an [EOA-like one](https://github.com/ethereum/EIPs/pull/12997) (reports zero code to contracts so they take the EOA path, VOUCH only, key in `KEY_SLOT`).

**Open question raised in the first reply** (TMerlini, Dec 21): once ECDSA can be forged, an attacker can send the same five frames with their own PQ key and take any account that hasn't migrated. Stop ECDSA-authorized migrations at some date, or allow them only to a key committed earlier? He points to ERC-8373 (draft). No answer yet.

A worry raised: the 40-byte hash may break tools. Matt's answer: only wallets use the signing hash, and the RPC hash stays 32 bytes. Outreach is still needed. [0:29–0:31]

## EIP text changes, Dec 17–19

*Read from the EIP texts on Dec 19 (copies in `sources/eips/`) and the merged pull requests. All drafts.*

| Change | EIP | Pull request | Status |
|---|---|---|---|
| Signing hash is 40 bytes of SHAKE256 (FIPS 202). The 32-byte hash is its first 32 bytes, no longer Keccak-256. | 8141 | [#12954](https://github.com/ethereum/EIPs/pull/12954) | Merged Dec 17 |
| `TXPARAM` no longer returns the signing hash. Code asks for a signature over this transaction with an all-zero message of 32 or 40 bytes. | 8141 | [#12958](https://github.com/ethereum/EIPs/pull/12958) | Merged Dec 17 |
| SELFDESTRUCT reverts inside frame transactions, at any depth, even to send ETH | 8141 | [#12946](https://github.com/ethereum/EIPs/pull/12946) | Merged Dec 17. Dropped for devnet-1 in favour of EIP-4758 (ACDT #108) |
| Base cost 9,000, down from 12,000. The 3,000 for one ECDSA check moves into the proof frame. | 8141 | [#12966](https://github.com/ethereum/EIPs/pull/12966) | Merged Dec 18. To be benchmarked. |
| Data cost does not count against the 100,000 verify cap | 8141 | [#12617](https://github.com/ethereum/EIPs/pull/12617) | Merged Dec 18 |
| Signature bytes for the built-in verifiers cost 48 gas a byte, not 64. The EIP's own figure: a leanSPHINCS send drops from about 380,000 to about 290,000 gas. Biggest possible block grows about 3%. | 8141 | [#12919](https://github.com/ethereum/EIPs/pull/12919) | Merged Dec 19 |
| SETSELFDELEGATE allowed in a constructor: a new account can start with ECDSA off | 7851 | [#12947](https://github.com/ethereum/EIPs/pull/12947) | Merged Dec 17 |
| VOUCH instruction (`0xa5`) replaces the transient-storage vouch | 8565 (new) | [#12965](https://github.com/ethereum/EIPs/pull/12965) | Merged Dec 18. In devnet-1 "for now" (ACDT #108) |
| Two-part mempool limit and the canonical paymaster rule dropped | 8151 | [#12967](https://github.com/ethereum/EIPs/pull/12967) | Merged Dec 17 |
| Contract addresses set, verifier split into its own contract | 8483 | [#12962](https://github.com/ethereum/EIPs/pull/12962) | Merged Dec 18 |
| 160-bit leanSPHINCS (6,772 bytes, 40-byte key and message) | 8141 | [#12932](https://github.com/ethereum/EIPs/pull/12932) | **Open** |
| Default account with the key in storage | 8141 | [#12975](https://github.com/ethereum/EIPs/pull/12975) | **Merged Dec 21** |
| Public mempool v1: self-paying senders only | 8141 | [#12991](https://github.com/ethereum/EIPs/pull/12991) | **Open** |
| The 32-byte signing hash as the transaction ID users see | 8141 | [#12974](https://github.com/ethereum/EIPs/pull/12974) | **Closed unmerged.** The text still hashes the signatures into the ID. An older alternative, [#12882](https://github.com/ethereum/EIPs/pull/12882), is open. The devnet-1 draft still lists it. |
| SSZ encoding | 8141 | [#12845](https://github.com/ethereum/EIPs/pull/12845) | Open. Decided Dec 29. |
| A "forward compatibility" list of what later forks may change (gas numbers, frame limit, encodings, default account) | 8141 | [#12984](https://github.com/ethereum/EIPs/pull/12984) | Open |
| State gas replaced by reservoir gas | 8141 | [#12981](https://github.com/ethereum/EIPs/pull/12981) | Open, "draft draft" (Jochem Brouwer). Not devnet-1; looked at for devnet-2 (ACDT #108) |

So the "Interop" table above is now mostly in the text. The ID question and the 160-bit set are not.

## Devnets

- **hegota-devnet-1:** cut Dec 21, launch Dec 21–23 ([draft spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-1), read Dec 19). 160-bit leanSPHINCS and leanXMSS, so validator keys are regenerated. It carries all the changes in the table above, including the open pull requests, plus VOUCH and EIP-8163. It proposes 23,500 gas to check a 160-bit leanSPHINCS signature. Not in it: SSZ, the Keccak-f opcode, the keystore. [0:23, 0:34]
- **hegota-devnet-2:** would take any verifier or opcode approved next week.

## Timing

- **Spec freeze:** aimed for the next ACDE, moved to Tuesday Dec 29. "This cannot be guaranteed." [1:37]
- **Mainnet:** no date or month set on this call.
- **Justin Drake** opened with a warning: the cryptanalysis is moving daily, and it may make sense to put the consensus layer ahead of the execution layer. He hoped for more clarity by the end of the week. Asked if Hegotá might ship without frames, he said swapping the order is "one possible outcome". Potuz disagreed: the two are separate work, and the consensus fork needs Hegotá's key registration first. No decision. [0:04–0:09]
- **In the call chat, at the same time:** Vitalik gave "the hierarchy of attackability": "bn128 > bls12_381 > secp256k1 > r1", and "CL ASAP is the main conclusion". Parithosh summed it up: "New info is that CL > EL & BLS > k1 in terms of criticality of fixing." CPerezz said BN254 "sits at 69 bits atm with the autoresearch done"; lightclient replied he had heard that research "wasn't actually correct". These are chat lines. No method or paper was linked except [a post by Antonio Sanso](https://x.com/asanso/status/2133564920021020885), which I have not read.
- **Ideas floated in chat, none decided:** turn slashing off now, move Glamsterdam earlier, ship key registration with Glamsterdam or in a stripped-down Hegotá. Several people objected to reopening Glamsterdam.

## The checklist from before the call

1. **Each EIP:** see the tables above.
2. **Was the EIP-7851 decline reversed?** Yes, in one step, with no objection. Later in the call people said this should stay rare.
3. **EIP-8151:** scheduled. Gas changes come with devnet-1.
4. **Date:** none.
5. **Do dropped EIPs carry over?** Not answered. A decline now means: only revived for a strong reason.
6. **Keyed nonces and recent roots:** declined, no promise.
7. **Forkcast's decision list:** matches the tables above, except that it lists 19 declined EIPs in the batch, not 20.

## Next

| Date | What |
|---|---|
| Dec 18 | PQ-CL #11. Done: attester slashings off until Izar, to be ratified ([calls](calls.md)). |
| Dec 22–24 | hegota-devnet-1. Spec release Dec 21–22, launch mid-week (ACDT #108) |
| Dec 28 | ACDT #109 |
| Dec 22 | ACDC #194 and PQ-CL #12, both listed at 14:00 UTC |
| Dec 29 | ACDE #252 ([pm #2353](https://github.com/ethereum/pm/issues/2353)). Spec freeze aimed. RLP or SSZ. Final round on the extra verifiers and EIP-8563. |
