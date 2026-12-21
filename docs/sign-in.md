# Sign-In with Ethereum after PQ

As of 2026-12-17. Nothing here is decided by a core dev call except where marked. The SIWE change is one team's draft; the rest is my reading of the EIP texts.

## The short version

- Today many apps check a sign-in offline: recover the address from the signature, compare. No chain read.
- That check goes wrong after Hegotá. A migrated account's old key still makes signatures that recover to its address.
- The fix is to ask the chain every time: does this account have code, and does it accept this signature?
- How an app checks a leanSPHINCS signature for a sign-in is not specified anywhere yet.

## What changes

A PQ signature does not recover to an address. The address no longer comes from the signing key. So "who signed this?" becomes "does this account accept this signature?", and only the account's code can answer.

Not everyone gets a deployed contract, but everyone who goes PQ gets an account that acts like one:

- Migration is opt-in. An account that does nothing stays a plain ECDSA account.
- An account migrates by delegating to wallet code and turning its ECDSA key off (EIP-7851, scheduled for Hegotá at [ACDE #251](hegota-scope.md), Dec 17). It keeps its address. Its code starts with `0xef0101`.
- The default account is "a simple account for all users" and will support ERC-1271 (lightclient, ACDE #251, Dec 17; not in the EIP-8141 text yet).
- **Dec 21:** the merged EIP-8141 text says the default account answers no ERC-1271 call: a call to it runs empty code. Toni Wahrstätter's [post](https://ethresear.ch/t/26495) the same day says "the plan is" for it to answer ERC-1271, but only inside a frame transaction that carries the proof. So an offline sign-in, with no transaction, still has no answer.

## The four account states an app will see

| Account | Code on chain | Right check |
|---|---|---|
| Not migrated | none | ECDSA recover, as today |
| EIP-7702 delegated | `0xef0100…` | Ask the account (`isValidSignature`, ERC-1271) |
| Migrated, old key off | `0xef0101…` | Ask the account. The old key must fail. |
| Smart account | contract code | Ask the account, as today |

The app cannot tell these apart without reading the chain. So even for an account that never migrated, the offline check is no longer enough.

## The problem Jalil Wahdat raised

[Jalil's note](../sources/tweets/2026-12-17-jalilwahdat-siwe-pqai-migration.md), Dec 17. A draft, asking for feedback. He writes that his team is updating "all our libraries".

- Turning the old key off stops it sending transactions. It does not stop it signing a message. Recovery is only math ([same point for permits](ecrecover-impact.md#two-kinds-of-permit)).
- So an app that recovers the address offline will log in whoever holds the old key. If that key is ever cracked, the attacker gets the session.
- His fix: stop offline checks. Every sign-in needs a chain check.
- His team plans a "verification profile" for SIWE and updated libraries, with app guidance by the end of January. Proposed.
- The risk is what a session can do: API keys, payout addresses. Signing in moves no funds by itself.
- From the replies: the chain in the SIWE message now matters. An account can be migrated on one chain and not on another, and many apps ignore the chain field today.

EIP-8151 does not help here. It changes `ecRecover` on chain. A server that recovers the address in its own code never calls it.

## How the check works for a leanSPHINCS account

This is the open part. My reading of EIP-8141 (text fetched Dec 17) and [pq-frames](implementations.md#pq-frames--rahul-kotharipq-frames).

Apps check contract signatures by calling `isValidSignature` with `eth_call`. There are two ways a PQ wallet can answer, and only one works for sign-in:

| How the wallet answers | In a transaction | In `eth_call` (sign-in) |
|---|---|---|
| `HASCLAIM`: "this transaction carries a proof that my key signed this hash" | Works | Fails. There is no transaction, so no proof. |
| Verifier code in the EVM that checks the signature bytes it is handed | Works, costs gas | Works, and costs nothing |

- The protocol's leanSPHINCS verifier is "claim-only, not a precompile". Contract code cannot call it. It runs only for a proof frame inside a transaction (EIP-8141).
- So a wallet that answers only with `HASCLAIM` cannot sign in to anything. pq-frames found the same for order books: `eth_call` halts.
- A wallet that also carries an in-EVM verifier works with today's ERC-1271 flow. The app's call passes the whole signature and the account checks it. The leanSPHINCS repo has such a verifier, about 80,800 gas to run (repo README, Dec 18), free in `eth_call`.
- Third option: the app checks leanSPHINCS itself. It reads the account's key from the chain and runs a verifier library. That needs a standard place to find the key. A shared keystore is proposed, not agreed ([wallets](wallets.md)).

Which of these the default account does is not written down. "Supports ERC-1271" was said on Dec 17 with no detail.

## Smaller things

- **Signature size.** A sign-in signature grows from 65 bytes to 5,646 bytes (EIP-8141 today) or 6,772 (the repo's 160-bit set). Some backends cap signature size; Safe's rejects over 5,000 bytes ([wallets](wallets.md)).
- **Signature budget.** A leanSPHINCS key signs 130,687 times ([FACTS](../FACTS.md)). Every sign-in uses one. Apps should keep sessions long and not ask for a fresh signature often. My note, not from a source.
- **Bunker Mode Account.** A sign-in needs an onchain transaction first ([implementations](implementations.md)). Jalil adds: don't sign in with one, the signature gives the app the public key.
- **Accounts not deployed yet.** ERC-6492 handles this today. Nothing says how it works with frames.

## What an app should do now

1. Find where you verify a sign-in. If it only recovers an address, change it to check the chain: read the code, call `isValidSignature` when there is code. viem's `publicClient.verifyMessage` checks through the chain; its standalone `verifyMessage` does not.
2. Check on the chain named in the message.
3. Be able to end old sessions that came from ECDSA sign-ins.
4. Don't cap signature length at 65 bytes.
5. Watch for the SIWE libraries update in January.

## Open

- How the default account answers `isValidSignature` outside a transaction.
- Whether `eth_call` or a new RPC method can simulate a frame transaction with a proof.
- Where an app finds an account's PQ key.
- Re-checking live sessions: an account can migrate after it signed in.
