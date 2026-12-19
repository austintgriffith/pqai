# Frames, explained simply

*As of 2026-12-10, with the Dec 17–19 text changes added. From [EIP-8141](https://eips.ethereum.org/EIPS/eip-8141) (a Draft, scheduled for Hegotá; copy in `sources/eips/`). Details will move. The exact version with all the numbers is in [tech](tech.md#frame-transactions-eip-8141).*

## One sentence

**Today the protocol checks your signature. With frames, your account checks it, using whatever rule its code says.**

That is the whole idea. Everything else follows from it.

## Why it is needed

- Today every transaction has one signature slot, and it only fits one scheme: ECDSA. The protocol itself checks it.
- ECDSA is the thing being replaced. A new scheme has nowhere to go.
- Frames remove the slot. The transaction no longer has a signature field at all.
- Instead, the transaction is a list of steps. Some steps prove who you are. Some steps do the thing you wanted.

## What a transaction looks like

**Today:**

```
from, to, value, data, gas, nonce  +  one ECDSA signature
```

**With frames:**

```
sender, nonce, max fee
frame 0
frame 1
frame 2
...        (up to 64)
```

Each frame is one step: a target, some data, a gas limit, and a **mode**. The mode says what kind of step it is.

## The four kinds of step

| Mode | Plain meaning | Who is "calling" |
|---|---|---|
| **PROOF** | "Here is a signature. Check it." | nobody; it runs no account code |
| **VERIFY** | "Account, do you accept this?" | the protocol |
| **SENDER** | "Do this, as me." | your account |
| **DEFAULT** | "Do this, as the protocol." (setup jobs, like deploying an account) | the protocol |

How they fit together:

1. **PROOF frames go first.** Each holds a public key, a message hash and a signature, and names a verifier. If the signature is good, the transaction now carries a **claim**: "this key signed this message". If it is bad, the whole transaction is invalid.
2. **A VERIFY frame runs your account's code.** The code asks "is there a claim from a key I trust?" If yes, it says **APPROVE**. It cannot change anything; it only looks and answers.
3. **SENDER frames run only after approval.** This is the actual send, swap or call.

APPROVE comes in two parts, and they can come from different accounts:

- **Approve execution:** "yes, this transaction may act as me."
- **Approve payment:** "yes, I will pay the gas."

That split is how someone else can pay your gas. Their account approves payment in its own VERIFY frame.

## A send, step by step

You have a post-quantum account and send 1 ETH.

| Frame | Mode | What happens |
|---|---|---|
| 0 | PROOF | Carries your leanSPHINCS signature (about 5.6 KB). The built-in leanSPHINCS verifier checks it. Result: a claim. |
| 1 | VERIFY | Your account code checks the claim is from your stored key. It approves execution and payment. |
| 2 | SENDER | Sends 1 ETH, as you. |

A 2-of-3 multisig is the same with more PROOF frames, and account code that counts claims.

## If you never migrate

A plain account with no code still works. The protocol gives it **default code**: approve if the transaction proves an ECDSA signature from this address. So an old-style account can send frame transactions today's way. Frames do not force anyone to move.

## Moving to a post-quantum key, in one transaction

| Frame | Mode | What happens |
|---|---|---|
| 0 | PROOF | Proves your old ECDSA key signed this. |
| 1 | PROOF | Proves your new leanSPHINCS key signed this. |
| 2 | VERIFY | Default code approves, on the ECDSA claim. |
| 3 | SENDER | "Set delegate": turns ECDSA off and points the account at wallet code. |
| 4 | SENDER | The wallet code, now running, checks the leanSPHINCS claim and stores the new key. |

- The last two succeed together or not at all. If setup fails, ECDSA stays on.
- **You keep your address.**
- Turning ECDSA off is a separate EIP (7851). It is permanent. See [retiring the old key](tech.md#retiring-the-old-key).

## Who checks the signature

Two options:

- **Built-in verifiers.** Two of them: ECDSA and leanSPHINCS (P-256 was dropped Dec 11). Cheap. Only PROOF frames can use them; a contract cannot call them. Their signature bytes are also cheaper: 48 gas a byte instead of 64, since Dec 19.
- **Any contract**, if it is "pure": it only computes, reads no storage, calls nothing but precompiles. This is how other schemes (Falcon, a STARK) work without a fork. It costs full EVM gas.

## What this gives you

- **A new signature scheme without a new address.**
- **Change your rule later.** New key, new scheme, multisig, spending limits: it is account code.
- **Someone else pays gas**, built in.
- **Batches.** Approve and swap in one transaction, both or neither.
- **Room for aggregation later.** Because signatures sit in their own PROOF frames, a later fork can replace all of a block's signatures with one proof ([EIP-8288](tech.md#aggregation-eip-8288)).

## What it does not do

- **It does not make you quantum-safe by itself.** It lets you choose a new scheme. It does not choose one for you or move anyone.
- **It does not turn off your old key.** That is EIP-7851, and EIP-8151 for contracts that check signatures themselves.
- **It does not make PQ cheap.** A PQ send is about 290K gas under the Dec 19 text (about 345K on the Dec 14 parameters) because the signature is big. Cheap comes with aggregation, which is a later fork.
- **No SELFDESTRUCT.** Inside a frame transaction, SELFDESTRUCT reverts, at any depth, even when it is only used to send ETH. Other transaction types are unchanged. In the text since Dec 17 ([EIPs #12946](https://github.com/ethereum/EIPs/pull/12946)); the reason is a replay that could charge a payer twice.

## Things that trip people up

| You might think | Actually |
|---|---|
| "Frames are a new account type." | No. Frames are a new **transaction** type. Any account can be the sender. |
| "My account becomes a smart contract." | Only if you migrate. A plain account uses default code. |
| "PROOF frames run my wallet's code." | No. PROOF only checks a signature and leaves a claim. VERIFY runs your code. |
| "The built-in verifiers are precompiles." | No. Contracts can't call them. Only PROOF frames can. |
| "What I sign is a Keccak hash." | Not any more. Since Dec 17 the signing hash is 40 bytes of SHAKE256. Its first 32 bytes are not the old Keccak hash. Wallets and tools that rebuild the hash must change. |
| "The signature is part of what I sign." | No. You sign the claim and the signature's length, not its bytes. Someone relaying it can swap in another valid signature, so code must trust claims, never signature bytes. |
| "This is ERC-4337." | Same goal, different layer. 4337 does it with contracts and a separate mempool. Frames put it in the protocol. 4337 accounts need a second migration to use frames. |
| "`tx.origin` is the user." | Not reliably. In VERIFY and DEFAULT frames it is the protocol's address. |

## Limits worth knowing

- Checking who you are must fit in 100,000 gas to use the public mempool. A big contract-checked proof won't fit and needs a private route.
- Up to 64 frames per transaction.
- Wallets have to estimate gas per frame. The RPC methods for that are not finished.

## Words

| Word | Meaning |
|---|---|
| Frame | One step in a transaction |
| Mode | The kind of step: PROOF, VERIFY, SENDER, DEFAULT |
| Claim | "This key signed this message", left behind by a good PROOF frame |
| Verifier | The thing that checks a signature: built in, or a pure contract |
| APPROVE | What account code says to allow execution, payment, or both |
| Default code | The built-in rule for accounts with no code: accept an ECDSA claim from this address |
| Paymaster | An account that approves payment for someone else's transaction |
| Atomic batch | Frames that all succeed or all fail |

## Still open (Dec 19)

- Settled Dec 11: the EIP uses the 5,646-byte leanSPHINCS set. Open again Dec 14: the repo moved to 6,772 bytes; the change to the EIP is an open pull request ([EIPs #12932](https://github.com/ethereum/EIPs/pull/12932)).
- Which hash users see as the transaction ID. The interop log says the 32-byte signing hash; the EIP text still hashes in the signatures too. The change was closed unmerged ([EIPs #12974](https://github.com/ethereum/EIPs/pull/12974)); the devnet-1 draft still lists it.
- Whether the transaction format switches to SSZ.
- Keyed nonces and recent roots (wanted by privacy apps) were declined for Hegotá on Dec 17.
- Whether the 100,000 gas cap goes up.

All of these are in [Hegotá scope](hegota-scope.md).

## Read next

- Exact rules and numbers: [tech](tech.md#frame-transactions-eip-8141)
- A 16-post walk-through by someone else: [saved thread](../sources/tweets/2026-12-09-leo_glisic-how-will-eoas-migrate.md)
- What it costs: [cost per send](tech.md#cost-per-send)
