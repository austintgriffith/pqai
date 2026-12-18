# Derek Chiang | Ethlabs (@decentrek), 2026-12-18

https://x.com/decentrek/status/2133929780953366698

Saved 2026-12-18. 15.3K views, 50 reposts, 169 likes at that time. Posted 7:18 AM, Dec 18.

---

I love when core devs take feedback from real companies, and one great example just came up yesterday: a major update to Frame transactions will address a major pain point we've heard from institutional custodians -- that custodians really want to avoid smart contract wallets.

To recap, Ethereum's PQAI roadmap up until now has been centered exclusively around smart contract wallets aka "smart accounts."  There's no such thing as a "PQ EOA."  To go PQAI, one must upgrade their EOA into a smart account (through EIP-7851), or create a new smart account and move funds there.

(technically "bunker mode EOAs" -- EOAs that have never been used -- are also PQAI, but we don't consider them here since they are not a practical option for most use cases)

However, there's a class of users that REALLY love EOAs -- institutional custodians.  In a typical setup, a custodian would generate key shares for a new private key through a distributed key generation (DKG) ceremony, and then distribute the key shares to a number of signers.  The funds are then stored in the EOA associated with the key.  Compromising a single signer doesn't result in any loss of funds because you need key shares from multiple signers in order to sign transactions (MPC).

But you might notice that this setup can technically be done with smart contract wallets too.  For example, you can set up the account as a Safe multisig, and instead of each signer storing a key share, they could just each store a full key, and together the set of keys would control the Safe.  Many companies and DAOs use this setup to secure their treasury, so why don't custodians do it?

It turns out that there are a number of practical reasons preventing custodians from using smart contract wallets:

- Poor security records: smart contracts generally have a reputation of being hard to secure, and indeed most of the major hacks in the past involved smart contract bugs.  Many institutional clients therefore want to minimize risks to their funds by avoiding smart contracts altogether.

- Technical complexity: from the perspective of the custodian, avoiding smart contracts keeps their technical stack smaller and leaner, as they can focus on securely managing keys and not worrying about securing/auditing smart contracts.

- Cross-chain parity: the same DKG/MPC setup can be used to produce keys/signatures for chains using different cryptography, such as Ethereum and Solana.  With smart contract wallets, you'd have to use a completely different SCW implementation for each chain, further adding to the complexity of the stack.

- Regulatory clarity: perhaps most importantly, the key-based custodian setup is well-known to regulators.  Regulators have a risk model for keys in cold storage, and many rules such as capital requirements were written on the basis of that risk model.  To add smart contracts to the stack would require regulators to update their risk model, which may introduce another long battle for crypto custodians to fight just when regulators finally got comfortable with EOA-based fund storage.

For all these reasons, the custodians we've talked to are very distressed by the fact that, to go PQAI on EVM chains, they may have no option but to introduce smart contract wallets into their stack.

But as of yesterday, the core devs meeting in Berlin (sadly I couldn't go myself for baby reasons) decided to ship a major update to Frame transactions -- accounts can now authenticate with leanSPHINCS without any smart contract code, through a mechanism called the "default account."

The "default account" is essentially the logic that a code-less account will run when it sends a Frame transaction.  Code-less accounts could be EOAs, but with another upcoming EIP (7851), they could also be "empty accounts" that run no contract code but rather run the default account.  These "empty accounts" would be created via CREATE2 factories just like smart accounts today, so they are not tied to ECDSA keys at all and suffer no PQAI vulnerabilities.

So what does the default account actually do?  It validates transactions using whatever crypto schemes the chain natively supports, which in the case of Ethereum will include leanSPHINCS.  In short, with the default account and EIP-7851, it's now possible to create leanSPHINCS accounts that depend on no smart contract code!!  This is as close to a "leanSPHINCS EOA" as we've ever gotten -- it's only not technically a EOA because the account address would not be derived purely from the leanSPHINCS public key like EOAs today do, since the accounts would still be created via CREATE2 factories.  But just like EOAs, the accounts run no contract code.  That's the security property that custodians are looking for!

In short, the core devs listened to market feedback, and created a way for users to run PQAI accounts without relying on smart contract code.  The security of the accounts would once again depend on nothing other than the security of the keys themselves -- just like EOAs today.

In fact, I expect the default account to become the most popular way to secure funds even for everyday users, since I expect that most retail wallets will prefer to integrate with the default account rather than any smart contract account, due to its simpler security model.

Some challenges remain -- for example, the default account would only work on chains that support Frame transactions, so it's not clear how a user could have the same account address across chains while using the default account.  However, the account teams at @ethereumfndn @ethlabs_org @Offchain, along with contributions from many wallet teams such as @MetaMask, are currently working on a solution that would "wrap" the default account into a truly cross-chain portable account, while maintaining its security properties.  We will have more to share on that soon!

---

## Replies worth keeping

- **Noah Litvin:** will MetaMask move users into default accounts or smart accounts? **Derek:** "Having an active discussion with them right now!" You can start with the default account and upgrade to a real smart account later, since the default account supports SETSELFDELEGATE.
- **jacopo.eth:** a big deal for offchain signatures, e.g. ERC-8128; with smart accounts every signature check needs an RPC call.
