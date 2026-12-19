# EIP-8559: leanXMSS Signing Protection Interchange

https://ethereum-magicians.org/t/30778 , fetched 2026-12-19, 3 posts

ManuNLP | 2026-12-15 08:18:57 UTC | #1

Discussion thread for a new EIP: a signing protection interchange format for leanXMSS keys, based on [EIP-3076](https://eips.ethereum.org/EIPS/eip-3076).

https://github.com/ethereum/EIPs/pull/12926

**Problem.** A leanXMSS key has `2**32` leaves, and signing two different messages at the same leaf may let anyone forge signatures at it. Since the consensus specs now let the signer pick the leaf of each signature, a validator or builder that moves to another client must bring the leaves it has used, or the new client may reuse them. Clients currently keep this history in private formats, and none can export it.

**Proposal.** The EIP-3076 format, with one new field per key: `used_leaf_ranges`, the ranges of leaves the key may have used. A range may contain unused leaves, so:

* a client signing at leaves 0, 1, 2… exports a single range;
* a client placing leaves by message type exports about one range per type;
* merging two ranges is always safe, so files stay small.

fter import, a signer refuses any leaf inside a range, on top of the EIP-3076 conditions for blocks and attestations. Builder keys use the same format, with no blocks or attestations.

-------------------------

Zealynx | 2026-12-15 15:20:28 UTC | #2

One case the format could pin down: a key that arrives with no used_leaf_ranges at all, because it comes from a keystore backup, an older version 5 file, or a client that never exported. With EIP-3076 an empty history only means less protection. Here a missing field can't mean "nothing used", since the signer picked the leaves and the chain doesn't show them all. Saying that an importer MUST treat a key with no ranges as unknown and refuse to sign until it gets a range, or until an operator explicitly marks it fresh, would carry over the rule the ERC-8553 thread settled on: a record can show what was signed, never that nothing was. It may also help to say that two clients running the same key at once (the failover setups people already run with BLS) must each own disjoint ranges, since the file describes history, not who is allowed to sign next.

-------------------------

cnupy | 2026-12-18 17:48:30 UTC | #3

Hi, I work on Lido tee-signer, an open remote signer that runs in TEEs.

I support this format.

+1 to treating a key with no ranges as unknown. Every registered key has already used leaf 0 for the proof of possession.

Failover: disjoint ranges stop leaf reuse, not double votes, so it still needs shared slashing protection.

An option to consider: list free ranges instead of used ones. A missing or cut range then means those leaves can't be signed, which fails safe without an extra rule.

-------------------------

