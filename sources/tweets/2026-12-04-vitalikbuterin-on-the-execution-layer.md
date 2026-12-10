# vitalik.eth (@VitalikButerin), 2026-12-04

https://x.com/VitalikButerin/status/2128671226604495203

442 replies, 1023 reposts, 5668 likes, 924 bookmarks

---

On the execution layer (what touches users directly), the transition to PQAI is fairly simple and now well-understood.

In the protocol, all we need is EIP-8141 (Frames) plus a small number of companion EIPs. Basically:

* A way to permanently set the code of existing accounts (eg. SETCODEFROM)
* leanSPHINCS frame, which allows accounts to specify a leanSPHINCS signature. Technically, this is not strictly necessary because we can implement SPHINCS- in EVM (implementations already exist, comprehensive FV already in progress), but it's good to have because it enables forward-compatibility with EIP-8288. So you would be able to spin up an account today, that would automatically become much more efficient once EIP-8288 comes online.

The bulk of the work is on the wallet side. There are efforts in progress to create a standardized (and comprehensively FV'd etc) leanSPHINCS smart contract account that has all needed features, ideally including:

* Being functional today, even before H* comes out, with an EVM implementation
* Being well designed for mempools and FOCIL
* Built-in support for standard AA-ish things that people want to do with accounts

This is already in progress.

For most users, you basically just need to wait for the leanSPHINCS wallet to come out, and then switch to it - and if you have a multisig, switch the signers to it. This is exactly what I am planning to do for my personal multisig.
