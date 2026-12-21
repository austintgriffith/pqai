# The core dev calls

*As of 2026-12-21. Covers Nov 16 – Dec 21, 2026. ACDT #108 (Dec 21) was written from my own transcript of the recording, before Forkcast published. Older calls are stale. ACDE #251 (Dec 17) was written from my own transcript of the recording and then checked against Forkcast's. PQ-CL #11 (Dec 18) was written from Forkcast's transcript and chat.*

Ethereum decides things on public calls. Every call gets an official transcript, chat log and AI-written summary within hours. This doc is the last month of those calls, boiled down to what matters for PQAI.

**Where this comes from:** the summaries (`tldr.json`, `key_decisions.json`) on [forkcast.org](https://forkcast.org/calls/). On Dec 10 every line here was checked against the stored transcripts and chats. Words in quote marks are the speaker's own. Still check the transcript before repeating something in public.

## The calls

| Call | When | Decides |
|---|---|---|
| **ACDE** (execution) | Thursdays, every other week | Execution-layer fork scope: transactions, EVM, accounts |
| **ACDC** (consensus) | Thursdays, the other weeks | Consensus-layer fork scope: validators, attestations |
| **ACDT** (testing) | Mondays | Devnets and whether a fork is on schedule |
| **PQ-EL breakout** | Tuesdays, new Dec 8 | Post-quantum accounts and the Hegotá execution scope |
| **PQ-CL breakout** | 1–3 a week since Nov 17 | Post-quantum validators |
| **PQTS** | Every two weeks | The account signature scheme (leanSPHINCS) |
| Frames, FOCIL, P2P | Varies | Feed into the above |

Breakouts work things out. ACDE and ACDC make it official.

## Where things stand after these calls

**Official (ACDE or ACDC):**

- Glamsterdam ships as-is. Hoodi testnet Dec 15, 19:12 UTC. Mainnet **Jan 26, 2027** (epoch 505600) if Hoodi is clean. (ACDC #192, ACDE #250, ACDC #193)
- Frames (EIP-8141) is the vehicle for PQ accounts. A built-in PQ transaction type had "absolutely zero support". (ACDE #249)
- **FOCIL (EIP-7805) is out of Hegotá.** Its champions withdrew it and six of six execution clients agreed (ACDE #250). Declined at ACDC #193. So were EIP-8334, 8383 and 8411.
- **Hegotá consensus side:** EIP-8483 key registration, EIP-8365 no new `0x00` validators, EIP-8015. All scheduled. (ACDC #193)
- **Hegotá execution side:** EIP-8141, 7851, 8151 and 8163 scheduled. 20 EIPs declined, SETCODEFROM (EIP-8298) among them. (ACDE #251, see [scope](hegota-scope.md))

**Agreed in a breakout or testing call, not ratified:**

- The PQ signature rides in a **PROOF frame**. Four designs were compared; the call converged on this one and froze it for the next devnet. (ACDT #105)
- **Attester slashings off from Glamsterdam until Izar; proposer slashings stay.** A node rule, no state change. To be said everywhere as "temporary". Ratified "next week". (PQ-CL #11, EIP-8560)
- No signature aggregation in the first PQ devnets. "Let's go for no aggregation, and let's do some benchmark." (PQTS #19)
- Validators register PQ keys using their **withdrawal credentials**. People spoke for it at PQ-CL #1; nobody called a decision. It is how EIP-8483 works.
- Validators that don't register are **exited at the PQ fork**, with a 16,384-epoch (about 73 days) withdrawal delay. In the spec; "we can discuss this more later". (PQ-CL #2)
- leanXMSS is a **single-layer** tree with a 2^32 lifetime. Two-layer dropped. (PQ-CL #7)
- Post-quantum proofs won't travel over gossipsub. New protocols on top of Waggle; the proof one is called WOOF. (P2P #12)
- **SETSELFDELEGATE (EIP-7851) instead of SETCODEFROM (EIP-8298)** as the "candidate path" for retiring an account's old key. No veto at PQ-EL #1. Made official at ACDE #251.
- **Hegotá is PQ-only.** Execution for hegota-devnet-0: 8141, 8151, and 7851 (ACDT #106 said 8298; PQ-EL #1 swapped it a day later). Consensus: 8483, 8365, 8015.

**Open:**

- **Hegotá date.** March, April, or May–June. No agreement. (ACDT #106)
- **A second signature scheme in Hegotá.** SLH-DSA, ML-DSA, P-384/521 verifiers and a Keccak-f[1600] opcode. Final round Dec 29. (ACDE #251)
- **SELFDESTRUCT inside frame transactions.** The spec makes it revert (in the EIP text since Dec 17); some want another look. (ACDE #251)
- **Order of the forks.** Justin Drake: the consensus layer may have to come first. (ACDE #251)
- **How validators go post-quantum:** pq-gasper or pq-orbit (was "FastPath"). The Izar headliner is decided in January. (ACDC #193)
- **Who can register a PQ validator key.** Only 0x02 validators, or everyone.

## ACDC #193 (Dec 10)

Source: [Forkcast](https://forkcast.org/artifacts/acdc/2026-12-10_193/tldr.json). Checked against the transcript.

**Decided**

- **Glamsterdam mainnet stays Jan 26, 2027.** Lido's request for Feb 2 was declined.
- **Out of Hegotá (declined):** FOCIL (EIP-7805), EIP-8334, EIP-8383, EIP-8411.
- **In Hegotá (scheduled):** EIP-8483 validator PQ key registration (straight from proposed to scheduled), EIP-8365 no new 0x00 validators (deposits after the fork are burned; scheduled "without Barnabas' changes"), EIP-8015. Potuz called 8483 "just a shell" with changes still coming.
- **The I\* consensus upgrade is named Izar.** The execution half has no name yet.
- **Next ACDC:** Dec 22, a Tuesday. The agenda issue said Dec 24 for a few days, then moved back ([pm #2346](https://github.com/ethereum/pm/issues/2346), read Dec 14). ACDC and ACDE may each decide things for the other layer.

**Agreed in principle**

- Limit or disable attester slashings, shipped with Glamsterdam as a soft fork. The cap (0, 512 or other) is not set; it should be "before the end of the year". An EIP still has to be written. **Update:** PQ-CL #11 (Dec 18) chose to turn attester slashings off entirely; see below.

**Not decided**

- **The consensus path.** Francesco D'Amato, presenting: pq-dc is "not really an option" for the first step. That is his view, not a ruling. The choice is pq-gasper (needs leanVM) or pq-orbit (no dependency, smaller attester set). Both stay open. Ben Edgington: Izar's headliner gets decided in January.
- EIP-8148 stays "considered" until the fate of 0x01 validators is decided. Potuz: "pencil in that it's not going to be included by default".
- Retiring 0x00 validators (EIP-8433): not taken further. Ben Edgington: "we will not PFI this". Others said Izar is a better place. Nothing was moved.
- The Hegotá timeline was taken offline. The consolidation speed-up that ACDT #106 sent here does not appear in the transcript.
- "Urgent mode" for ACD was proposed, not switched on.

**Said on the call**

- leanXMSS signatures are now 1.8 KiB, down from 2.2.
- Without leanVM aggregation, block size caps attesters at about 4K–16K.
- By Jan 31: "extreme confidence that the spec is correct and secure" for leanVM. The Rust prover (~10K lines) is the main risk.
- hegota-devnet-0 launches Dec 11.

**Not on this call:** EIP-7851 (SETSELFDELEGATE). It is not in the transcript or chat. That is an execution-layer item; watch ACDE #251 on Dec 17.

## Call by call, newest first

### Dec 18 — PQ-CL #11: attester slashings off until Izar

*From Forkcast's transcript and chat (`sources/calls/pqcl/2026-12-18_011/`), read in full on Dec 19. [Recording](https://www.youtube.com/watch?v=_dGCrhgG_Mc), [agenda](https://github.com/ethereum/pm/issues/2351).*

**Slashing, for Glamsterdam (EIP-8560).** Four options: do nothing, cap attester slashings at one validator each (the EIP as it stood), turn all slashings off, or turn only attester slashings off.

- Pawan (Lighthouse): the cap of one is "security theater". An attacker adds one more validator to an aggregate and the Lighthouse slasher keeps the bigger one. Supporting the cap would make the slasher database "almost 5x" bigger.
- Potuz: keep proposer slashings. Cheap equivocating blocks would open games with builders and MEV. Between 0 and 1 for attesters he "doesn't care much".
- Enrico (Teku) and Ben Edgington preferred the cap of one for how it looks: "limited", not "disabled". Caspar wanted all slashing off. Jordan (Coinbase): a database change is a burden for every operator.
- In chat, Caspar's estimate if keys break in minutes to hours: about 1,000 stockpiled keys could burn about 350K ETH; about 5,900 could halt finality. His numbers, not checked.
- **Decided, to be ratified on the next call:** proposer slashings stay; attester slashings are **off** from Glamsterdam until Izar. The slasher software stays on to collect evidence. Ben: "We should... must use the word temporary in all communications." Potuz: "we can commit right now to enable it back on Izar." Evidence stays on chain, so offenders could be slashed later.
- EIP-8560 now says this ([EIPs #12982](https://github.com/ethereum/EIPs/pull/12982), merged Dec 18): from Gloas (Glamsterdam's consensus half) until Izar, a block with an attester slashing is invalid. Title: "Temporarily Disable Attester Slashings".

**Consolidations at the fork.** Mark (ethDreamer) will open a spec pull request to process regular consolidations before PQ ones. No decision.

**EIP-8559, moving a leanXMSS key between signers (Manu).** Extends the slashing-protection file (EIP-3076) with lists of used leaf ranges. Lido supports it: its TEE signer may pick leaves from timestamps, not in order. Potuz wants the spec to say how a normal client uses leaves, since operators also sign with other tools. Coinbase: it will use leaves in order. No decision.

**New deposit contract for Izar (EIP-8394, Francesco "Tau").** A registry of PQ keys (unused / used / pre-registered) lets a staking pool's operator commit a proof of possession first, so it cannot front-run the pool. The plan forwards keys registered under EIP-8483 into the registry from Hegotá's consensus fork (Heze). Potuz is strongly against: it ties Heze to the Izar contract and "is going to delay Heze". He said Heze is otherwise simple and could ship "in a week" if frames were not ready. Lido: fine to fill the registry later, but it must hold every used key. Moved to Discord.

**EIP-8483 registration fee (Maria Silva).** Her model puts the best fixed fee at 0.003 ETH with a 14-day window, against 0.0005 ETH and 30 days now. Lido: 0.003 is 3 ETH per 1,000 validators, and the attacker budgets are too high. Potuz: such an attack is visible and can be handled socially. **Kept at 0.0005 ETH**; may come back briefly on Tuesday Dec 22.

### Dec 17 — ACDE #251: the Hegotá execution scope

*From my own machine transcript of the [recording](https://youtube.com/watch?v=5zvvIdZe5fw) (`sources/calls/acde/2026-12-17_251/`), checked against Forkcast's transcript, chat and decision list. Full detail: [Hegotá scope](hegota-scope.md).*

- **Glamsterdam mainnet Jan 26** confirmed.
- **Justin Drake:** the cryptanalysis changes "on a day by day basis". Seven cryptanalysts work on it; some results "beat the public state of the art". Ethereum may need to "prioritize the CL over the EL". More clarity hoped for by the end of the week. Potuz: the two forks are separate work. No decision.
- **Call chat:** Vitalik: "the hierarchy of attackability is: bn128 > bls12_381 > secp256k1 > r1" and "CL ASAP is the main conclusion". Parithosh: "New info is that CL > EL & BLS > k1 in terms of criticality of fixing." Chat lines, with no method shown.
- **Scheduled:** EIP-7851 (from declined), EIP-8151, EIP-8163. EIP-8141 and EIP-8483 stay.
- **Declined:** 20 EIPs in one batch, plus RESERVOIR, CALLSTATUS and EIP-8148 (expected back in Izar).
- **Left as proposed:** SLH-DSA, ML-DSA and P-384/521 verifiers (default out), a Keccak-f[1600] opcode (EIP-8563, default in), EIP-4758 and EIP-8116.
- **Circle** asked for ML-DSA-65 and said HSMs take three to five years to support leanSPHINCS. **Vitalik** argued against any built-in second scheme: aggregation (EIP-8288) is months away and covers every scheme.
- **SELFDESTRUCT reverts inside frame transactions.** It is part of EIP-8141. Jochem Brouwer and Maria Silva objected to how fast that was decided.
- **Interop log (lightclient):** the default account is a simple account for everyone and supports ERC-1271. Signature bytes to cost 48 or 50 gas, about 300K gas per PQ send. The signing hash is 40 bytes and becomes the ID users see. RLP or SSZ is decided at the next ACDE.
- **hegota-devnet-1** on Dec 21 with the 160-bit sets.
- **Attester slashing limit (EIP-8560):** no agreement. Some want slashing off altogether. Goes to PQ-CL #11.
- **Next ACDE** is Tuesday Dec 29. Spec freeze is the aim.

### Dec 16 — P2P #13

From the AI summary only (`sources/calls/p2p/2026-12-16_013/`).

- PQ devnet runs compared gossipsub, Woof and WAP with 65K validators on about 180 nodes. Woof did worst. Leaving three clients out of the numbers changes them a lot, so client differences are suspected.
- PQ devnet 5 will likely stay on Woof. It is not the final protocol.
- A first draft of a QUIC node-to-node transport for both layers is out (network-specs PR #340). PQ reason: the libp2p handshake carries three signatures.
- Dec 30 call cancelled.

### Dec 15 — PQAI Community Call: App and Wallet Impact

Checked against the transcript (`sources/calls/pqai/2026-12-15_001/`). Informational; **no decisions**. About 300 people (Julian Ma).

- **Hegotá execution scope, as presented (Toni):** three EIPs: EIP-8141, EIP-7851, EIP-8151. "Hegota is planned to ship in Q1 next year." A presentation two days before ACDE #251, not a decision.
- **How an EOA moves:** one frame transaction, signed with the old key, that turns ECDSA off and registers a leanSPHINCS key (summary; Toni's slides).
- **No aggregation in Hegotá.** The signature's data alone "will cost around 200 to 300K gas" (Toni).
- **A canonical PQ account** is being built by EF and Ethlabs with MetaMask, Offchain Labs and others: frames plus ERC-4337, a "bootloader" that gives one address on every chain, and an interoperability standard so accounts move between wallets (summary; Derek Chiang's section).
- **No migration deadline.** Most users should wait for the canonical account and the EIPs (summary).
- **EIP-8151 (Carlos):** lower gas plus the vouch means "90% of the issues or 95% of the issues are just gone". Not fixed: the OP Stack fault-proof contract and accounts reached through relayers or user operations. Detail in [what the change breaks](ecrecover-impact.md).
- **MetaMask (Ryan McPeck) asked for three things:** a keystore or external keys in EIP-8141 ("right now, frames doesn't work outside of the sender"), a higher verify gas cap, and one key derivation standard ("the only standard we see is 8499").
- **Key derivation:** a BIP32 derivation standard for leanSPHINCS was promised "by end of the day, something like this", to go in the leanSPHINCS repo (Nico, on Parithosh's microphone). I have not found it published as of Dec 17.
- **Don't ship yet (Ansgar):** he would "very strongly urge" wallets to wait until the wallet standard is final; an offering that goes live "in January at some point" makes sense.
- **NIST schemes:** Circle (Mira Belenkiy) said ML-DSA or SLH-DSA with standard hashes are "pretty much required for us" for the next 3 to 5 years. Ansgar: the L1 "will not ship acceleration for ML-DSA in particular", on purpose, because cryptographers doubt its long-term safety. Contract verifiers stay possible. The summary says he pointed to SLH-DSA for NIST compliance.
- **hegota-devnets:** two or three a week while specs change. Ansgar in chat: early devnets suit stakers and infrastructure, not end users (summary).
- Uniswap Labs raised per-frame receipts, binding `HASCLAIM` to an account, and wallet fragmentation. Tom Lehman: measure success by users migrated, not by tech shipped.
- Where to join: the PQ wallets channel on the ETH R&D Discord; Derek Chiang and Mislav for the account and wallet groups (summary).

### Dec 15 — PQ-CL #10: one request field, and when

Checked against the transcript (`sources/calls/pqcl/2026-12-15_010/`).

- **Decided:** the registration request uses a single 80-byte field. It carries PQ data, or zeros and a target validator's key for a consolidation (Potuz, Justin Traglia).
- orb-devnet-0 aimed at Wednesday Dec 16, needing three consensus clients, with keys redone for 160-bit. PQ devnet 4 is shut down.
- **Consolidation:** Lido says most of its curated set, "6, 7 million ETH", could consolidate to 8K ETH per validator. Coinbase would too if rules and timing allow, but moving all its `0x01` validators could take about three months (summary).
- **`0x00` validators** lose the BLS-to-execution change after the PQ fork. An EF blog post will urge them to move (summary).
- **Timing of the consensus fork, not agreed:** Barnabé "wouldn't necessarily put it against us to try and target March". Barnabas sketched Hegotá on Hoodi mid-February, Hegotá mainnet early to mid March, and a first Izar testnet mid-March. The summary has Potuz at April and Justin at May. Lido: March is barely doable for operators.
- **Path:** Justin holds the Izar spec until pq-orbit or pq-gasper is chosen. Ben wants a public Q&A at ACDC #194 (Dec 22) first. Mikhail floated skipping pq-gasper (summary).
- Lido proposed a deposit contract that can't be front-run; a pre-registration alternative is being worked out in Discord (summary).

### Dec 21 — ACDT #108: VOUCH stays, SELFDESTRUCT ban dropped, devnet-1 this week

From my own transcript of the [recording](https://youtube.com/watch?v=3aVP708fl0w) (`sources/calls/acdt/2026-12-21_108/`). No speaker labels; names come from the chair's hand-offs. The CL breakout split off at 0:29 to a separate call and is not covered.

- **EIP-8565 VOUCH goes into hegota-devnet-1, "for now".** No objection at the last call. It is the vouch that was already in EIP-8151, moved to its own opcode and readable only through `ecRecover`. Marius: "even though I don't see a better way I still find it incredibly ugly." Frank's alternative, a frame flag that clears transient storage between frames, got no support. [0:15–0:45]
- **Ansgar's warning:** "we can also ship a Hegotá that we regret for the next 20 years". He wants one last review of all the hurried choices before the freeze; he worries more about wrong decisions than slow ones. [0:37]
- **The schedule pressure, said out loud:** "we're trying to do Hegotá in March", with mainnet release candidates at the start of February. Every call until the fork "is going to carry a lot of weight". [0:43]
- **SELFDESTRUCT: the frame ban is dropped. EIP-4758 goes into devnet-1 instead.** Proposed by Jochem Brouwer, no objection. SELFDESTRUCT then only sends the balance (SENDALL), in every transaction type, so frames can't be replayed. Why: the ban also blocked sending ETH without running the receiver's code, which libraries such as Solady use as a fallback; about 89% of live uses are this. The cost: contracts that destroy and redeploy at the same address break in Hegotá. TCREATE is not coming this fork; Jochem will post a workaround. Moving EIP-4758 to scheduled is a formality for ACDC or ACDE. [0:45–1:08]
- **State gas to reservoir gas in frames** ([EIPs #12981](https://github.com/ethereum/EIPs/pull/12981)): not in devnet-1; looked at for devnet-2. Today a frame can run out of state gas while it still has execution gas, unlike a normal transaction. Why wait: Jochem called it a big change and did not push it for devnet-1. One speaker wants to see what breaks first, and hopes that once everyone uses frames the reservoir can be dropped entirely. Maria Silva backs adding it in a form that can split into two limits later, and asks whether gas refunds should stay inside one frame. Jochem: "we need a lot more eyes on the EVM spec" of frames. [1:08–1:18, 1:28]
- **SSZ tree hash for signing** ([EIPs #12845](https://github.com/ethereum/EIPs/pull/12845), Etan): devnet-1 keeps the linear hash, 40-byte SHAKE256, signing hash only. Tree hash or linear hash is decided at the next ACDE for devnet-2 at the earliest. Nethermind and Nimbus have it running locally. [1:19–1:23]
- **hegota-devnet-1:** spec release Dec 21 or 22, launch aimed for the middle of this week. Little testing over the holidays. Pushed for partly so there is "our first official PQAI devnet running before the end of the year." devnet-2 not before early January. leanVM 0.25 proposed; 0.26 not looked at yet. [1:24–1:35, 0:12]
- **orb-devnet-0** was shut down: blob expiry was not set and nodes ran out of disk. orb-devnet-1 waits on ACDC #194. [0:13]
- **Hoodi:** some noise around an epoch transition, "not any real cause for concern". Write-up this week. [0:09–0:11]
- **ACDC #194 (Dec 22):** the pq-orbit champions give a "warts and all" deep dive. If the room is unanimous, pq-orbit may be adopted as the Izar headliner on that call (Ben). [0:27]
- **Calls:** ACDT on Dec 28 too, back to back with ACDE on Dec 29. PQ-CL breakouts paused until Jan 5. Worry about who will show up over the holidays. [0:25–0:28, 1:25]

### Dec 14 — ACDT #107: devnet-0 is live, 160 bits lands

Checked against the transcript (`sources/calls/acdt/2026-12-14_107/`).

- **hegota-devnet-0 launched Dec 14.** 100% participation. Frame transactions and frame fuzzers are running. consensus-specs v1.7.0-beta.6, leanVM 0.23.0-beta3 (Barnabas).
- **160-bit security.** Kev: "we're moving from 144 to 160 bits of security, and this will sort of be the new standard for the Ethereum protocol." Vitalik: "almost even tentative soft consensus on the 160 thing." Nobody objected. No formal decision was recorded. This reverses ACDT #106's pick of 144.
- New sizes (Kev): leanSPHINCS about 6.7 KB with a 40-byte key; leanXMSS about 2,200 bytes with a 40-byte key. Checking a leanSPHINCS signature onchain is about 92,000 gas without calldata. Ledger Nano S+: about 15 seconds to sign, 1.8 minutes to make a key.
- devnet-0 runs the old sets, so it is "not the last version of the signature scheme" (Barnabas). A new leanVM release is needed. The validator registration contract must go from 36-byte to 40-byte keys.
- leanVM, leanSPHINCS and leanXMSS now live in three separate repos.
- **hegota-devnet-1:** aimed at Friday Dec 18, after this week's workshop. Barnabas: "devnet 1 should be the spec that we are targeting on mainnet... at least that's my hope." A hope, not a decision.
- **hegota-devnet-2** is expected for final gas values, after clients are benchmarked on devnet-1 (Maria Silva).
- **How a frame transaction is hashed: open.** Three options (Vitalik): RLP as today; SSZ with SHA-256; SSZ with Keccak/SHAKE and 40-byte words. The third could be "plausibly a final form". lightclient is wary. Etan: "hash function is open." To be worked out at the workshop.
- A 40-byte hash does not fit one EVM word. Short-term plan for the frame message hash: an opcode that pushes it in two parts, or pass it in calldata (Vitalik). Longer term is parked.
- **EIP-8151 is the top benchmarking item.** It adds state reads to ecRecover, so the price would rise and break contracts. Jochem's proposal: base cost 3,000 to 2,800, so a warm address still costs 3,000. Not decided.
- EIP-8483 fields or EIP-8148: sent to PQ-CL #10 (Dec 15).
- Glamsterdam: Hoodi Dec 15, 19:12 UTC. Mainnet Jan 26, 2027, 14:40 UTC. Prysm had two shadow-fork bugs; fixes exist, a release was asked for.

### Dec 11 — PQ-CL #9: the registration contract

From the summary; the quoted lines are checked against the transcript.

- **pq-orbit:** Francesco D'Amato cleaned up the spec and wants reviewers. It sets 6,144 core seats and 2,048 orbit seats, about 8K attesters. No aggregation; signatures are just concatenated.
- **When to choose:** Justin Traglia: "I would like to make a decision on it on ACDC on December 22nd." Barnabas pushed back; Traglia: "It would be pretty rushed, 11 days." Not settled.
- **The open fight: how validators consolidate.** Option A: add a target pubkey and a sweep threshold to the EIP-8483 registration contract (Potuz). Option B: put EIP-8148 in Hegotá and keep the contract simple (Lido, Barnabas). Barnabé Monnot writes up both by Monday. **Decision Tuesday Dec 15.**
- **Potuz:** "the API of the contract should be frozen next week." Pools and key tooling are blocked until it is.
- **Devnets:** pq-devnet-2 ran gossipsub on 186 nodes; pq-devnet-3 runs WOOF. A new pq-gasper devnet and a pq-orbit devnet are both aimed for next week. leanXMSS: "it was 2.2 kilobytes, and now it's 1.8".
- **Distributed validators:** Obol says MPC for XMSS now looks workable. Not on the critical path.

### Dec 8 — PQ-CL #8: FastPath arrives

- pq-devnet-2 launched.
- **Francesco's FastPath:** drop leanVM aggregation. Only the top ~16,000 validators by stake attest. Everyone else still proposes and gets "some portion" of rewards until leanVM ships. Deposits outside the top 16,000 would be refunded. Nobody is exited except validators that never registered.
- Why 16,000: at ~2 KB a signature, 16,000 attestations is already a 1 MB block.
- **Potuz** supports forking without leanVM but sees problems. Healing a fork needs 3–4 attestations per validator in a block, not one, so he doubts more than ~5,000 validators works without deep networking changes. His biggest worry is the staking landscape: small Lido CSM operators "will just be gone."
- **Oisin:** the top 30 operators run 66% of validators and 73% of stake. 7,252 small operators hold 3.4%.
- **Lido (Greg K):** registration was planned for 0x02 validators only, but CSM validators are 0x01.
- **Barnabé:** FastPath reaches mainnet at least a quarter sooner than waiting for leanVM.
- **Ben Edgington:** give the community a real choice with timelines attached. Don't gut the validator set so far that Ethereum isn't worth defending.
- **"danny":** assume the threats are real and compounding. Move extremely fast.
- No decision. PQ Gasper stays the default while FastPath gets its own spec branch. A decision was floated for Dec 15 or a special ACDC on Dec 22; ACDC #193 then moved it to January.

### Dec 8 — PQ-EL #1: how accounts retire their old key

- **SETSELFDELEGATE chosen over SETCODEFROM** because of SETCODEFROM's "unknown unknowns." No veto.
  - Why, from the transcript (27:00 to 58:00):
    - Toni Wahrstaetter: with SETCODEFROM, frames "would have to scan contracts" for the opcode "because they could cause mass invalidation" in the mempool. That was "just one" unknown. SETSELFDELEGATE is "the less risky option" on a fast timeline. Without those side effects he "would have also been for SETCODEFROM".
    - lightclient: "in general, preferred" SETCODEFROM but switched, given "the unknown unknowns, and the timeline". A self-delegation can be converted to a code hash in a later fork.
    - Vitalik: neither is "fatal". Each adds a different debt; SETCODEFROM "will require something else to handle BALs".
    - CPerezz: fine with whichever is easier, so the fork is not delayed. His warning: without SETCODEFROM "it will be much harder to reason about the protocol in future upgrades".
    - Ben Adams was the main holdout for SETCODEFROM: if it comes later, SETSELFDELEGATE becomes a dead opcode.
    - Set-key was already off the table: flagged the day before as something that "might not be natively offered" (Toni). A chat question asking why got no recorded answer I found.
- leanSPHINCS parameters: final freeze Friday Dec 11. After it, "core devs should be able to just start assuming that this is not gonna change" (Kev).
- **EIP-8151 is riskier than it looked.** About 1,000 multisigs could lock funds if a signer migrates and `ecRecover` stops working for them. Also hits Optimism fault proofs and contracts with hardcoded gas. Findings: [ethereum/pq-chain-analysis](https://github.com/ethereum/pq-chain-analysis).
- Toni's fix (PR 12862): a migrated account can vouch for one signature. Accepted into hegota-devnet-0 "for now", unless there was major protest within 24 hours.
- Not in devnet-0: a DELEGATECALL restriction, the SELFDESTRUCT refund, TCREATE. SSZ for frames goes to Discord. devnet-0 is not the final shape; devnet-1 takes ecosystem feedback.
- bogota-devnet-3 skipped. Next is the cross-layer hegota-devnet-0.
- Verify-frame gas stays at 100k for now; the decision was taken offline.
- Next PQ-EL: Tuesday Dec 15.

### Dec 7 — ACDT #106: PQ-only

- Broad support for stripping every non-PQ EIP from the next devnet.
- Signature specs soft-frozen: ~5.7 KB, 144-bit security (chosen over 160). It was 8 KB at 128-bit before. (Dec 14: the repo went to 160 anyway; see [tech](tech.md#leansphincs-as-of-dec-14).)
- A Solidity verifier costs ~400K gas if deployed before the fork.
- Ledger Nano S: key generation ~50 seconds, signing ~20 seconds.
- Timing: Kev says April is reasonable. Potuz wants to aim for March so mainnet lands in April. Ansgar says end of Q1 only works with 2–3 tiny EIPs, otherwise May–June.
- Proposals to speed consolidation and to disable slashing, both sent to ACDC.

### Dec 4 — PQ-CL #7

- Single-layer XMSS adopted.
- Potuz: the signature scheme must be final within about a week, because the contract to be deployed needs an audit before Hegotá. He calls it "the bottleneck".
- DVT operators can use any leaf counter. The protocol won't enforce slot order.

### Dec 3 — ACDE #250: the pivot

- FOCIL champions withdraw it, citing "more concrete threats and classical attacks to cryptography from the Frontier AI labs" (soispoke).
- Justin Drake on the call: a "classical attack, so no quantum computer required on elliptic curves". Announcement "in the coming hours".
- The PQ-EL breakout was created here. Three more EIPs were let in as proposed.
- All six execution clients: remove FOCIL.
- Glamsterdam mainnet penciled for Jan 26.
- EIP-8151 contentious: could lock funds, too last-minute for March.

### Dec 1 — PQ-CL #6

- pq-devnet-1 stable at 10,465 validators. Blobs still use KZG.
- pq-devnet-2 costs about $40K a month, so it runs for two days.
- Justin Traglia: the PQ Gasper vs decoupled consensus deadline "should be end of January".
- Potuz and Mark want the full PQ consensus switch as a fast-follow fork, not on the normal schedule.

### Nov 30 — ACDT #105

- PROOF frame: "everyone's kind of agreed" to freeze it for the next devnet (Guru).
- Shutting down the Daisugi devnet was suggested (Stefan), no objection. It lacks the Glamsterdam changes.

### Nov 26 — ACDC #192

- Glamsterdam ships with EIP-8037 unchanged. Hoodi date locked.
- FOCIL, per Barnabas's chat tally: against for Hegotá: Erigon, Nethermind, Vero, Ethlabs, Prysm, ethPandaOps, Toni, Geth. For a lite version: Besu, ethrex. For: the two champions and Lodestar. No decision.
- Keccak-256 proposed as the one hash (Kev).

### Nov 25 — PQTS #19

- Three stages: raw signatures first, then block-builder aggregation, then mempool aggregation.
- lightclient: users should not "have to migrate again. I think that that's, like, a failure."
- Safe's transaction service caps signatures under 5 KB.
- Hardware wallet makers want tree pruning. Others call it risky.

### Nov 17–27 — PQ-CL #1–#5: can Gasper go post-quantum?

- Aggregation is the bottleneck. Combining 16 proofs into 1 took 5 seconds on a $1,200 home machine and 15 on a cloud VPS. Later builds got it to 2–3 seconds.
- So attestations get included two slots late instead of one.
- Gossipsub can't carry the proofs: 200–300 Mbps spikes in simulation.
- If 0x02-only pushes consolidation, the validator set could drop from 800K to under 100K, which might remove the need for recursive aggregation.
- The pre-registration contract is about 4 months from mainnet (said Nov 27, before the rush).

### Nov 16–23 — Glamsterdam's gas problem (ACDT #103, #104, ACDE #249)

Not PQ, but it sets the Hegotá clock.

- EIP-8037 breaks contracts with hardcoded gas amounts. About 10–15K contracts out of 90M in "the highest estimates" (Marius). Immutable broken ones hold roughly $300–500K.
- About 200 findings from ChainSecurity (152) and the EF; Dedaub's are separate. At least 50 companies contacted.
- Cowswap and Safe were "a bit stressed out" (Rahul).
- Decision: no spec change. Any change restarts months of audits.
- "Glam is a precondition" (danceratopz). Changing or postponing it "would mean 4 months later for [post] quantum accounts with Hegota" (Ansgar, chat).

### Side calls (from the AI summaries only, not checked against transcripts)

- **FOCIL #48 (Dec 1), two days before FOCIL was withdrawn:** FOCIL works with either consensus path. After aggregation the worst case is one recursive proof per inclusion list. Writing FOCIL for decoupled consensus was put off.
- **Encrypt The Mempool #13 (Dec 9):** low attendance, "most regular participants focused on PQ work". The encrypted-mempool design (Lucid) is called broadly PQ-safe; its ticket signatures need to switch to Ethereum's PQ scheme once that is final.

## What to watch next

| Date | Call | What |
|---|---|---|
| Dec 15 | PQ-CL #10 ([pm #2344](https://github.com/ethereum/pm/issues/2344)) | Done. See above. |
| Dec 14 | ACDT #107 ([pm #2342](https://github.com/ethereum/pm/issues/2342)) | Done. See above. |
| Dec 15 | PQAI Community Call: App and Wallet Impact | 14:00 UTC. Done; see above. Posted Dec 10 ([pm #2343](https://github.com/ethereum/pm/issues/2343)). More calls in the series are planned. Overview of the migration EIPs, EIP-8151 breaking changes, frames' ecosystem impact, Q&A. No PQ-EL #2 agenda is posted as of Dec 10. Glamsterdam on Hoodi the same day. |
| Dec 15 | PQ-EL #2 | Set at PQ-EL #1 for this Tuesday. No agenda posted as of Dec 10. |
| Dec 18 | PQ-CL #11 ([pm #2351](https://github.com/ethereum/pm/issues/2351)) | Done. See above. |
| Dec 21 | ACDT #108 ([pm #2348](https://github.com/ethereum/pm/issues/2348)) | Done. See above. |
| Dec 22–24 | hegota-devnet-1 | Spec release Dec 21–22, launch mid-week. With VOUCH and EIP-4758, no SELFDESTRUCT ban. |
| Dec 22 | ACDC #194 ([pm #2346](https://github.com/ethereum/pm/issues/2346)) | Ratify attester slashings off. pq-orbit deep dive. pq-orbit may be picked as the Izar headliner if the room is unanimous (Ben, ACDT #108). |
| Dec 22 | PQ-CL #12 ([pm #2352](https://github.com/ethereum/pm/issues/2352)) | Same slot as ACDC #194. PQ-CL breakouts paused until Jan 5 (ACDT #108). |
| Dec 28 | ACDT #109 | Agreed at ACDT #108. |
| Dec 29 | ACDE #252 ([pm #2353](https://github.com/ethereum/pm/issues/2353)) | Spec freeze aimed. RLP or SSZ. Extra verifiers and EIP-8563. |

## How to refresh this

Run `python3 tools/sync_calls.py`. It downloads any new call files from Forkcast into `sources/calls/` and rebuilds [`sources/calls/INDEX.md`](../sources/calls/INDEX.md), which lists every call with its decisions. Then update this page from the new entries.

Raw endpoints, if needed: `https://forkcast.org/api/calls.json` and `https://forkcast.org/artifacts/{series}/{date}_{number}/{tldr.json,key_decisions.json,transcript_corrected.vtt,chat.txt}`. Agendas: `gh issue list --repo ethereum/pm`.
