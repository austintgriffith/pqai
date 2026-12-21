# No need to move out: from EOA to PQ in one transaction

https://ethresear.ch/t/26495 , fetched 2026-12-21, 2 posts. Tweet: https://x.com/nero_eth/status/2134999675530793246 (Dec 21).

Nero_eth | 2026-12-21 12:48:34 UTC | #1

No need to move out: from EOA to PQ in one transaction

Many thanks to everyone involved, particularly lightclient, Derek, Vitalik and Mislav for feedback on this post.

Last week we had the Eisblume interop in Berlin. Core devs sat together for a few days and went through the open items that were left before the spec freeze. The scope for Hegota is small on purpose: it’s only about post-quantum. The minimal viable PQAI forks (MVPQAI) are coming.
So I thought this was a good time to write down where we landed on the future of accounts, which is the part many people care about.

tldr: existing users keep their accounts. With a single transaction, an account switches to a post-quantum key and keeps its address, balances and history. New users never need an ECDSA key.

I’ll start with the problem with today’s accounts and why a migration is needed, and then go through the Hegota scope (luckily it’ll be a relatively small fork), explaining where things landed and where details are still more slushy than frozen.
The problem
Today, an EOA has no code and its address is a hash of the public key, so a transaction is valid if its signature recovers to that address. That’s a protocol rule that the account has no say in.
A quantum computer can get the private key from the public key, and since users reveal their public key the first time they sign, every account that ever sent a transaction is exposed.
Users could move their ETH to a fresh post-quantum account, but their tokens, NFTs, ENS names, approvals and DeFi positions would all still point at the old address. EIP-7702 doesn’t fix that either, because although it gives the EOA code, the old key stays valid and can replace that code at any time.
Frames split the signature check in two
A frame transaction doesn’t carry a signature that the sender is recovered from. It names its sender directly and is otherwise a list of frames, where each frame is a call with a mode. Three of those modes matter here:

PROOF does the crypto. It targets a verifier, e.g. leanSPHINCS, and proves a claim, namely that this key signed this msg. If a proof fails, the transaction is invalid.
VERIFY runs the account’s code, which uses HASCLAIM to ask whether a claim it accepts was proven and, if so, calls APPROVE.
SENDER makes the call as the account, once it’s approved.


Comparison with Bitcoin's SegWit




Object
Frame transactions
Bitcoin (SegWit)




Signature or other authorization proof
PROOF frame
Witness data


Authorization policy
VERIFY frame
scriptPubKey (or committed script)


Operation to execute
SENDER frame
(spending UTXOs is implicit)




Today “the signature is valid” and “the account accepts this signer” are one check, while with frames the first is pure cryptography and the second is up to the account’s code.
The Hegota hardfork in Q1 2027 comes with at least two verifiers, likely more:




Verifier
Scheme
Proof size




SECP256K1_VERIFIER
ECDSA, secp256k1
65 bytes


LEANSPHINCS_VERIFIER
leanSPHINCS, hash-based, post-quantum
6.7 kB



leanSPHINCS is specified in ethereum/lean-sphincs.
EOAs get default code
Since an EOA has no code that could run in a VERIFY frame, the protocol fills in default code that checks a claim, e.g. a secp256k1 signature by the account’s own address, and approves.
Default code isn’t deployed anywhere. It’s virtual code that lets EOAs use frame transactions. When a transaction is verified today, an ECDSA check happens somewhere in the client, and the default code makes that check explicit.
Besides checking ECDSA against the account’s address, the default code can do more, as described below.
Turning ECDSA off
EIP-7851 adds a new kind of delegation, similar to EIP-7702. Today we have 0xef0100 || delegate (EIP-7702), where the old key stays in charge and can upgrade the delegation. The new one, 0xef0101 || delegate, runs the same delegate but switches the key off, which means no more ECDSA transactions and no more EIP-7702 authorizations from it.
To get there, the EOA calls itself in a SENDER frame with SET_DELEGATE_SELECTOR || delegate, and the default code writes the delegation. That’s the last transaction the old key ever approves for the account.
What’s left is choosing a delegate. There are two options:

A wallet contract. Its code decides which claims the account accepts, and it can add whatever it wants on top.
The default code itself. In the Frame Transaction EIP, we reserve an address, DEFAULT_ACCOUNT (0x8141), that stands for the default code. An account with 0xef0101 || DEFAULT_ACCOUNT keeps running the default code, but now it checks a key the user wrote into the Keystore and no longer the ECDSA one.

Where the key lives
The account’s code is only the 23-byte delegation, so the key has to sit somewhere in state. The PQ key goes into the Keystore, which is a shared contract (ERC draft) where every account has rows, one per key, and each row says which verifier checks that key.
Wallets and the protocol read the same rows from a single contract, so users can start on the default code and move to a wallet later without touching their keys.
The migration transaction for EOAs
This is the transaction that moves an existing EOA to the default code:




#
Mode
Target
Data
What happens




0
PROOF
SECP256K1_VERIFIER
address, ECDSA signature
old key signs


1
PROOF
LEANSPHINCS_VERIFIER
new public key, signature
new key signs


2
VERIFY
sender
empty
default code approves


3
SENDER
KEYSTORE
setSigners([row])
Keystore stores the new key’s row


4
SENDER
sender
SET_DELEGATE_SELECTOR, DEFAULT_ACCOUNT, new public key
account becomes 0xef0101 || DEFAULT_ACCOUNT



Both keys sign the transaction’s signature hash, and that hash covers every frame. Frame 3 is a normal call from the account to the Keystore, which writes a row that names leanSPHINCS as the verifier of the new key. Frame 4 checks that the old key signed, reads that row, checks that the new key signed too, and then writes the delegation.
The new key’s signature is a proof of possession. When delegating to a wallet it’s optional, and it’s up to the wallet whether it asks for it. The default code requires it, so users can’t migrate to a key they can’t sign with.
Frames 3 and 4 are an atomic batch, so if the delegation fails, the row is rolled back with it. Users never risk turning ECDSA off and then running out of gas before the key is written, which would permanently lock the account.
From then on, a normal transaction looks like this:




#
Mode
Target
Data
What happens




0
PROOF
LEANSPHINCS_VERIFIER
public key, signature
new key signs


1
VERIFY
sender
public key
default code checks the claim and approves


2
SENDER
anything

sender’s call



The VERIFY frame names the key. The default code hashes it, reads the account’s row for it from the Keystore (one storage slot), and checks the claim with the verifier from that row.
Going to a wallet works the same way. Frame 3 is the set-delegate with the wallet’s address, and frame 4 calls the wallet to set it up (see example 1c from the EIP). Whether the new key has to sign is then up to the wallet.
New accounts skip ECDSA
New users have no old key to migrate from. Their account is created with CREATE2, and its initcode does two things:
# initcode, runs once at the new address
KEYSTORE.setSigners([Signer(keccak256(pubkey), 0, LEANSPHINCS_VERIFIER)])   # id, config (0 = full key), verifier
SETSELFDELEGATE(DEFAULT_ACCOUNT)

SETSELFDELEGATE gives the new account 0xef0101 || DEFAULT_ACCOUNT as its code.
The address is keccak256(0xff || factory || salt || keccak256(initcode))[12:], with the EIP-7997 factory. The address commits to the initcode, and the initcode contains the public key, so nobody can create this address with another key. Users can also compute it off chain and receive funds before anything is deployed.




#
Mode
Target
Data
What happens




0
PROOF
LEANSPHINCS_VERIFIER
public key, signature
key signs


1
DEFAULT
factory
salt, initcode
account is created


2
VERIFY
sender
public key
default code checks the claim and approves


3
SENDER
anything

sender’s call



A DEFAULT frame is a call that needs no approval, so anybody could send frame 1. That’s fine, because all it can do is run this initcode at this address. The account pays for its own creation, so it needs some ETH first.
The same works with a wallet: the initcode sets up the key and ends with SETSELFDELEGATE(wallet).
Using ecRecover after migrating
With EIP-8151, ecRecover returns nothing for a migrated account. That’s intended, because it protects things like permit from a broken key, but it also means old-style signatures stop working. What replaces them depends on how a contract checks signatures.
Some contracts ask the account. Permit2 and USDC, with permit and with transferWithAuthorization from ERC-3009, first look at whether the signer has code. Since a migrated account has 23 bytes of it, they skip ecRecover and call isValidSignature (ERC-1271) on the account. A wallet answers that itself, for example by checking with HASCLAIM that a PROOF frame in the same transaction proved the account’s key over that message.
Some contracts only know ecRecover. Many permit implementations (ERC-2612) are like that, and so is a multisig with fixed owners. Those can’t be changed, so vouching covers them.
EIP-8565 adds a VOUCH opcode that writes to a vouch storage. Before ecRecover gives up on a migrated account, it looks into that account’s vouch storage, at a key derived from the exact (hash, v, r, s) it was called with. If the value there is non-zero, it returns the address as before. Only the account’s own code can write there, nothing but ecRecover reads it, and it’s gone when the transaction ends. In a wallet, that can look like this (simplified):
def vouchAndCall(hash, v, r, s, target, data):
    require(CALLER == ADDRESS)
    key = keccak256(hash || v || r || s)
    VOUCH(key, 1)
    ok = CALL(target, data)
    VOUCH(key, 0)
    require(ok)

Users can still sign with the old ECDSA key, but what authorizes the call is the post-quantum signature on the transaction. A vouch lasts until the end of the transaction, also across frames, so the wallet can clear it right after the call. While it’s set, ecRecover gives the address to anyone who asks with that signature.
The default code does both. The plan is that it answers isValidSignature (ERC-1271) when a contract calls the account, and that it can vouch, both in the account’s own transaction and when the account is called. Then permit, ERC-3009 and similar keep working.
What the default code does
The default code can stay small, because SENDER frames call their target directly, batching is just more frames, and the protocol handles the nonce and the fee payment. There’s no execute, no nonce logic and no signature parsing, which leaves four things.
The following are sketches, as there aren’t PRs for these changes yet.
First, a helper that checks whether one of the account’s keys signed a message:
def proven(key, msg):
    verifier = KEYSTORE.row(ADDRESS, key).verifier   # one storage slot
    return HASCLAIM(verifier, key, msg)              # a PROOF frame proved that key signed msg

Validating runs in the VERIFY frame, which names the key:
def validate(key):
    require(proven(key, sig_hash))
    APPROVE(allowed_scope)   # whatever this frame may approve

The claim has to be over the signature hash, because approving unlocks every SENDER frame that follows. The verifier comes from the account’s own row and never from the transaction, because anyone can deploy a verifier that accepts everything. An EOA that hasn’t migrated names no key and gets the ECDSA check with its own address.
Migrating and upgrading are the same call, a SENDER frame from the account to itself:
def setDelegate(delegate, key):
    if code == 0xef0101 || DEFAULT_ACCOUNT:     # upgrading: default code -> wallet
        require(proven(key, sig_hash))
    else:                                       # migrating: EOA -> default code or wallet
        require(HASCLAIM(SECP256K1_VERIFIER, ADDRESS, sig_hash))
        if delegate == DEFAULT_ACCOUNT:
            require(proven(key, sig_hash))      # the new key has to sign too
    code = 0xef0101 || delegate

Migrating is frame 4 of the transaction above, while upgrading moves an account from the default code to a wallet later on. The keys stay in the Keystore, and the new code is active from the next frame, so the upgrade can be batched with a call that sets up the wallet.
Vouching makes ecRecover return the account’s address for one signature:
def vouch(hash, v, r, s, key):
    id = keccak256(hash || v || r || s)
    if CALLER != ADDRESS:                # called by someone else, e.g. a relayer
        require(proven(key, id))         # the key signed exactly this input
    VOUCH(id, 1)

As the sender, the account calls itself in a SENDER frame, and since that frame only runs after validate approved, the post-quantum signature on the transaction is the authorization. When someone else calls the account, for example a relayer that submits a permit, that transaction has to carry a PROOF frame in which the account’s key signed this exact input. In both cases the vouch is there for the frames that follow and gone when the transaction ends.
isValidSignature answers contracts that can do ERC-1271:
def isValidSignature(hash, signature):   # signature names the key
    return MAGIC if proven(signature, hash) else FAIL

The signature bytes that the contract passes along only name the key. The real signature sits in a PROOF frame of the same transaction, so this works inside a frame transaction that carries that proof.
Signature size
The price of going post-quantum is size: a leanSPHINCS signature is about 6.7 kB, while an entire ECDSA transfer as a frame transaction is about 260 bytes.
The signature hash covers a proof’s claim and its length but not its bytes, and no other frame can read a proof. So a proof can be dropped from the transaction as long as something else shows that the claim holds. EIP-8288 does that with one recursive STARK per block, though its current draft uses its own frame type and isn’t lined up with proof frames yet.
That EIP won’t ship in Hegota, but the plan is to ship it soon after, possibly already in I*.

---

TMerlini | 2026-12-21 13:58:02 UTC | #2

Thanks for writing this up. One transaction, same address, and the new key’s signature as proof of possession is a clean path while ECDSA still holds.
One case I’d like to raise: the migration is authorised by frame 0, the old key’s signature. After the point where ECDSA signatures can be forged, an attacker can send the same five frames with their PQ key in frames 1 and 3, so any account that hasn’t migrated yet is lost to whoever migrates it first. Is the plan to stop accepting ECDSA-authorised migrations at that point, or to accept them only for a key the owner committed to earlier?
The second option is what ERC-8373 (post-quantum anchored key binding, Draft) is for. While ECDSA is still safe, the classical address anchors a binding to its chosen PQ key, so the binding carries an authenticated time before a cutoff. A rule along the lines of “after the cutoff, frame 3 may only add a key that matches a binding anchored before the cutoff” would let late migrations still go through, and only to the key the owner chose. For the default code to check that natively, the binding would need an EVM-readable form that commits to its content ID, which we are discussing with other contributors now. Happy to work through how that could sit next to the Keystore, if it’s useful.
On the verifier side: since the Keystore rows would point at leanSPHINCS, it may help that we re-checked the leanSPHINCS proofs and EthLib’s post-quantum branch independently, built from source on x86-64 and ARM64. Lean’s kernel replayed every module on both, and the compiled files were byte-identical across the two machines. Builds and logs: Vertice-Criativo/lean-proof-replays · Datasets at Hugging Face (run notes: GitHub - Echo-Merlini/independent-runs: Independent derivations and replays for trustless-ai WG and Ethereum Magicians reviews (CC0) · GitHub )
Compute for this work was provided on Deucalion (CNCA/FCCN) under project 2026.00071.INOVIA.VERTICECRIATIVO, awarded by FCT through the BSC AI Factory.

---
