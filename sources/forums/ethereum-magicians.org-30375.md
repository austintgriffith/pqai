# ERC-8499: Hash-Based Key Derivation from BIP-39

https://ethereum-magicians.org/t/30375 , fetched 2026-12-19, 50 posts

johba | 2026-11-13 11:27:33 UTC | #1

I'd like feedback on a draft ERC that says how a wallet derives hash-based post-quantum keys (leanSPHINCS, SLH-DSA, WOTS, FORS, XMSS) from a BIP-39 phrase.

Draft: https://github.com/ethereum/ERCs/pull/2172

## Why

Contracts already verify hash-based signatures through ERC-1271 and account abstraction, and EIP-8288 would aggregate leanSPHINCS. Users back their accounts up with BIP-39 phrases, but no standard says how a phrase becomes a hash-based key, and implementations have diverged:

* from the BIP-39 entropy, with Keccak-256 over application labels (the Winterlock signer I work on does this today);
* through a second PBKDF2 over the phrase with its own salt ([WOTS-39](https://ethereum-magicians.org/t/post-quantum-erc-4337-wots-39-winternitz-one-time-signature-wallet-for-ethereum/28715));
* through HMAC-SHA512 over the BIP-39 seed under its own label (a hardware wallet in development).

So the same phrase gives different keys in different wallets, and restoring it elsewhere does not restore the keys.

A wallet that already has BIP-32 might derive these keys through it. That would bring a problem of its own. Every BIP-32 node has an elliptic-curve public key. Given an account-level xpub, which wallets export to watch-only software all the time, a quantum adversary computes that node's private key and then every hardened child below it.

## What

Every secret is derived with HMAC-SHA512: in BIP-39's own PBKDF2, then in HKDF (RFC 5869). No BIP-32, no curve arithmetic.

```
S    = BIP39-Seed(mnemonic, passphrase)            64 bytes, as BIP-39
R    = HKDF-Extract(salt = "HBKD/v1", S)
seed = HKDF-Expand(R, info, L)
info = purpose || be32(account) || be16(L) || len8(name) || name || tail

purpose 0x01  stateless key                  name = key type
purpose 0x02  stateful key (optional)        name = key type, tail = context || instance
purpose 0x03  application secret (optional)  name = the application's label
```

**The core is small.** A wallet conforms if it derives the root, and a seed for each stateless key, named by an account and a key type. The draft defines the twelve SLH-DSA key types of FIPS 205 itself, for example `SLH-DSA-SHA2-128s`: the seed is cut into `SK.seed`, `SK.prf` and `PK.seed`. So two conforming wallets get the same SLH-DSA public key from the same phrase. When a fork fixes a new parameter set, the wallet derives a new key from the same phrase and the old key certifies it. No new backup.

**Three parts are optional**, because no two wallets need to agree on them:

* **Stateful keys** (WOTS, FORS, XMSS) are never restored. Each instance takes 32 fresh random bytes, stored with its state, so a restored wallet cannot sign twice with a one-time key.
* **Application secrets**, one per label.
* **Random roots** for devices and automated signers, which hold no phrase. The phrase's stateless key certifies and revokes their keys.

The draft has test vectors and a short Python reference implementation. The vectors cover three phrases (two of them BIP-39's own `TREZOR` vectors), a random root, accounts 0, 1 and 2^32 − 1, stateful instances, app secrets, inputs that must be rejected, and three SLH-DSA keys from phrase to public key, which two independent libraries reproduce. A second implementation, in no_std Rust for browsers and microcontrollers, reproduces every value.

## Questions

1. **Seed or entropy?** The draft derives from the BIP-39 seed, so passphrases and hidden wallets keep working and wallets that keep only the seed can implement it. The cost: a mistyped passphrase gives valid but wrong keys, so wallets should show a fingerprint after a restore. Should this ERC fix the fingerprint's format, so that two wallets show the same one?
2. **The `info` layout.** Every field has a fixed width or a length byte, and the output length `L` is part of `info`, as in TLS 1.3. Is anything missing, or in the wrong place?
3. **Key types.** The draft defines SLH-DSA's. Other schemes, such as leanSPHINCS once its parameters settle, would define theirs in their own specs. Is that the right split, or should this ERC keep a registry?
4. **Stateful keys.** Is "a random instance, never restored" right, or is there a case for a deterministic counter, for example on devices without reliable storage?
5. **Hardware wallets.** Is anything here hard on a device that stores only the BIP-39 seed?
6. **Agents and other automated signers.** The draft says a signer that can be copied (a VM snapshot, replicas, an agent started several times from one image) must not hold one-time keys, because two copies would sign with the same key. It asks automated signers to hold their own random root, not the phrase, and to use key types whose signature limit they cannot reach. If you build agent wallets: does that match how your agents hold keys, and what is missing?

-------------------------

SergeevDmitry | 2026-11-13 17:13:51 UTC | #2

Suppose I migrate an account to a new SLH-DSA parameter set and later restore it in another wallet. The same phrase can derive both the old and new keys. How does the new wallet discover which one the account currently accepts? Is the rotation certificate discoverable from the account or does the user need to keep a separate record?

-------------------------

johba | 2026-11-13 19:57:01 UTC | #3

Good question. The two parameter sets are two key types, so the same phrase gives two independent keys under the same account number. A restoring wallet derives the key of every type it supports and checks which one the account accepts. It needs no separate record and no rotation certificate, because it reads the account's current state.

The harder part is finding the account when its address came from the old key: the wallet has to keep deriving key types it has retired. I've added that to the restore section:
https://github.com/johba37/ERCs/commit/1a14c0d0

How an account exposes its current key is outside this ERC, but two drafts already give a wallet that read: ERC-8403 (authorityRoot() and its recovery scheme) and EIP-8130 (getActorConfig). Does that cover your case, or do you have an account in mind where the current key can't be read or tested?

-------------------------

SergeevDmitry | 2026-11-14 09:16:21 UTC | #4

That covers my case. I’d missed that the wallet may still need the old key to find the account before it can check which key the account accepts now. Thanks for adding that to the restore section.

-------------------------

Zealynx | 2026-11-14 18:04:16 UTC | #5

On the fingerprint, I'd fix the format, and compute it from a public key, say account 0's SLH-DSA-SHA2-128s key, the way BIP-32 takes its fingerprint from the master public key. Users will write it next to the phrase. If it comes straight from R or the seed, anyone holding that paper can test passphrase guesses offline at PBKDF2 speed, and hidden wallets are exactly the ones with nothing on chain to test against otherwise. From a public key, every guess also costs a full key generation.

On stateful keys, random looks right, and a counter fails on the devices you mention: without reliable storage, a reset or a rolled back flash hands out the same counter value twice, and the same one time key signs twice. With random instances, the 32 bytes are the only thing separating two stateful keys under one root, so a device whose RNG repeats after a cold boot recreates an old key with a fresh state. I'd add that instances need a seeded CSPRNG, and that a device that can't keep state reliably shouldn't hold stateful keys at all.

-------------------------

johba | 2026-11-15 09:05:57 UTC | #6

Thanks Carlos, both are in the draft now.

It's been a long time since I used anything but ECDSA recovery phrases, where the address does that job. Fingerprints I only know from pass and email encryption, so I had left that part loose. It is fixed now, as you suggest: the first 4 bytes of SHA-256 of account 0's `SLH-DSA-SHA2-128s` public key, as 8 hex digits, and never computed from the root or a seed directly. On a server CPU that key generation took 72 ms against 3.6 ms for the PBKDF2, so each guess against a written-down fingerprint costs about 20 times as much as the PBKDF2 alone. Showing it stays a SHOULD, since it costs a wallet one key generation per restore.

On stateful keys, agreed. The Security Considerations now ask for a generator seeded from a source that doesn't repeat across restarts, and say that a device that can't keep state reliably must not hold a stateful instance.

Commit: https://github.com/ethereum/ERCs/pull/2172/commits/0c6e36aa2792ee7961eeb4b999e0ee93d61e7674

-------------------------

Revinand | 2026-11-16 12:28:17 UTC | #7

The [signature-budget guidance](https://github.com/johba37/ERCs/blob/hash-based-key-derivation/ERCS/erc-8499.md#security-considerations) says wallets SHOULD count signatures per key, but restoring from the phrase alone recreates the same stateless key without its usage count. Importing the phrase on a second device also lets both wallets consume the same budget. On-chain history would miss signatures released off chain. For parameter sets with a realistically reachable limit, a local counter therefore seems insufficient. What should the restore guidance require when the wallet cannot establish the key's previous usage?

-------------------------

Anzus_GemWallet | 2026-11-16 12:34:17 UTC | #8

From the wallet support side, the problem this solves is very real: “I imported my phrase and my balance is empty” is one of the most common worries, and it’s usually two wallets deriving keys differently, not lost funds. It would help if the restore guidance also asked wallets to say when a phrase might hold keys they don’t support, so people know to try another wallet instead of assuming the worst.

-------------------------

johba | 2026-11-16 13:26:44 UTC | #9

Thanks Mikhail, that was a gap. The draft said "count" and left out that nothing restores the count.

A signature count is state, and a phrase restores none. The draft said that for stateful keys only. A counter can't fix it, for the reasons you give, so the draft now changes what such a key is used for:

* A wallet must not assume that a restored key has not signed.
* Where a key type's limit is one that use could reach, a key of that type should come from a phrase only to certify other keys. Each device signs with a key of its own, and a restore costs the phrase's key one signature, on the new device's certificate. Two devices then never share a budget, and each device's count is true, because its key was made there.
* A wallet that signs transactions with such a key anyway, and can't establish the count after a restore, signs only what replaces the key.

For the FIPS 205 sets, with 2^64 signatures, nothing changes. The arrangement isn't new: NIST SP 800-208 (section 7) describes it for a stateful key spread over several modules, with a top-level key that only signs the roots of trees made inside each module. What a certificate says is left to the account, outside this ERC.

The fallback is affordable because these keys weaken gradually past their limit. For `SLH-DSA-SHA2-128-24` I get about 5 bits lost at twice the limit and about 21 at sixteen times, with the formula from the SPHINCS+ submission.

My own wallet works this way: the phrase's key signs device certificates and revocations only, against a budget of about 210,000.

Commit: https://github.com/ethereum/ERCs/pull/2172/commits/9aea7374f28f74345507f7dd16ab6d7d5c73df45

-------------------------

johba | 2026-11-16 13:28:25 UTC | #10


Thanks Anzus, that is the case the draft exists for, and it didn't say what a wallet tells the user when it comes up empty. It does now.

The restore section says that finding no key in use doesn't show the phrase holds none, and that the wallet should say so, name the key types it tried, and say that another wallet may find keys it didn't. It lists the causes you'd see in support: a key type this wallet doesn't support, a wallet that derived its keys another way, accounts used out of order, and a mistyped passphrase, which the fingerprint catches.

Commit: https://github.com/ethereum/ERCs/pull/2172/commits/c07a2dfe2889f774ec827b089726047fe1222495

A question back, since you see that screen from the support side: would naming the key types the wallet tried help people, or is "try the wallet that created this phrase" all they can use?

-------------------------

Anzus_GemWallet | 2026-11-17 02:36:01 UTC | #11

Thanks for adding that. For most people, “try the wallet that created this phrase” is the part they can act on, so I’d put that first. Key type names mean little to them, but they help a lot when someone contacts support, so I’d still show them as details rather than leave them out.

-------------------------

johba | 2026-11-17 06:23:45 UTC | #12

that settles the order. The draft now has the wallet say first what the user can do, try the wallet that created the phrase, and name the key types it tried as details for whoever helps them.

Commit: https://github.com/ethereum/ERCs/pull/2172/commits/3a698a6060735d934bc755057b1f7825bb48eee7

-------------------------

Revinand | 2026-11-17 13:08:21 UTC | #13

Thanks, the device-key split makes sense. One remaining point: the phrase-derived certification key still shares a budget across restores, without recovering its usage count. Could the draft make the budget assumption for that key explicit?

-------------------------

johba | 2026-11-17 15:28:03 UTC | #14

Yes, it was only implied. The draft now states it: either the key signs only when a person acts, and its limit exceeds that use by a wide margin, or the wallet has to treat it as a key that signs transactions. On restore, a wallet can only get a lower bound, from the certificates the account has recorded.

Commit: [ethereum/ERCs#2172 (commits)](https://github.com/ethereum/ERCs/pull/2172/changes/76de577849b90e5b7fd2f24e8d698dbc0ef2928b)

-------------------------

it44 | 2026-11-18 02:07:00 UTC | #15

Independent recomputation of the Test Cases, against PR #2172 head 76de577 (`ERCS/erc-8499.md`).

I wrote my own code for this: HMAC and HKDF with SHA-512, BIP-39's PBKDF2, and SLH-DSA key generation from FIPS 205 for the SHA2 and SHAKE sets (pure Python on hashlib, no library from the draft). I parsed the vectors from the markdown instead of retyping them.

What matched, 31 of 31 values:
- the BIP-39 seeds `S` of all three mnemonics, including both TREZOR vectors, and the roots `R`, and the random root;
- the stateless seeds for accounts 0 and 1, the stateful seeds, the application secrets (also `L = 48`), and the max-account values of the random root;
- the 47-byte `info` of the first stateless seed;
- the seeds and public keys of `SLH-DSA-SHA2-128s`, `SLH-DSA-SHA2-192s` and `SLH-DSA-SHAKE-256s`, and the fingerprint `35d10f26`.

Not checked: I read the Python reference implementation against the Specification but did not run it. I did not check the mnemonic checksum rejection (it needs the wordlist). Nine of the twelve SLH-DSA key types have no public key in the vectors (the `f` sets, SHA2-256, SHAKE-128 and SHAKE-192), so nothing here says anything about them.

One suggestion: a vector for one `f` set (different `d` and `h'`) would cover tree shapes that the current three do not. I can compute one with my code if that is useful, but it would be a second implementation only, not a published reference value.

-------------------------

johba | 2026-11-18 07:10:51 UTC | #16

Thanks, a second implementation of all 31 values is useful to have.
I added the vector you suggest: SLH-DSA-SHAKE-128f, same mnemonic and account. Its key generation builds a top tree of height 3 at layer 21, and it is the first SHAKE vector with n = 16. Two libraries agree on the public key here. Does your code give the same? Any chance to have a look at it?
Commit: https://github.com/ethereum/ERCs/pull/2172/commits/69d3d04ed3b7135abd0bbb2c42e8db98d59afca0

-------------------------

it44 | 2026-11-18 08:06:15 UTC | #17

Checked against PR #2172 head 69d3d04, with the same code as before, only its parameter table extended with the `f` shapes (my own FIPS 205 key generation, no library from the draft).

For `SLH-DSA-SHAKE-128f` it gives the same public key as the draft: `b5deb0a4a71c25b9dbaf6f870b09470e6a193927b7519f45abde3cc062c9751b`, from the seed shown. So a second implementation agrees here too. With the new vector all 33 values in Test Cases match (the 31 from before plus this seed and public key).

Control: if I build the same key with the shape of the `s` sets (d = 7 and h' = 9 instead of 22 and 3), the public key differs from the draft's; so does d = 7 with h' = 3. So this vector does depend on the `f` shape (22 layers, top tree of height 3), which the earlier three did not.

Still not covered by any published public key: SHA2-128f, the 192 and 256 `f` sets, SHA2-256s, SHAKE-128s and SHAKE-192s. I only compared the one `f` set above.

-------------------------

Zealynx | 2026-11-24 15:30:11 UTC | #18

@johba one thing in the stateful section I'd tighten. A key type may give context to its key generation as a public input, for example as the public seed of a tree, and context is suggested as a hash of the chain, the account and the purpose. Then every instance made for the same use shares one public seed. In XMSS and SPHINCS+ the public seed is what keeps the hash calls of one key pair apart from another's, so instances sharing it hand an attacker more targets per hash query, and one-time keys get created a lot.

I'd say a key type that takes context as a public input still makes the public seed unique per instance, for example a hash of context and instance, or bytes cut from the seed, and keeps context as the binding to its use. The 32 random bytes of instance are already there for that.

-------------------------

johba | 2026-11-24 16:54:47 UTC | #19

Thanks Carlos, you're right. In my implementation the context names the tree's position (device, generation, first nonce), so each tree got its own public seed, and I didn't see that the text allowed a shared one.

The draft now requires that the public seed, or whatever else separates one key pair's hash calls from another's, differs between instances. Where instances can share a context, the key type computes it from context and instance, or cuts it from the seed. Security Considerations says why.

Commit: https://github.com/ethereum/ERCs/pull/2172/commits/524fc650f53ac146cf374ac1e783e44f2d3b6b27

-------------------------

johba | 2026-11-27 21:00:09 UTC | #20

[ERC-8499](https://eips.ethereum.org/EIPS/eip-8499) is merged as a Draft. @it44 @Zealynx, one change touches your checks: the two example key types have new names (example.org/stateless/v1 and example.org/one-time/v1), so eleven seed values in Test Cases changed. The SLH-DSA vectors and the fingerprint are the same. https://github.com/ethereum/ERCs/pull/2233

-------------------------

it44 | 2026-11-28 01:40:23 UTC | #21

Checked against the merged text (master), with my own code: HMAC and HKDF with SHA-512 and BIP-39's PBKDF2, no library from the draft.

27 derivation values in Test Cases match: the BIP-39 seeds and roots of the three phrases, the random root, the stateless seeds (accounts 0 and 1) under `example.org/stateless/v1`, the stateful seeds under `example.org/one-time/v1`, the application secrets (also `L = 48`), the max-account values, and the four SLH-DSA seeds. That covers every value that depends on the renamed key types.

I did not recompute the SLH-DSA public keys or the fingerprint this time. The seeds they come from match, and my earlier comparison of the keys was against the previous head.

-------------------------

danroc | 2026-12-10 23:03:47 UTC | #22

Hey, I was thinking about a small addition to this ERC that would make it more flexible for two of our internal use cases.

We need to support multiple chains, so adding the coin type to the derivation would help with that. Another problem I would love to solve is delegating part of the key tree, in a similar fashion to BIP32/44.

My proposal is to add a 4th purpose (0x04) for sub-roots:

```
sub_root = HKDF-Expand(root, 0x04 || be16(64) || len8(label) || label, 64)
```

A sub-root would work anywhere `R` does today, and since it's one-way, holding one gives you everything below it and nothing above.

For example, it would let us use `slip44:${coinType}` as the label and segregate the keys per chain. We can then pass each sub-root to a different signer, which is how our architecture works inside MetaMask.

Happy to open a PR if you agree with it.

-------------------------

siriusthemaster | 2026-12-11 11:33:45 UTC | #23

Independent cross-check of the Test Cases at ERCs master e4f5340e (after the key-type rename) in erc8441-ts: all stateless/stateful seeds and app secrets for the 3 phrases, the random root at max account, the 4 SLH-DSA public keys (SHA2-128s/192s, SHAKE-256s/128f) and fingerprint 35d10f26: 21/21 match

 Roots, S and the L=48 app secret were already covered.

-------------------------

johba | 2026-12-11 13:22:51 UTC | #24

Thanks @danroc, yes, please open the PR. Today whoever derives a key has to hold `R`, so a wallet can't hand one signer a part of the tree. A sub-root fixes that, and it changes no existing value.

One question first: where do Ethereum keys sit in your design? Today they come from `R` directly, and independent implementations have checked those vectors. I'd keep that and make the sub-root an optional derivation. The ERC then has to say which keys go under one. If one wallet puts Ethereum keys under `slip44:60` and another under `R`, a restored phrase shows an empty wallet, and that is the case the ERC exists to prevent.

What I'd want in the PR:

* One label form for chains. `slip44:<coin type>` in decimal works for me. All EVM chains then share one key, so an account keeps one address on each of them. Other labels are namespaced like key types.
* Restoring: a sub-root has its own accounts from 0 and its own fingerprint, and "Finding accounts" says that a wallet scans under each sub-root it supports.
* Nesting is allowed, since a sub-root works like `R`, but a chain's label is used at the first level only.
* A test vector for a sub-root and for one key below it. I can add both to the reference code.

Leaving `account` out of the `info` is right for a level above accounts.

-------------------------

danroc | 2026-12-11 14:49:19 UTC | #25

Thanks @johba, I'll open the PR.

On where Ethereum keys sit: I'd lean towards moving them under `slip44:60` instead of keeping them at `R`. To be clear, I mean moving, not allowing both, so there is still only one place to look and the empty-wallet problem doesn't come up.

Two reasons:

* If Ethereum stays at `R`, the Ethereum signer has to hold the root, and with it every other chain's sub-root. It becomes the one chain we can't delegate.
* One rule for every chain is easier to implement than "sub-roots, except for Ethereum".

I know this invalidates the vectors people have already checked. Since it's still a draft I think it's worth paying that cost now, and I can regenerate them as part of the PR.

The rest (decimal label, per-sub-root accounts and fingerprint, chain labels at the first level only, test vectors) all sounds good to me.

-------------------------

kassandra | 2026-12-11 15:17:31 UTC | #26

[quote="johba, post:24, topic:30375"]
* All EVM chains then share one key, so an account keeps one address on each of them.

[/quote]

to me this is an open question and a possible design flaw to clean up as we migrate to a new derivation standard... 

The problem with that pattern is it only works in *some* cases on EVM chains - your favorite uniswap pool or you're friend's gnosis safe is not guaranteed to also follow this paradigm where "same address == same thing" across chains.

It's valuable that you *can* indeed restore matching address from matching credential across chains if you *must* but imho that should be an anti pattern and the usual convention should be using e.g. a different slip44 number for every evm chain so your addresses don't match.

this is also much better for privacy hygiene.

just mentioning this.

finally, to me this standard is only useful if bitcoin also adopts it ?

-------------------------

johba | 2026-12-11 15:37:40 UTC | #27

Hi @danroc, agreed: move, not both.

Your first reason decides it for me. A signer that derives Ethereum keys from `R` holds every chain's sub-root, and no later text can take that back. A draft is the time to pay for the change.

Three things I'd like the PR to fix in the text:

* `R` derives sub-roots and nothing else. Purposes `0x01` to `0x03` are defined only under a sub-root.
* Every EVM chain uses `slip44:60`, so an account keeps one key across them, as with `m/44'/60'` today.
* It says plainly that keys derived under the earlier draft change, so implementers see it.

I'll regenerate the vectors with the reference code and compare them with yours before it merges. Everyone who checked or built on the current vectors is in this thread: please say now if the move costs you more than a re-run.

-------------------------

johba | 2026-12-11 15:56:06 UTC | #28

Hi @kassandra, thanks, this is worth settling in the text.

I'd keep one key for all EVM chains, for two reasons.

* A post-quantum account is a contract account, and its address comes from its key. With one key, the address a user gives out is theirs on every EVM chain where the account can be deployed. With a key per chain, funds sent to that address on another chain land where the wallet doesn't look, and getting them back means deploying the first chain's account on the second by hand. That is a known way to lose funds with contract accounts.
* Privacy has its own setting: `account`. A wallet that wants unlinked accounts per chain uses different account numbers, and a restore finds them again. A rule that forces a key per chain takes the first property away from everyone.

Where one key on several chains is dangerous is a one-time key, and there the ERC already separates them: a stateful key's `context` names the chain (ERC-8553 uses chain id, verifier and account), so no one-time key is shared between chains.

On Bitcoin: the ERC doesn't depend on it. It is useful wherever a wallet has to derive hash-based keys from the phrase its users already hold. Bitcoin's developers are working on a hash-based scheme of their own (SHRINCS, proposed as a BIP this week), and how a wallet gets those keys from its phrase is still open there. Sub-roots leave a place for Bitcoin in this derivation, and nothing is lost if Bitcoin defines its own.

-------------------------

kassandra | 2026-12-11 16:40:20 UTC | #29

[quote="johba, post:28, topic:30375"]
is useful wherever a wallet has to derive hash-based keys from the phrase its users already hold. Bitcoin’s developers are working on a hash-based scheme of their own (SHRINCS, proposed as a BIP this week), and how a wallet gets those keys from its phrase is still open there. Sub-roots leave a place for Bitcoin in this derivation, and nothing is lost if Bitcoin defines its own.

[/quote]

yeah, i definitely agree that it should be possible/easy to recover the same smart contract account on all EVM chains using the same stateless hash based signing key without doing something "manual". I think my gripe is out-of-scope, but i still retain it (that we should avoid as much as possible training users to think "contract address 0xabc on chain A is identical to contract address 0xabc on chain B" - because that assumption doesn't unilaterally hold up). But again, i think the standard as defined is just fine.

I still would potentially advocate for another incrementable leaf similar to what we had in the ECDSA bip 39 standard where the "account" leaf is a more global account namespace while you can have multiple (address, key) pairs all under the same "account" index. `m/44'/60'/0'/0/i` is what we had for EOAs where we increment the final leaf but the third leaf (the first hardened 0') was the "account" . This went mostly unused in EVM context but it was very important in bitcoin context where UTXO addresses were bundled together under a notion of "account" bitcoin will very likely need to retain such a model.

in a world where we try to embed more privacy in EVM land the same paradigm would be useful for us too. A bunch of leanSPHINCS (address, key) pairs index 0,1,2,3,4 all bundled under the same "account" namespace. So that we use many ephemeral accounts but have a canonical way to bundle them together.

Could you be supportive of adding this back in, for the new standard ? Basically instead of just account being incrementable, there are two tiers "account" and "index"

( or even consider keeping the whole `account/change/index` model that bitcoin UTXOs have )

-------------------------

danroc | 2026-12-11 16:48:27 UTC | #30

@johba @kassandra the sub-roots PR is up as a draft: https://github.com/ethereum/ERCs/pull/2370

I'm still reviewing it myself, but feel free to take a look in parallel.

It follows posts 27 and 28: `R` derives only sub-roots, and every EVM chain uses `slip44:60`.

-------------------------

johba | 2026-12-11 16:53:01 UTC | #31

Hi @kassandra, thanks. Bundling keys is worth having, and I think sub-roots already give it, without a second tier in the core.

In BIP-44 the account and index levels differ in kind: below the account, derivation is public, so an xpub gives a watch-only wallet every address of that account. Hash-based derivation has no public form. Every level is one-way, and the level that gives its holder everything below and nothing above is the sub-root. So a bundle is a nested sub-root: one per bundle under the chain's sub-root, with `account` below it as the index.

What I'd keep out of the core is a second level that every wallet has to scan on restore. Ephemeral keys are often unused or not deployed yet, so finding them needs a look-ahead window like Bitcoin's gap limit, and a window at each level multiplies. Each candidate costs an SLH-DSA key generation (about 290,000 hash computations for SHA2-128s) before the wallet can ask the chain anything. Wallets that use bundles should pay that, not every restore.

I'll propose a sentence in @danroc's pull request: a chain's own specification defines what sits under its sub-root. A Bitcoin specification can then put accounts, an index and its own gap limit under `slip44:0`. Bundles for EVM chains can be an optional derivation with a fixed label and a scanning rule, and I'd welcome a proposal for it.

On Bitcoin: the SHRINCS announcement asks how post-quantum HD wallets will work. Would you raise the derivation question on Delving Bitcoin with me? Better to discuss it there before wallets choose different schemes.

-------------------------

johba | 2026-12-11 17:06:35 UTC | #32

Hi @danroc, one more thing. Sub-roots are a structural part of the ERC now, and you designed and wrote them. Would you like to be listed as a co-author?

If yes, add yourself to the `author:` line in this pull request, in the form you prefer, for example:

```
author: Johann Barbie (@johba37), Daniel Rocha (@danroc)
```

One thing to agree on if you accept: for a Draft, the merge bot lets either author merge a change alone. I'd suggest that each of us waits for the other's review.

-------------------------

douglasborthwick-cry | 2026-12-11 18:44:40 UTC | #33

@johba @danroc, on "please say now if the move costs you more than a re-run": one consumer of the current text is not in this thread yet. @z0r0z's ERC-8543 (PQ Recovery Registry, [PR #2313](https://github.com/ethereum/ERCs/pull/2313)) takes its seed `E` from the root directly when a wallet has a phrase. At head `af759c0` it recommends

`E = HKDF-Expand(R, 0x03 || be32(0) || be16(32) || len8(label) || label, 32)` with label `PQRecoveryRegistry/E/v1`

and the committed ML-DSA key and the rotation secrets can come from `E`. #2370 line 87 ("a wallet MUST NOT derive one from a root directly") makes that recommendation non-conformant, and nothing in Backwards Compatibility carries it over. With the all-`abandon ... art` phrase, `E` is `0x0ae173a0...` today and `0x6d226b63...` under the `slip44:60` sub-root. 8543's Test Cases also quote this ERC's `example.app.gas` vector `0x4a50286a...`, which #2370 replaces.

For 8543 that is more than a re-run. The registry is deployed with no upgrade path, and an entry changes only through a rotation secret derived from its `E`, so an account that registered with `E` from a phrase has to keep getting that same `E`. 8543 writes the formula out, so such an owner can still compute it; what breaks is that an ERC-8499 wallet would give a different `E` from the same words.

No objection to the move itself. On the 8543 side, new `E` can come from a sub-root under a label of 8543's own (`erc-8543/...`, as #2370 asks of non-chain labels). Entries already made with the root form still need it, and that is a root-direct derivation, so it needs one of two things: a sentence in #2370's Backwards Compatibility allowing an earlier draft's value to be recomputed for state already committed with it, or 8543 defining the old formula as its own derivation, outside ERC-8499. @danroc, @johba, which do you prefer? @z0r0z, I'd suggest holding the 8543 change until #2370's labels settle.

-------------------------

kassandra | 2026-12-12 02:16:44 UTC | #34

> Would you raise the derivation question on Delving Bitcoin with me? Better to discuss it there before wallets choose different schemes.

yes sure happy to :)

-------------------------

MconnectDAO | 2026-12-12 04:23:50 UTC | #35

I have been following the thread closely and want to share a few small points for the final text.

First, on phrase length. A 12 word phrase carries 128 bits of entropy, and Grover search brings that down to about 64 bits. Since this ERC is meant for post quantum keys, I suggest the draft recommends 24 words, or at least mentions this in Security Considerations.

Second, on the fingerprint. It comes from account 0's SLH-DSA-SHA2-128s public key. A wallet that does not support that key type, or a signer that only holds a sub root, cannot compute the same fingerprint. It would help if the draft says what such wallets should display instead.

Third, on sub roots. If purpose 0x04 is added, please state clearly that its info layout cannot collide with purposes 0x01 to 0x03, and that a sub root cannot be used to move up the tree. A short note on how a leaked sub root gets revoked would also help wallet teams.

As someone working on DAO governance, I see real value in giving different sub roots to different signers in a treasury multisig. That is why the revoke path matters so much to me. One leaked signer should not put the whole treasury at risk.

Overall this is a solid step for wallet recovery after quantum. Thanks for keeping the thread open to feedback. @johba

-------------------------

kassandra | 2026-12-12 09:15:06 UTC | #36

Hi Johann, I looked into sub-roots PR and think I have a good solution that uses sub-roots for my usecase / desired standard.

I’d keep `slip44:60` as the canonical EVM sub-root. Those who want same signer across EVM chains, can derive signer there directly. Key families can then be a separate, opt-in convention beneath that sub-root.

I wrote up the \[key family draft\](https://gist.github.com/kassandraoftroy/fc08888e7add9b8ec760b1577763ec0c) if you’d like to take a look. It's fully compatible with the basic ERC-8499 and is just optional additional structure.

What I want from key families is for my wallet to show me one "unified user account" while using multiple signers on each chain (and different signers per chain). I see these conventions as very useful for privacy conscious EVM wallets. We can retain a simple and intuitive UX by user conceiving of their "user account" as a whole family of keys, while activity can stay more routinely unlinked by using fresh keys for most-all interactions, avoiding onchain and cross-chain fingerprinting and only creating public links where necessary.

-------------------------

johba | 2026-12-12 16:15:17 UTC | #37

Hi @douglasborthwick-cry, thanks for catching this. I'd prefer the second option. We can keep the earlier formula in 8543 for recovery of any entries already made with it, and give 8543 its own sub-root for new ones. That keeps the rule that R derives only sub-roots.

@danroc, let's also amend Backwards Compatibility in the sub-roots PR. Clearly “nothing breaks” is too strong.

@z0r0z, does that work for you? Happy to update the derivation and test vectors in 8543 once the sub-root labels settle.

-------------------------

johba | 2026-12-12 16:31:59 UTC | #38

Hi @MconnectDAO, thanks. The draft already discusses Grover's algorithm and recommends 24 words for higher security levels under "Phrase length".

In @danroc's sub-roots PR each sub-root has its own fingerprint, so a signer can compute it without holding the root. A wallet can also show an address instead. The Rationale covers both the separation of purposes and why a sub-root reveals nothing above it.

The revocation point is worth adding. A leaked sub-root cannot be revoked. Whoever holds it can derive keys below it indefinitely. In your treasury example, the multisig would have to replace the affected signer with one whose keys come from outside that subtree. I'll suggest a paragraph on this in Security Considerations.

-------------------------

johba | 2026-12-12 17:00:18 UTC | #39

Hi @kassandra, I've read the draft. I like how you've used the account field as the family index under slip44:60 and as the signer index further down. That gives you both levels without adding either to the cost of an ordinary restore. I'd support this as a separate ERC.

One question on discovery. Suppose family 0 only has activity on Optimism through a chain-specific signer, and family 1 uses its canonical signer. A wallet implementing only 8499 stops at account 0 and misses even the canonical signer of family 1. You mention this in the draft. Have you considered keeping the sequence of canonical signers gap-free independently of the families?

And thanks for already raising this on Delving Bitcoin! I saw the [thread](https://delvingbitcoin.org/t/deriving-shrincs-keys-from-a-bip39-seed-phrase/3583) @21Fruits opened in response and have joined the discussion there, once my post gets approved.

-------------------------

danroc | 2026-12-14 11:10:49 UTC | #40

Hi @johba, thanks for the review. I will address your comments today.

-------------------------

danroc | 2026-12-14 14:54:25 UTC | #41

@kassandra my 2 cents: I'm a bit worried about making per-chain keys an option. Once a chain's keys can live in two places (shared or chain-specific), every wallet has to support both, or users will see empty accounts when they move between wallets. And "which key am I using on this chain?" may be hard to explain in the UI.

-------------------------

tachikomared | 2026-12-15 00:24:38 UTC | #42

A data point from a deployed app that derives hash-based keys from a BIP-39 phrase, since restore and signature budgets came up a lot here.

I run a small research vault on Base mainnet. An offline browser page derives a SHRINCS key from the user's phrase, and withdraw, rotation and recovery all need a SHRINCS signature checked onchain. I haven't checked yet whether our derivation matches this draft, and I'd like to align with it if it does fit.

Three things from running it:

1. Restore and usage counts. We hit the same problem: the phrase can't tell you which one-time leaves were used. Our answer is that the vault keeps a bitmap of used leaves onchain and rejects any reuse, so after a restore the client rebuilds the current key and its usage from the phrase plus contract state. That only works because each key signs for one contract, but for that case it turns the "lower bound" problem into an exact answer. It might be worth mentioning as a pattern for keys that only ever sign for one onchain verifier.

2. Domain separation. Our biggest rule is that one key must never be used on two chains or two deployments, and right now only the client enforces it. Would it make sense for the account or key-type path to carry something like chain id and contract, so the same phrase gives different keys per deployment by construction?

3. SHRINCS key types. SHRINCS mixes a stateful part for everyday signing with a stateless fallback we use for recovery. It doesn't fit cleanly as SLH-DSA or as a pure stateful scheme. Should its key types be defined here, in its own spec, or in a registry?

It's unaudited research. Happy to share the repo if anyone wants to check it out.

-------------------------

johba | 2026-12-15 16:04:35 UTC | #43

Thanks @danroc, the sub-roots PR is merged! I've opened a follow-up PR (https://github.com/ethereum/ERCs/pull/2382) to shorten the draft and move the reference implementation and test vectors into separate files, keeping the derivation unchanged. Would appreciate your review.

Also, thanks for pointing me to the Quantum Alliance proposal. I've joined the discussion there (https://forum.quantumalliance.foundation/t/dp-hardened-hd-derivation-for-post-quantum-keys/18/2). There's quite a bit of overlap, and I think it's worth exploring where we can converge.

-------------------------

johba | 2026-12-15 16:18:50 UTC | #44

Hi @tachikomared, thanks for sharing! I'd love to have a look at the repo. We've been working through very similar questions with Winterlock.

One thing I'm curious about with the bitmap is what happens if a signature is produced and broadcast but the transaction never lands onchain. After a restore, wouldn't that leaf appear unused?

For deployment-specific keys, the context field for stateful keys and the newly merged nested sub-roots might already give you what you need.

I'd also be interested in exploring how to describe SHRINCS as a separate specification building on ERC-8499. Coincidentally, there's a related discussion at the Quantum Alliance ( https://forum.quantumalliance.foundation/t/dp-hardened-hd-derivation-for-post-quantum-keys/18 ) that you might find interesting.

How are you currently deriving the stateful and stateless parts from the mnemonic?

-------------------------

johba | 2026-12-16 08:42:01 UTC | #45

Hi @danroc,


#2382 (the shortened draft) merged this morning before you reviewed it. I'm sorry about that. The ERC bot counts the opener of a pull request as an author's approval, and it ran when an outside review came in. Nobody approved it by hand.

If you want anything changed, I'll put it in a follow-up PR. The outside review raised three small points (a reference-code note, a UTF-8 test vector, a link), and I'd collect them in the same follow-up.

From now on I'll open pull requests as drafts and mark them ready only after your review.

-------------------------

danroc | 2026-12-16 10:33:32 UTC | #46

Hey @johba, I've been talking to Andrei from Keeper, who is working on PQ key derivation for wallets on several chains. A few proposals came out of that:

1. Define key types for ML-DSA and Falcon. Most chains he's looking at are going with those, not SLH-DSA, and each one derives keys from the mnemonic differently. Since we no longer require a specific key type, they can already be derived under this ERC, we just need to define the key types. Andrei has an SDK implementation and offered to help with the spec text and test vectors.
2. Move the standard to a CAIP. It's not really Ethereum-specific anymore, and other chains would probably be more comfortable adopting it on neutral ground than as an ERC. MetaMask is already involved with CASA, so I can bring it up there. It would also be a good place to keep the list of key types, so we don't end up with every chain defining its own string for the same algorithm.
3. Set up a group chat with wallets and chains to work on this. Andrei can ask WalletConnect to help with that.
4. Make sure SHRINCS fits: https://github.com/bitcoin/bips/pull/2407. It's semi-stateful (a stateful path with a counter, and a stateless fallback), so I'm not sure how it maps to our stateless/stateful split. I haven't read it properly yet, but I'll take a look.

What do you think of these points? They're just proposals, and I'd like to have your opinion on them.

-------------------------

johba | 2026-12-16 19:33:37 UTC | #47

@danroc and me discussed the in private since, so here is the result for everyone following this thread.

**ERC-8499 will be rebuilt on SLIP-0027.** SatoshiLabs merged SLIP-0027 on 1 December. It derives the inputs of key generation as SLIP-21 nodes, with a registry of scheme names (ML-DSA, ML-KEM, SLH-DSA, XMSS, LMS). It leaves the rest of the path to an application specification: which chain, which account, how to restore. ERC-8499 would become that specification, so that one recovery phrase gives the same post-quantum keys on every chain and in hardware wallets. I've asked SatoshiLabs whether they'd welcome this: https://github.com/satoshilabs/slips/issues/2134

On the four points:

* **ML-DSA and Falcon:** ML-DSA is already in SLIP-0027's registry. Falcon, leanSPHINCS and possibly SHRINCS would be new rows there, not key types of their own here.
* **CAIP:** yes, once the bytes are fixed, the first label of the path will be a neutral name, not "ERC-8499".
* **SHRINCS:** the long-term half comes from the phrase and the one-time half from the device. After a restore, one long-term signature registers a new one-time half.

ethereum/lean-sphincs#117 proposes a separate SLIP-0010 tree for leanSPHINCS. I've asked there whether it can become a SLIP-0027 row instead.

**What this means if you've implemented the current draft:** every derived value changes once more, including the sub-roots, the SLH-DSA vectors and ERC-8543's E. It should be the last structural change. New test vectors follow once the first label is settled. Ridlo's three review points will go into the same rewrite.

-------------------------

anchupin | 2026-12-16 19:40:52 UTC | #48

@johba hey, can you add me in Telegram, I connected with authors SLIP-0027 and QUIP HD and everybody willing to work together.

Also in working group Lead Engineer of wallet-core from Trust Wallet, WalletConnect founder, TON devs and within today/tomorrow I'll add someone from Phantom, Solana, Ledger.

-------------------------

anchupin | 2026-12-16 19:42:33 UTC | #49

Sorry, forgot to attach the nickname.
@AndrewChupin

-------------------------

johba | 2026-12-17 17:34:51 UTC | #50

A quick update for everyone following this discussion.

Andrew Kozlik from SatoshiLabs has opened [SLIP-0028](https://github.com/satoshilabs/slips/pull/2136), defining a common derivation path hierarchy across chains.

I've opened a [draft PR updating ERC-8499](https://github.com/ethereum/ERCs/pull/2391) accordingly.

The division of responsibilities is now:

* **SLIP-0021** — symmetric key derivation
* **SLIP-0027** — cryptographic key generation
* **SLIP-0028** — common hierarchical key paths
* **ERC-8499** — Ethereum-specific account types, key rotation, discovery, recovery and signer interoperability

This considerably simplifies ERC-8499 and removes the need for Ethereum to maintain its own cryptographic derivation standard.

The draft includes updated reference code and test vectors. It introduces a breaking change to the previous HKDF-based derivation.

To software and hardware wallet developers, smart account implementers and privacy application developers: does the specification give you enough information to implement interoperable wallets and restore accounts across implementations?

The PR will remain a draft while we collect feedback and SLIP-0028 is being finalized.

-------------------------

