# State of stealth payment readiness across 22 Ethereum wallets

https://ethresear.ch/t/26345 , fetched 2026-12-17, 2 posts

siriusthemaster | 2026-12-05 19:09:02 UTC | #1

Snapshot date: 5 Dec 2026

Thanks in advance to anyone who checks the data below. Errors are mine, and I will correct them in public with a date.

**Disclosure first**

I build the ephemeral Snap, which is one of the 22 rows. I scored it myself, so it is marked self-listed everywhere, and ties are broken by listing self-listed entries after the others. I also opened three items that touch rows in this table: a pull request that adds ERC-5564 scheme 1 and ERC-6538 helpers to ethereum/kohaku (pull 459, open), a feature request for sending to ERC-5564 meta-addresses in Rabby (issue 4343, no reply from the Rabby team as of 5 Dec 2026), and a criteria proposal for Walletbeat (issue 1863). I also opened a pull request for stealth withdrawals in 0xbow privacy-pools-core (pull 141, open). It does not change any row in this table. I previously posted about ERC-8441 outputs here. Please read the self-listed row with that in mind and check its evidence links rather than its rank.

**TL;DR**

* I scored 22 wallets and apps on six criteria, 0 to 3 each, 18 points maximum, with a public evidence link behind every cell. Where I could not verify something, the cell says unknown and counts as 0 in the total.
* Top of the table: the ephemeral Snap 10 (self-listed), then SPECTER 8, kohaku-cli 7, Umbra 6. The best mainstream wallet is Ambire at 5. The median entry scores 3, and the median of the 12 mainstream software wallets is 2.
* 0 of 22 ship post-quantum stealth to normal users on mainnet. Two entries have a public working implementation you can run today (SPECTER, and the Snap through MetaMask Flask), and neither is shipped to normal users on mainnet.
* 13 of 22 show no ERC-5564 support (score 0). That includes all 12 mainstream software wallets and Ledger. Walletbeat shows 0 of 28 software wallets supporting ERC-5564.
* Only 2 of 22 register or look up keys in the canonical ERC-6538 registry inside a product: kohaku-cli (an unaudited CLI marked not for mainnet) and the ephemeral Snap (self-listed, Snap 0.5.0, runs in MetaMask Flask until it is listed in the Snaps Directory).
* 12 of 22 have no public assessment of RPC and network privacy for the stealth flow.

**1. Why measure this**

ERC-5564 gives wallets a way to receive to one time addresses, and ERC-6538 gives them a registry for meta-addresses. ERC-8441 adds schemeId 3, a hybrid of ML-KEM-768 and secp256k1 ECDH, so that the announcement layer stays private against an adversary who later gets a quantum computer. The ERC says so directly: announcements are public and permanent, under schemeId 1 their privacy rests on secp256k1 ECDH, and the privacy loss is retroactive. The ERC protects the announcement layer only. Spending stays on secp256k1.

If wallets do not ship the basic ERC-5564 and ERC-6538 flows, there is nothing to upgrade to schemeId 3. So I wanted a dated, public, correctable picture of where wallets are today, before the first PQ stealth payments on pq-devnet-2 (targeted to launch on 8 Dec 2026).

**2. Method**

Entries: 22 wallets and apps in five groups: 12 mainstream software wallets, 2 hardware wallets, 2 EF reference stack entries (Kohaku SDK and extension, kohaku-cli), 5 stealth native apps (SPECTER, Umbra, Cloaked, Fluidkey, ZenWallet), and 1 MetaMask Snap (the ephemeral Snap, self-listed).

Six criteria, scored 0 to 3:

1. ERC-5564 stealth send and receive. 0 none or listed as unsupported. 1 library, proposal, roadmap, or a vendor claim without public code. 2 shipped send and/or receive, but experimental, unaudited, or not using the canonical Announcer. 3 shipped for normal users, send and receive, canonical Announcer.
2. ERC-6538 registry support. 0 none. 1 library helper, a pre standard registry of its own, or roadmap. 2 registers or looks up in the canonical registry inside a product (experimental is fine). 3 shipped for normal users, register and look up.
3. ERC-8441 or another post quantum stealth scheme. 0 nothing found. 1 SDK, prototype or spec work that is not in the product users run. 2 a public working implementation you can run today, on a testnet or in beta. 3 shipped to normal users on mainnet.
4. Receiving to fresh addresses by default. 0 one fixed address. 1 one address per account, new accounts by hand. 2 fresh addresses on request or as an opt in mode. 3 a fresh address for every payment by default.
5. RPC and network privacy. 0 documented leak with no mitigation. 1 Walletbeat rates address privacy PARTIAL but multi address privacy FAIL, or custom RPC or own node supported while the default is not assessed. 2 default traffic proxied or documented not to link IP to address, or Walletbeat PARTIAL without a multi address failure. 3 default setup lets no provider link your IP to your addresses, including across many addresses.
6. Hardware and PQ signature roadmap. 0 nothing public. 1 a public statement or commitment with no schedule or feature. 2 a concrete plan, or a shipped PQ feature that is not transaction signing, or a prototype account. 3 PQ signing of user transactions shipped.

Rules: unknown cells count as 0 in the total and are flagged, so an unknown can only lower a score. None found also scores 0. Ties are broken by listing self-listed entries after others, then fewer unknown cells, then name. Sources are public repositories, official docs, release notes, and Walletbeat (repository commit 008bef1 dated 3 Dec 2026, pages read 4 Dec 2026). Where only a vendor claim or a news report exists, I say so in the cell and score it low.

Data and evidence links per cell: https://ephemeral.money/readiness/ . The page also has a JSON export.

**3. Findings**

Totals, highest first (maximum 18):

| Entry | Group | Score | Unknown cells |
|----|----|----|----|
| ephemeral Snap (self-listed) | Snap | 10 | 0 |
| SPECTER | stealth native | 8 | 1 |
| kohaku-cli | EF reference | 7 | 0 |
| Umbra | stealth native | 6 | 1 |
| Ambire | software | 5 | 0 |
| Cloaked | stealth native | 5 | 1 |
| Fluidkey | stealth native | 5 | 1 |
| Kohaku SDK and extension | EF reference | 5 | 1 |
| Trezor | hardware | 4 | 1 |
| Brave Wallet | software | 3 | 0 |
| MetaMask | software | 3 | 0 |
| Ledger | hardware | 3 | 1 |
| Safe | software | 3 | 1 |
| ZenWallet | stealth native | 3 | 1 |
| Frame | software | 2 | 0 |
| Rabby | software | 2 | 0 |
| Rainbow | software | 2 | 0 |
| Uniswap Wallet | software | 2 | 0 |
| Coinbase Wallet (Base App) | software | 2 | 1 |
| OKX Wallet | software | 2 | 1 |
| Trust Wallet | software | 1 | 1 |
| Zerion | software | 1 | 1 |

Distribution by group (median of totals): mainstream software 2 (12 entries), hardware 3.5 (2 entries), stealth native 5 (5 entries), EF reference 6 (2 entries), Snap 10 (1 entry). The median over all 22 is 3 and the mean is 3.8.

Per criterion (counts out of 22):

| Criterion | 0 | 1 | 2 | 3 | Unknown |
|----|----|----|----|----|----|
| ERC-5564 | 13 | 3 | 6 | 0 | 0 |
| ERC-6538 | 17 | 3 | 2 | 0 | 0 |
| Post quantum stealth | 20 | 0 | 2 | 0 | 0 |
| Fresh addresses | 0 | 14 | 2 | 5 | 1 |
| RPC privacy | 0 | 9 | 1 | 0 | 12 |
| PQ signatures roadmap | 14 | 3 | 4 | 1 | 0 |

What stands out:

* ERC-5564 is not in mainstream wallets. The six entries with a 2 are SPECTER, kohaku-cli, the Snap, Umbra, Cloaked and Fluidkey, all stealth native apps, a reference tool or a Snap. None scores 3. Umbra, Cloaked, Fluidkey and SPECTER do not use the canonical Announcer in the flow I could verify, kohaku-cli is unaudited and not for mainnet, and the Snap is receive only and runs in MetaMask Flask, which is why they score 2 and not 3. Walletbeat agrees on the basics: 0 of 28 software wallets support ERC-5564.
* Fresh addresses are common only in stealth native apps. 5 entries score 3 (SPECTER, the Snap, Umbra, Cloaked, Fluidkey) and 14 of 22 sit at 1, meaning one address per account.
* The strongest mainstream result is not stealth. Ambire scores 5, and 3 of those points come from shipped support for the PQ1 hardware wallet, which signs with SPHINCS+ through an ERC-4337 account (pull 36, merged 24 Nov 2026 per the leaderboard evidence). The rest is 1 for one address per account and 1 for RPC. Ambire scores 0 on ERC-5564, and its Privacy Pools transfers shipped on 1 Dec 2026 are a different mechanism that I did not count as stealth addresses.
* PQ signing work exists in hardware and smart account projects (Trezor, Ledger, Safe, Kohaku pq-account score 2), but none of it is stealth related and only Ambire has shipped transaction signing.
* Post quantum stealth: 20 of 22 score 0. SPECTER scores 2 with its own ML-KEM-768 discovery layer (not ERC-8441, testnet first), and the Snap scores 2. Snap 0.3.0, published to npm on 4 Dec 2026, added ERC-8441 scheme 3 receive. Snap 0.5.0, published on 5 Dec 2026, keeps that receive path and adds registration and lookup in the canonical ERC-6538 registry, plus the ERC-8441 scheme 3 commitment on Sepolia. The Snap is self-listed and still runs in MetaMask Flask until it is listed in the Snaps Directory. Nobody scores 3.

**4. Gaps**

Registry adoption. Only 2 of 22 register or look up keys in the canonical ERC-6538 registry inside a product: kohaku-cli (an unaudited CLI marked not for mainnet) and the ephemeral Snap (self-listed, Snap 0.5.0, runs in MetaMask Flask until it is listed in the Snaps Directory). SPECTER (backend registry), Umbra (its own pre standard registry) and the Kohaku SDK (helpers in an open pull request) score 1. Without a shared registry, a sender cannot look up a receiver from a name, and every app needs its own link format. ERC-8441 reuses the deployed ERC-5564 Announcer and ERC-6538 registry as they are, so interoperability with today's contracts is the cheapest thing to fix and the thing that makes later upgrades possible.

Harvest now, decrypt later on receiver links. This section is reasoning from the ERC, not measured data. A meta-address that is published in a registry record, an ENS record or a pay link is public by design. Under schemeId 1, announcements are public and permanent, and their privacy rests on secp256k1 ECDH. An adversary who records the announcement log today and later breaks discrete logs can recompute the shared secrets and learn which receiver each payment went to. The loss is retroactive, so the migration of the announcement layer matters now even though spending can wait for a separate step. ERC-8441 addresses this layer, and my earlier post on this site covers what remains open after it (payer clawback and signature derived keys). Of the 22 entries, none ships schemeId 3 to normal users on mainnet.

RPC linkage. 12 of 22 entries have no public assessment of whether the default RPC can link a user's addresses to each other or to an IP. Of the 10 with a score, 9 score 1 and 1 (Brave Wallet) scores 2. Walletbeat rates multi address privacy as FAIL for five of the mainstream wallets in this table (Ambire, MetaMask, Rabby, Rainbow, Uniswap Wallet). For stealth wallets this matters more than for ordinary ones, because scanning and balance checks touch many one time addresses. The kohaku-cli audit lists as still open that stealth and normal address balances are queried together over one RPC, which lets the provider link them. A stealth payment that is private on chain can be linked at the RPC.

**5. Recommendations by category**

Mainstream software wallets (score 1 to 5). The cheapest step is stealth send: resolve an ERC-5564 meta-address, from a pasted string or an ERC-6538 lookup, derive the one time address on the client and send a normal transaction with an announcement through the canonical Announcer. That needs no receive infrastructure and no new contract, and by the rubric an experimental send flow moves ERC-5564 from 0 to 2. After that: an opt in receive mode with fresh addresses, then publish what the default RPC sees. Wallets with a Walletbeat multi address FAIL should say how they plan to close it.

Hardware wallets (Trezor 4, Ledger 3). In my reading, sending to a one time address is an ordinary transaction to an address the host computes, so the first step is in the companion app and needs no device change. Receiving and spending stealth outputs needs key derivation and signing for a tweaked key, which is a device level design question, so I would start with send. Their PQ signature work (score 2 in both) is separate and I would keep it separate.

Stealth native apps (SPECTER, Umbra, Cloaked, Fluidkey, ZenWallet). Use the canonical Announcer and the canonical ERC-6538 registry so that users of one app can be paid from another. Publish an RPC and network privacy statement for the scanning path. For ZenWallet, publish the spec or code behind Stealth Send, since the cell rests on a vendor claim. Apps that want a post quantum path can implement ERC-8441 schemeId 3 behind a testnet flag, which would score 2 on that criterion.

EF reference stack (Kohaku SDK and extension, kohaku-cli). Review of the open ERC-5564 and ERC-6538 helper pull request (mine, disclosed above) is the step that unblocks wallets building on the SDK. kohaku-cli and the Snap both score 2 on ERC-6538. A scheme 3 flag on testnet in kohaku-cli would move it to 9 and let it interoperate with other implementations. Document the default receive address behavior of the extension, which is currently unknown.

MetaMask Snaps. A Snap can add stealth receive without a core wallet change, and the ephemeral Snap (self-listed) is one example. I found no other stealth Snap, though I could not search the live Snaps Directory by script. I would like to see more than one, so that no single Snap is the only evidence for the category.

**6. Limits and corrections**

* This is one snapshot taken on 5 Dec 2026. Rows change fast, and several teams shipped things in the last week.
* Criteria are mine, equal weighted, and coarse. Reasonable people would weight RPC privacy or PQ signatures differently.
* Stealth native apps and general wallets are not like for like. The table says where an entry is a library, a CLI, or an app.
* Unknown counts as 0, which penalises entries with little public documentation. 13 cells are unknown (12 RPC, 1 fresh addresses).
* Some cells rest on vendor claims or secondary reports, and the cell says so (for example the ZenWallet claim and the independent IP exposure scans cited for Trust Wallet, Coinbase and OKX).
* Walletbeat data is read from a repository commit and may differ from the live site.
* The ephemeral Snap row is mine. Please check its evidence rather than trusting its rank.

If your row is wrong, tell me here or open a correction at https://github.com/siriusthemaster/ephemeral/issues/new?title=Readiness%20correction&labels=readiness . I will fix it and show the date of the change. If you know a wallet I missed that ships ERC-5564 or ERC-6538 to normal users, tell me and I will add it.

**Sources**

* Leaderboard, rubric and JSON: https://ephemeral.money/readiness/
* ERC-8441 draft: https://ercs.ethereum.org/ERCS/erc-8441
* Earlier post: https://ethresear.ch/t/stealth-addresses-after-secp256k1-falls-payer-clawback-signature-derived-keys-and-a-recovery-statement-for-erc-8441-outputs/26305
* Walletbeat: https://walletbeat.eth.limo/ and the criteria proposal at https://github.com/walletbeat/walletbeat/issues/1863
* Kohaku helpers pull request: https://github.com/ethereum/kohaku/pull/459
* Rabby feature request: https://github.com/RabbyHub/Rabby/issues/4343
* Ambire PQ1 pull request: https://github.com/AmbireTech/extension/pull/36
* Stealth withdrawals pull request (0xbow, does not change any row): https://github.com/0xbow-io/privacy-pools-core/pull/141
* Snap on npm: https://www.npmjs.com/package/eph-private-receive-snap

-------------------------

siriusthemaster | 2026-12-17 09:56:54 UTC | #2

Snapshot 2 (Dec 17, 2026): four entries added, Curvy, Voile, AmericanFortress and Fluton, so the table now has 26 rows. Each team was asked for public evidence links. Since 11 Dec, none of the four teams replied. Curvy sent evidence on 7 Dec and received its draft row and scores (8 of 18) on 10 Dec, with no reply after that. Voile, AmericanFortress and Fluton sent no reply. Corrections stay open: post a link here or open an issue, and I will update the row with a date.

-------------------------

