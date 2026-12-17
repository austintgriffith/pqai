# Who authorized the key that signed this transaction?

https://ethresear.ch/t/26439 , fetched 2026-12-17, 4 posts

johba | 2026-12-16 08:13:52 UTC | #1

**Update, 16 December:** grants are now dated in the code (block time). The diagram and the current state are in [the reply below](#post_3).

A treasury requires post-quantum signatures. A member signs a payment with a valid hash-based key. Should the treasury count that vote if an ECDSA key enrolled the signer after the treasury stopped trusting ECDSA?

Consider a wallet with two managers. A uses a scheme the treasury trusts for grants. B uses one it no longer accepts. Either manager can enroll the same laptop with identical permissions.

In a [small Lean model](https://github.com/winterlock-eth/winterlock/blob/ec8b1440c006de4f15767caafa27b1522c65bc68/formal/flat-owner/Flat/External/Examples.lean), removing the grant history leaves identical wallet state in both cases. The laptop’s signature verifies either way. The treasury wants different answers.

This question is independent of the authentication mechanism. It arises equally with classical signatures, [post-quantum signatures](https://ethresear.ch/t/so-you-wanna-post-quantum-ethereum-transaction-signature/21291) and [signatureless proofs of knowledge](https://ethresear.ch/t/post-quantum-signatureless-authorization-with-recursive-verification/26196).

I implemented this using an ERC-1271 contract owner and a Safe transaction guard. The owner verifies each grant when it takes effect and stores a 32-byte commitment per credential, linking it to the issuing credential’s authorization history. Rotation and recovery extend the same chain.

At payment time, the guard reads the commitment for each credential whose vote counted. Anyone can supply the links from the registration events. The guard hashes them, checks the result against the live commitment and applies the Safe’s own rules to the verifier used at each step. It never needs the old signatures.

Different Safes can impose different requirements on the same owner, without the owner knowing their policies.

In a [local Safe 1.5.0 test](https://github.com/winterlock-eth/winterlock/blob/ec8b1440c006de4f15767caafa27b1522c65bc68/formal/flat-owner/SOLIDITY.md#local-measurements), checking three links added 15,351 gas over checking only the current signer’s profile for the same one-owner payment.

The prototype checks roles and verifier profiles. A [proposed extension](https://github.com/winterlock-eth/winterlock/issues/262) would bind each grant to its block, so a treasury could accept earlier ECDSA grants while refusing later ones. [ERC-8373](https://ercs.ethereum.org/ERCS/erc-8373) applies a related cutoff to signed statements.

Would you require the full path back to the first manager, or accept a later checkpoint independently approved by the treasury?

-------------------------

TMerlini | 2026-12-15 19:10:55 UTC | #2

Nice framing. This is the same question we hit in ERC-8373, one layer up, for signed statements rather than Safe votes. To your closing question, 8373 ended up with both answers, used in different places:

* **Full path by default.** A key is in force only through an unbroken chain from an anchored genesis. Each rotation is signed by the predecessor's PQ key, and each link is judged under the algorithm and policy in force at that link's anchor time, never under today's.
* **A checkpoint only if it was designated in advance.** A recovery can skip the broken part of a chain, but only through a route that was itself anchored before the incident (a recovery-route designation), so a treasury can't be handed a fresh "trusted checkpoint" after the fact.

Three things from our test vectors that may save you time with the block-binding extension:

1. **Decide whether the cutoff is a block number or a time, and don't mix them.** Consecutive blocks can share a timestamp, and several grants can share a block. A checker that orders by block, tx and log index gave the wrong answer for a time-based cutoff in exactly those cases. We now carry the anchor time explicitly and use position only to order events within a time (ethereum/ERCs#2361, successor-paths vectors).
2. **"Can't verify" is not "reject".** If a grant's issuer can't be established (say ownership is unknown at that point), we hold everything after it, with the reason recorded, rather than dropping the grant and letting later grants look clean.
3. **Commit to the verifier per link, and allow no alternatives.** A verifier must not try other schemes or message forms until one passes. Otherwise a scheme transition becomes a downgrade path.

The vectors are CC0 in ethereum/ERCs (assets/erc-8373). Happy to run them against your Lean model if that's useful.

-------------------------

johba | 2026-12-16 08:11:24 UTC | #3

Thanks, this helps. Since the post, each grant is dated in the code: every link carries its block time, so the "proposed extension" above is now implemented.

![history-diagram|690x418](upload://i4BoPz8yUykmoFIywKhbR5CeWRZ.png)

On your points:

* **One unit.** We use block time only. Order within one second comes from the hash chain, which is execution order. Your point led us to check Arbitrum: its sequencer may date a block up to 24 hours early, and a transaction forced in through the delayed inbox keeps its inbox time. A treasury on Arbitrum should set its cutoff 24 hours early.
* **"Can't verify" is not "reject".** On-chain, the path must hash to the live value, so a missing link fails the whole check. A wallet that shows the path should say "cannot check" when it cannot load the events.
* **One verifier per link.** Each link commits to one full verifier profile, with no fallback form.
* **Checkpoints.** We keep the full path. If we add checkpoints, the Safe sets them in advance by its own vote, as you describe.

We ran your vectors before asking. [This note](https://github.com/winterlock-eth/winterlock/blob/bb041f285c803348d9690637d65cf528d4ad109e/contracts/test/fixtures/erc8373/README.md) translates the cutoff, rotation and revocation sets, and the successor-path set from #2361, into grant histories and runs them against the owner and the guard. 40 cases have a counterpart and give your expected result, 5 differ on purpose (listed with reasons), and 81 have no counterpart. Could you check whether we read your cases correctly?

-------------------------

TMerlini | 2026-12-16 09:44:01 UTC | #4

Thanks for running them, and for pinning the blobs and digests. I rechecked cases.json against our files on my side: all 126 names and copied expected members match, every mapped case gives the ERC's decision, and the counts are 40 / 5 / 81 as you say.

Your reading of the five differences is right:

* t == R (cutoff 15, revocation 2): the in-force interval is \[B, R), so the vector refuses at R on time alone. Ordering by execution inside the second is a fair choice on-chain. It is exactly where a time reader and a position reader disagree, so declaring it is the right call.
* cutoff 16: yes. A chain that resolves to zero bindings is refused even before the cutoff, and your guard has no "a binding must exist" rule.
* held_rotation_admission 7 and 8: yes. We require the successor's anchor time to be strictly later than the tip's, because one block has one timestamp. Your hash chain gives you an order we don't have, so admitting is consistent for you.

Two small notes:

* cutoff 3 (post-cutoff, no companion) could arguably be mapped. After the move to M, the only classical signature left is L0's, and you refuse a grant by a replaced key, which matches the ERC's REJECT. Keeping it as no counterpart is also defensible, since your reason for refusing is not the ERC's.
* cutoff 12 and 32–34: comparing only the decision is fine, but these are the cases where the ERC says unverifiable rather than refuted. Your guard refuses both the same way, so the wallet's "cannot check" is where that distinction lives.

The Arbitrum point applies to us too: an ERC-8373 anchor time on an Arbitrum-based chain has the same latitude, so a consumer cutoff there needs the same margin. I'll raise it with the co-authors for the security considerations.

-------------------------

