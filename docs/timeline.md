# Timeline

Newest first. Add a line whenever something changes.

## Coming up

| Date | What |
|---|---|
| ~Dec 19, 2026 | Core devs were to pick the fork path for PQ accounts (Q1, Q2 or Q3). No public pick seen as of Dec 19. |
| Dec 22–24, 2026 | hegota-devnet-1: spec release Dec 21–22, launch mid-week. 160-bit signature sets, SHAKE256 signing hash, VOUCH, EIP-4758 ([draft spec](https://notes.ethereum.org/@ethpandaops/hegota-devnet-1); was Dec 18, then Dec 21) |
| Dec 22, 2026 | ACDC #194, 14:00 UTC, moved from Dec 24 ([pm #2346](https://github.com/ethereum/pm/issues/2346)). Ratify attester slashings off. |
| Dec 22, 2026 | PQ-CL #12, 14:00 UTC ([pm #2352](https://github.com/ethereum/pm/issues/2352)). Same slot as ACDC #194 on the agendas. |
| Dec 29, 2026 | ACDE #252, moved from Dec 31 ([pm #2353](https://github.com/ethereum/pm/issues/2353)). Hegotá spec freeze aimed (ACDE #251). RLP or SSZ. Extra verifiers, EIP-8563. |
| Jan 26, 2027 | Glamsterdam mainnet. Attester slashings go off at the same time, until Izar. |
| Q1 2027 | Hegotá mainnet (EF preference; EF calendar pencils Mar 31). pq-orbit targets PQ consensus this quarter too. |
| H1 2027 | I\* target. EF's overall PQ target. Vitalik wants a small I\* (aggregation + leanPCS) by June. EF calendar (Dec 18): Izar April 2027 if pq-orbit, August 2027 if pq-gasper. |

## December 2026

| Date | What |
|---|---|
| Dec 21 | **ACDT #108.** VOUCH (EIP-8565) goes into devnet-1 "for now"; Marius calls it "incredibly ugly" but sees nothing better. The frame SELFDESTRUCT ban is dropped for devnet-1 and EIP-4758 goes in: SELFDESTRUCT only sends the balance, ephemeral contracts break in Hegotá. Reservoir gas in frames and the SSZ tree hash wait for devnet-2. devnet-1 launch aimed mid-week. Hegotá target said as March, release candidates early February. Ansgar warns against a Hegotá "we regret for the next 20 years". pq-orbit may be picked as Izar headliner at ACDC #194 if unanimous. PQ-CL breakouts paused until Jan 5; ACDT on Dec 28. Own transcript. See [calls](calls.md). |
| Dec 21 | **Default account merged into EIP-8141** ([EIPs #12975](https://github.com/ethereum/EIPs/pull/12975)). A new account's address now follows from its PQ key via the EIP-7997 `CREATE2` factory; the Dec 19 line "not derived from the PQ key" is outdated. No ERC-1271 in the text. Same day, Toni Wahrstätter's [ethresear.ch post](https://ethresear.ch/t/26495), widely shared: one-transaction EOA migration, key in the Keystore, ERC-1271 and vouching planned for the default code (sketches, no PRs). Forshtat posted two rival default-account drafts on Dec 20 ([#12993](https://github.com/ethereum/EIPs/pull/12993), [#12997](https://github.com/ethereum/EIPs/pull/12997)). See [scope](hegota-scope.md). |
| Dec 19 | **Signature bytes now cost 48 gas in EIP-8141** ([EIPs #12919](https://github.com/ethereum/EIPs/pull/12919)), for proofs checked by the built-in verifiers; everything else stays at 64. With the base cost cut to 9,000 on Dec 18 ([#12966](https://github.com/ethereum/EIPs/pull/12966)), the EIP puts a leanSPHINCS send at about 290,000 gas. These docs said 384,000 (and 456,000 on the 160-bit set, now about 345,000). The Dec 17 "not in the EIP yet" note is outdated. See [cost per send](tech.md#cost-per-send). |
| Dec 19 | ERC-8499 is being rewritten on SatoshiLabs' SLIP-0021/0027 and a new SLIP-0028 path draft ([forum](https://ethereum-magicians.org/t/erc-8499-hash-based-key-derivation-from-bip-39/30375), Dec 17). Breaks the old ERC-8499 derivation. Still differs from the lean-sphincs recipe. See [wallets](wallets.md). |
| Dec 18 | **PQ-CL #11: attester slashings off from Glamsterdam until Izar; proposer slashings stay.** To be ratified on the next call. EIP-8560 changed the same day ([EIPs #12982](https://github.com/ethereum/EIPs/pull/12982)); it was a cap of one validator per slashing. Registration fee kept at 0.0005 ETH (an analysis put the best fee at 0.003). Potuz opposes tying Hegotá's consensus fork to the Izar deposit contract. See [calls](calls.md). |
| Dec 18 | **VOUCH instruction, EIP-8565** ([EIPs #12965](https://github.com/ethereum/EIPs/pull/12965)): opcode `0xa5`, lasts the whole transaction, replaces the transient-storage vouch in EIP-8151. EIP-8483 gets its contract addresses and a separate leanXMSS verifier ([#12962](https://github.com/ethereum/EIPs/pull/12962)). leanSPHINCS audit scope widened to quantum and multi-user security ([lean-sphincs #135](https://github.com/ethereum/lean-sphincs/pull/135)); the verifier now takes exactly 7,108 bytes of calldata and runs in about 80,800 gas. |
| Dec 17 | **EIP-8141 signing hash is now SHAKE256** ([EIPs #12954](https://github.com/ethereum/EIPs/pull/12954)): 40 bytes, and the first 32 are no longer the Keccak-256 hash. Was the first 40 bytes of the Keccak sponge (Dec 15). `TXPARAM` stops returning it ([#12958](https://github.com/ethereum/EIPs/pull/12958)). The SELFDESTRUCT ban is in the text ([#12946](https://github.com/ethereum/EIPs/pull/12946)). EIP-7851 allows SETSELFDELEGATE in a constructor ([#12947](https://github.com/ethereum/EIPs/pull/12947)). EIP-8151 drops its two-part mempool limit ([#12967](https://github.com/ethereum/EIPs/pull/12967)). Making the signing hash the transaction ID ([#12974](https://github.com/ethereum/EIPs/pull/12974)) was closed unmerged. See [scope](hegota-scope.md#eip-text-changes-dec-1719). |
| Dec 17 | orb-devnet-0 launched, testing pq-orbit from genesis, and finalizes (EF plan page). Izar added to the consensus specs on Dec 16 as a shared base for both paths. |
| Dec 19 | Matt's [Eisblume decision log](https://hackmd.io/@matt/eisblume-decision-log) is public. The default account does **not** derive an address from the PQ key; the key sits in storage. Keystore needs wallets covering ~80% of users, answer in 1–2 weeks. Public mempool v1: self-paying senders only ([EIPs #12991](https://github.com/ethereum/EIPs/pull/12991)). Working timeline: Hegotá end of Q1 2027, client release early February. Ryan McOso (MetaMask) [argues](../sources/tweets/2026-12-19-mcoso_-leansphincs-eoa-address.md) the default account adds little without a PQ-key address. See [scope](hegota-scope.md). |
| Dec 18 | **leanSPHINCS seed-phrase recipe merged** ([lean-sphincs #117](https://github.com/ethereum/lean-sphincs/pull/117)): SLIP-0010 hardened path `m/44'/1272979177'/account'/0'/index'`, 24 words. Not ERC-8499. See [wallets](wallets.md). |
| Dec 17 | Default account EIP text opened ([EIPs #12975](https://github.com/ethereum/EIPs/pull/12975)): accounts delegate to `0x8141`, key in storage, set-key step. ERC-1271 left out for now. |
| Dec 18 | Derek Chiang (Ethlabs) [explains the default account](../sources/tweets/2026-12-18-decentrek-default-account-custodians.md) as a way to hold funds under leanSPHINCS with no contract code: an account with no code runs the protocol's default logic. Pitched at custodians who refuse smart contract wallets. Cross-chain address is the open problem; EF, Ethlabs, Offchain and MetaMask are working on a wrapper. MetaMask has not said which account it will move users to. His reading of the Dec 17 decision, not a spec. See [custody](custody.md). |
| Dec 17 | **ACDE #251 sets the Hegotá execution scope.** Scheduled: EIP-7851 (reversed from declined), EIP-8151, EIP-8163. Declined: 20 EIPs, plus EIP-8148, RESERVOIR, CALLSTATUS. Open until next week: SLH-DSA / ML-DSA / P-384 verifiers and a Keccak-f[1600] opcode. Circle asks for ML-DSA-65. Justin Drake says the consensus layer may have to go first. devnet-1 moves to Dec 21. Spec freeze aimed for Dec 29. In the call chat Vitalik ranks the curves by attackability: BN254, BLS12-381, secp256k1, and says "CL ASAP". Checked against Forkcast's record. See [scope](hegota-scope.md). |
| Dec 17 | Jalil Wahdat's [note on Sign-In with Ethereum](../sources/tweets/2026-12-17-jalilwahdat-siwe-pqai-migration.md): a migrated account's old key still signs, so apps that recover the address offline would log the wrong person in. Proposed: always check on chain; updated SIWE libraries by end of January. Wrote [sign-in](sign-in.md). |
| Dec 17 | leanSPHINCS repo replaces its Solidity verifier with Geas assembly: about 80,900 gas to run, 469,912-gas data floor ([lean-sphincs #120](https://github.com/ethereum/lean-sphincs)). New EIP drafts opened: SLH-DSA verifiers for proof frames ([EIPs #12945](https://github.com/ethereum/EIPs/pull/12945), Dec 16) and P-384/P-521 verifiers ([#12955](https://github.com/ethereum/EIPs/pull/12955)). Proposed, not merged. |
| Dec 15 | **EIP-8151 gas lowered** ([EIPs #12854](https://github.com/ethereum/EIPs/pull/12854) merged): 3,000 warm, 5,900 cold. A relayer's test on hegota-devnet-0 shows relayed `permit` reverting for a migrated payer. See [what the change breaks](ecrecover-impact.md). |
| Dec 15 | **First PQAI community call**, about 300 people, no decisions. Toni presents the Hegotá execution scope as EIP-8141, 7851, 8151. Ansgar: the L1 will not accelerate ML-DSA, and wallets should wait for the wallet standard before shipping. See [calls](calls.md). |
| Dec 15 | PQ-CL #10: one 80-byte registration field, which also carries consolidation requests. EIP-8483 now has 40-byte keys and 2,264-byte proofs. Consensus-fork month floated between March and May; not agreed. EIP-8141 takes a 40-byte signing hash for leanSPHINCS ([EIPs #12931](https://github.com/ethereum/EIPs/pull/12931)). |
| Dec 16 | ETHBEAT published a seven-level leanSPHINCS guide ([page](https://ethbeat.org/pqai/leansphincs), [tweet](../sources/tweets/2026-12-16-donnoh_eth-best-leansphincs-explanation.md)). Short version written up in [leanSPHINCS, explained simply](leansphincs.md). |
| Dec 14 | Potuz asks node operators to prepare to consolidate before a Q1 2027 consensus fork: up to 8,192 ETH per validator, signalled through the PQ registration contract ([tweet](../sources/tweets/2026-12-14-potuz_eth-were-aiming-not-only.md)). A call to action, not a decision. Replies doubt big operators will do it in time. See [forks](forks.md). |
| Dec 14 | **hegota-devnet-0 launched**, three days late, 100% participation (ACDT #107). On the same call 160-bit security was called "the new standard" with no objection; no formal decision. leanXMSS goes to about 2,200 bytes and a 40-byte key. devnet-0 runs the old sets; devnet-1 is aimed at Dec 18 with the new ones. How frame transactions are hashed is open (RLP, SSZ with SHA-256, or SSZ with Keccak and 40-byte words). See [calls](calls.md). |
| Dec 14 | **leanSPHINCS moved to 160-bit security in the repo** ([lean-sphincs #90](https://github.com/ethereum/lean-sphincs/pull/90)): 6,772-byte signature (was 5,646), 40-byte key, 130,687 signatures per key. EIP-8141 still has the old set. Vitalik posted why, and that it commits Ethereum to 160 bits everywhere over time ([post](https://ethereum-magicians.org/t/why-160-bits-should-be-ethereums-long-term-security-level/30775)), plus a comparison with Zcash's and Bitcoin's schemes ([post](https://ethereum-magicians.org/t/notes-on-comparison-between-leansphincs-vs-bonsai-vs-shrincs/30776)). ACDT #106 had picked 144 over 160 a week earlier. A PQ send would be about 456K gas, by my arithmetic. |
| Dec 14 | Read [Aseity](https://github.com/unattended-backpack/aseity) (Tim Clancy, Dec 9): EIP-8288-style proof aggregation done in a contract, live on mainnet. One recursive leanVM STARK checked in Solidity for 110 to 130 million gas. Not audited. Written up in [implementations](implementations.md#aseity--unattended-backpackaseity). |
| Dec 14 | Read [pq-frames](https://github.com/rahul-kothari/pq-frames) (Rahul Kothari, Dec 11): mainnet Permit2 works unchanged with a leanSPHINCS account in a frame transaction. The wallet needs `isValidSignature`; apps do not change. Written up in [implementations](implementations.md) and [ecRecover impact](ecrecover-impact.md). |
| Dec 14 | EIP-8483 now lets `0x01` validators register, not only `0x02` ([EIPs #12861](https://github.com/ethereum/EIPs/pull/12861)). Its contract bytecode dropped the leaf-0 check ([#12925](https://github.com/ethereum/EIPs/pull/12925)). New draft: a file format for moving a leanXMSS key's used leaves between clients ([#12926](https://github.com/ethereum/EIPs/pull/12926)). |
| Dec 14 | ACDC #194 moved to Tuesday Dec 22 (was Dec 24); it replaces that day's PQ-CL breakout ([pm #2346](https://github.com/ethereum/pm/issues/2346)). ACDT #107 was held; no transcript yet. Its agenda lists candidates for hegota-devnet-1: SSZ frame transactions ([EIPs #12845](https://github.com/ethereum/EIPs/pull/12845)) and leanVM 0.23.0 final ([pm #2342](https://github.com/ethereum/pm/issues/2342)). Agenda items, not decisions. Glamsterdam on Hoodi is set for Dec 15, 19:12 UTC. |
| Dec 13 | EIP-8483 changed: the registration fee is a fixed 0.0005 ETH for good (no moving fee), and the proof can use any leaf of the key ([EIPs #12923](https://github.com/ethereum/EIPs/pull/12923)). Toni Wahrstätter added as author. hegota-devnet-0 still not launched; its spec page has not changed since Dec 12. |
| Dec 12 | E-SHRINCS posted ([magicians](https://ethereum-magicians.org/t/30740)): PQ accounts without frames, small everyday signatures. A proposal only. |
| Dec 11 | Joseph Lubin: MetaMask will publish a PQAI roadmap "over the coming months" ([X](https://x.com/ethereumJoseph/status/2131403618687267123)). Consensys published plans for Besu QBFT (Dec 7) and Lineth (Dec 10: BLS12-381 in January, hash-based later). |
| Dec 12 | hegota-devnet-0 has not launched (target was Dec 11). ACDC #194 is listed for Dec 24, not Dec 22. A pq-orbit EIP was opened ([EIPs #12904](https://github.com/ethereum/EIPs/pull/12904)), and one for an ML-DSA-44 verifier ([#12902](https://github.com/ethereum/EIPs/pull/12902)). |
| Dec 11 | **EIP-8141 moved to the lean-sphincs set:** 5,646-byte signature, 36-byte key, 21,200 gas, and the P-256 verifier removed ([EIPs #12912](https://github.com/ethereum/EIPs/pull/12912)). The old 7,740-byte set is gone. A PQ send is now about 384K gas by my arithmetic. |
| Dec 11 | PQ-CL #9: pq-orbit spec cleaned up (6,144 core + 2,048 orbit seats). How validators consolidate is undecided: new fields in the EIP-8483 contract, or EIP-8148 in Hegotá. Decision Dec 15. |
| Dec 11 | The EF plan site removed its "timeline review in January 2027" line. It now lists pq-orbit as targeting Q1 2027, "Hegotá or Izar, not chosen yet". |
| Dec 10 | Checked [forks](forks.md), [calls](calls.md), [threat](threat.md), [what is PQAI](what-is-pqai.md) and the README against sources. Main fixes: EIP-8483 is scheduled, not proposed; leanXMSS is 1,894 bytes; the consensus choice is pq-gasper or pq-orbit, in January; EIP-8433 was not moved to Izar, it was not taken further; the PROOF frame and withdrawal-credential choices are breakout agreements, not ratified; six quotes were summary wording and now use the speaker's words; the $10M line is Drake's, not the EF's. |
| Dec 10 | Checked [implementations](implementations.md) and [research](research.md) against their sources. Fixed: verifier gas is 82,952 (the repo moved on); the Base gas numbers were replaced upstream by fork measurements (about 1.26M upgrade, 0.40M send); the SLH-DSA verifier post says 812,127 gas; the CPerezz post is not on record as the reason the breakout dropped SETCODEFROM. |
| Dec 10 | Wrote [Hegotá scope](hegota-scope.md): the state going into ACDE #251. Execution side has 4 scheduled, 19 considered, 3 proposed; EIP-7851 is still formally declined. |
| Dec 10 | Re-checked the five research docs against original pages and rewrote [who does what](who-does-what.md). Main corrections: Tornado Cash is down to about $399M; Coinbase's 2027 goal is "as close to 100% as possible"; Ledger does have experimental ML-DSA signing; XRPL has not picked a scheme; Avalanche named ML-DSA and SLH-DSA; Solana has a draft key-registry spec; ZKsync's year-end target is "built and proposed"; EIP-8479 and ERC-8291 are unmerged pull requests; BIP-361 has two phases, not three. |
| Dec 10 | Read the rest of the saved EIPs: 8288 in full, 8365, 8433, 8015, 8310, 7819. New in the docs: aggregation section, the staged `0x00` wind-down, keystore rules for stateful keys. EIP-7819 is a clone opcode, not a key-retirement EIP. |
| Dec 10 | Added research docs: [custody](custody.md), [wallets](wallets.md), [L2s and bridges](l2s-bridges.md), [BN254 apps](bn254.md), [other chains](other-chains.md). Correction: BN254 is "treat as insecure", not shown broken. Correction: a draft seed-phrase standard for user keys exists (ERC-8499) but has no leanSPHINCS type. |
| Dec 10 | Read the primary EIP texts. Corrections: frames carry signatures in PROOF frames checked by built-in verifiers; EIP-8141 requires EIP-7851; a PQ send costs about 380K–520K gas because of signature bytes; 0x00 validators' funds lock at the switch fork (EIP-8530 draft). See [tech](tech.md). |
| Dec 10 | ACDC #193 — FOCIL formally out of Hegotá. EIP-8483 and EIP-8365 scheduled. Glamsterdam stays Jan 26 (Lido's Feb 2 request declined). I\* named Izar. Consensus path not chosen. |
| Dec 10 | Francesco D'Amato's [Day 6 note](https://x.com/fradamt/status/2131170183687401652) makes the case for pq-orbit: small stakers keep proposing and stay a reserve for a minority fork; EL and CL "maybe even in Q1". Forum replies push back on the censorship-resistance claim and ask about stateful-key safety. |
| Dec 10 | Ethlabs publishes pq-orbit: PQ consensus by Q1 2027 with no aggregation |
| Dec 9 | Ben Edgington, "The view from the chair #0": no consensus path chosen yet |
| Dec 9 | leanSPHINCS parameters chosen (5,646-byte signatures). First audit starts. EIP-8151 gets a permit-compatibility exception. |
| Dec 8 | pq-devnet-2: 65,536 validators signing leanXMSS on all eight consensus clients |
| Dec 7 | ACDT #106 — broad support for a PQ-only Hegotá. Forkcast launches its PQAI page. Safe publishes its migration article. |
| Dec 8 | EF "PQAI #2: Cryptographic War Mode". Hegotá on mainnet Q1 2027. "Until Ethereum is post-quantum on Mainnet, the EF is in war mode." |
| Dec 8 | First PQ-EL breakout picks SETSELFDELEGATE over SETCODEFROM. PQ-CL #8 launches pq-devnet-2 and hears FastPath. |
| Dec 7 | NYT: the AI labs' finding involves elliptic curves |
| Dec 6 | Justin Drake and the EF: BN254 can no longer be trusted. Tornado Cash users told to withdraw. |
| Dec 6 | Ethlabs: "Ethereum Accounts Can Be PQAI Today" (bunker mode) |
| Dec 5 | Anthropic + OpenAI joint statement on cryptographic weaknesses. No methods published. |
| Dec 3 | ACDE #250 — FOCIL's champions withdraw it. All six EL clients back removal. Glamsterdam mainnet penciled for Jan 26. |
| Dec 4 | PQ-CL #7 — single-layer leanXMSS adopted |
| Dec 3 | Justin Drake: "cryptographic war mode". Claims an improved classical attack on elliptic curve discrete log. Custodians should migrate in 8–12 weeks. |
| Dec 3 | Vitalik: the transition is mostly a wallet job |
| Dec 3 | Cloudflare CEO: "This is no longer a drill." BTC under $51k. |
| Dec 2 | ONCD, NSA and CISA urge faster post-quantum migration |
| Dec 2 | EF moves its goal to 2027 |
| Dec 1 | EF: "ready to meet the PQAI challenge." 17 of the 21 cryptographers on the Cryptography Incident Review Group have contributed to Ethereum R&D. |
| Nov 30 | Anthropic publishes lattice research (a quantum algorithm against lattice problems) |
| Nov 27 | pq-devnet-1: 10,000 validators, 20 nodes |
| Nov 23 | First PQ devnet |

## November 2026

| Date | What |
|---|---|
| Nov 27 | Strawmap revision adds leanSPHINCS frame to Hegotá |
| Nov 30 | ACDT #105 — PROOF frame picked to carry the PQ signature |
| Nov 26 | ACDC #192 — FOCIL decision put off two weeks. Glamsterdam ships unchanged. Hoodi date locked. |
| Nov 25 | PQTS #19 — leanSPHINCS goes into the next EL devnet without aggregation |
| Nov 24 | EF "PQAI #1": Keccak-256 as the one hash |
| Nov 23 | EF "PQAI #0": a target |
| Nov 19 | ACDE #249 — five Hegotá scope options, from normal fork to minimal PQ fork |
| Nov 18 | PQ-CL #2 — validators without a PQ key are exited at the fork |
| Nov 15 | Mike Neuder: harden first, keep options open |
| Nov 12 | ACDC #191 — EIP-8483 proposed for Hegotá. Quick Slots declined. |
| Nov 11 | **Ethlabs publishes pqai27.** The term starts here. |
| Nov 9 | Potuz asks for a minimal viable PQ fork |
| Nov 3 | Devcon 8, Mumbai. Justin Drake keynote. December 2028 target. |

## Earlier in 2026

| Date | What |
|---|---|
| Oct 10 | Second Post-Quantum Research Workshop, Cambridge. AI cryptanalysis raised next to quantum. |
| Oct 8 | SETCODEFROM and restricted ecRecover considered for Hegotá. ML-DSA precompile declined. |
| Oct 6 | Glamsterdam live on Sepolia |
| Sep 7 | EF Protocol sets December 2029 target |
| ~Sep | ACDE #245 — Frames becomes Hegotá's EL headliner |
| Aug 27 | EIP-8141 scheduled for Hegotá |
| Spring | ACDE #233 — Frames first rejected as headliner |
| Jan 29 | EIP-8141 enters the EIPs repo |
| Jan | EF Post-Quantum Security team set up, led by Thomas Coratger |
