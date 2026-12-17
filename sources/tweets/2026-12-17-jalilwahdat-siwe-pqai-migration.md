# jalil (@jalilwahdat), 2026-12-17

https://x.com/jalilwahdat/status/2133518072371658860

Saved 2026-12-17. 903 views, 3 reposts, 21 likes at that time.

---

Ethereum is changing and wallet/apps infra will have to adapt too!

The SIWE standard powers many of the biggest web3 apps.

A quick note on what will change for SIWE in the context of PQAI:
https://md.1001.digital/d/8caddccaf1324065911db3fdba46624b?view=preview

Please send notes / gaps / ...

---

## The linked note: "SIWE pqai migration"

Read in full Dec 17. A draft he asks for feedback on.

**What is SIWE?** "Sign in with Ethereum" lets apps start an authenticated session after proving ownership of an Ethereum Account. The standard (ERC-4361) allows wallets to implement safe standardized UX for users to sign into apps.

**What's changing?** The upcoming Q1 2027 Ethereum upgrades will allow current EOA accounts to upgrade to smart accounts in place (keeping their addresses).

**The issue for SIWE.** Adopting smart contract wallet code will prevent onchain interactions for its previous private/public key pair. But the private key can still sign fresh SIWE messages. An app that only recovers the signers' address offline would falsely regard the account as authenticated.

**The fix.** Retire offchain ownership verification. Every account signature has to come with an onchain check / a matching address alone isn't enough.

**What we're doing.** Drafting a verification profile for SIWE and testing+updating all our libraries, with guidance for apps by the end of January.

**Should you worry?** No - signing in doesn't send a transaction. The risk depends on what the app lets a signed in user do (often things like creating API keys, managing payout addresses or the like). Most people can continue to sign in as usual. Don't sign in with accounts that are in "Bunker Mode" since that signature shares the public key with the operator.

**If you run an app.** Review what your sessions allow users to do and prepare the ability to revoke long standing sessions that are based on ECDSA signatures. Keep an eye out for the updated SIWE libraries in January. If you have questions get in touch.

---

## Replies

- **akuti (@0xAkuti):** So that means the chain for SIWE is more important now, right? Since some L2s might be migrated while others still use the EOA.
- **jalil:** Great point yes. Previous implementations often ignored the "chain" part of the message or just defaulted to mainnet regardless of what they signed for.
- **Marco (@mpeyfuss):** PQ upgrades are going to be opt in, so for a time at least, I think apps will have to support ECDSA signatures if the wallet hasn't upgraded.
- **jalil:** Yes but you always have to check whether it upgraded so offline checks aren't possible anymore regardless of whether the wallet upgraded or not...
