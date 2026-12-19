# McOso.eth 🐊 (@McOso_), 2026-12-19

https://x.com/mcoso_/status/2134285373408792871

Saved 2026-12-19. 537 views, 6 likes at that time. Quotes Derek Chiang's Dec 18 post ([saved](2026-12-18-decentrek-default-account-custodians.md)).

---

This is so close to being something incredibly useful. But as it stands not really an improvement at all. 

The proposal reuses the existing ECDSA EOA address. Which we already have that in a sense with 7702. What I really want to see is a path from

SRP → leanSPHINCS public key → address

Where the address is deterministically derived from the LS public key at the protocol level.

From there you can optionally setdelegate and leverage whatever code you want at that address.

A true leanSPHINCS EOA.

This would be a huge step forward for account discovery across wallets and give us a starting point for a purely pqai secure account.

Of course there are still a few missing pieces to solve wallet interop and portability with Frames.

- foundational keystore standard
- standardized key derivation across wallets
- a base 8141 SCA abi

All of which are already in the works 💪
