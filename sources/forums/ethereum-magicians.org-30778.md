# leanXMSS Signing Protection Interchange

https://ethereum-magicians.org/t/30778 , fetched 2026-12-14, 1 posts

ManuNLP | 2026-12-14 14:21:31 UTC | #1

Discussion thread for a new EIP: a signing protection interchange format for leanXMSS keys, based on [EIP-3076](https://eips.ethereum.org/EIPS/eip-3076).

https://github.com/ethereum/EIPs/pull/12926

**Problem.** A leanXMSS key has `2**32` leaves, and signing two different messages at the same leaf may let anyone forge signatures at it. Since the consensus specs now let the signer pick the leaf of each signature, a validator or builder that moves to another client must bring the leaves it has used, or the new client may reuse them. Clients currently keep this history in private formats, and none can export it.

**Proposal.** The EIP-3076 format, with one new field per key: `used_leaf_ranges`, the ranges of leaves the key may have used. A range may contain unused leaves, so:

* a client signing at leaves 0, 1, 2… exports a single range;
* a client placing leaves by message type exports about one range per type;
* merging two ranges is always safe, so files stay small.

fter import, a signer refuses any leaf inside a range, on top of the EIP-3076 conditions for blocks and attestations. Builder keys use the same format, with no blocks or attestations.

-------------------------

