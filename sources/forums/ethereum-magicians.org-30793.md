# PQ-CL Breakout #11, December 18, 2026

https://ethereum-magicians.org/t/30793 , fetched 2026-12-19, 3 posts

system | 2026-12-15 19:27:40 UTC | #1

### Agenda

- PQ Consensus Layer working session

**Meeting Time:** Friday, December 18, 2026 at 14:00 UTC (120 minutes)


[GitHub Issue](https://github.com/ethereum/pm/issues/2351)

-------------------------

system | 2026-12-18 17:05:53 UTC | #2

### Meeting Summary:
The meeting focused on several technical decisions related to the PQ-CL breakout. The group discussed whether to limit or disable slashing before ISAR and reached a rough consensus to disable attester slashing while keeping proposer slashing. Pawan noted that limiting attester slashing to one per validator would significantly increase slasher database size, and others agreed that proposer slashing should remain to prevent MEV-related attacks. The team also discussed a proposal to apply regular consolidations before PQ consolidations, and ethDreamer agreed to open a PR for the spec. Manu presented EIP 8559, which adds a used-leaf range to the slashing protection interchange format for XMSS, and the group generally supported the approach. Francesco presented a redesign of the deposit contract to prevent front-running, which includes a pre-registration mechanism and a registry of public keys. Dima and Potuz raised concerns about the dependency between the Heze and ISAR forks and the need for a comprehensive registry of existing keys. Finally, Maria presented an analysis of the PQ registration fee, and the group leaned toward keeping the current small fee of 0.0005 ETH rather than increasing it or removing it entirely.

<details>
<summary>Click to expand detailed summary</summary>

The group discussed whether to limit or disable slashing before ISAR. Three options were considered: doing nothing, limiting attester slashing to one per validator, or disabling slashing entirely. Concerns were raised that limiting to one attester slashing might be ineffective against motivated attackers and could increase database size for some clients. Proposer slashing was generally seen as important to prevent equivocation and MEV-related attacks. The group reached a rough consensus to disable attester slashing while keeping proposer slashing, with the understanding that this is a temporary measure until PQ signatures are available.

The discussion moved to whether regular consolidations should be applied before or after PQ consolidations. It was noted that processing regular consolidations first could simplify some cases, but might introduce other complications. The group agreed that the decision was not urgent and could be discussed further on Discord. A request was made to open a PR to the spec to provide a concrete basis for the discussion.

Manu presented EIP 8559, which extends EIP 3076 to provide slashing protection for XMSS keys. The EIP introduces a "used leaf range" to track which keys have already been used, as XMSS keys cannot be reused. The group discussed the format of the database and whether it should be a list of ranges or a simple counter. Concerns were raised about the complexity of managing stateful keys and the potential for misuse if multiple tools use the same key. The group generally supported the EIP but recognized the need for clear standards on how leaves are used by validator clients.

Francesco presented a redesign of the deposit contract to address front-running concerns. The new design uses a registry to map public keys to a state (unoccupied, occupied, or message commitment) and employs transaction logs instead of a queue. Pre-registration allows operators to commit to a public key and validator settings before funding the deposit. The group discussed the implications for the Heze and ISAR forks, including the need to populate the registry with existing PQ keys. There were concerns about the complexity of the design and its potential impact on the Heze fork timeline.

Maria presented an analysis of the registration fee for EIP 8483, comparing constant, dynamic, and zero-fee policies. The analysis showed that a constant fee of 0.003 ETH could reduce the exposure window for validators against certain attacks. However, some participants argued that this fee was too high and could be punitive for smaller stakers. The group also discussed the trade-off between the fee amount and the length of the pre-registration window. Ultimately, the group leaned towards keeping the current small fee of 0.0005 ETH, with the understanding that other mechanisms could be used to mitigate attacks if necessary.
</details>

### Next Steps:
- Justin: Formally ratify the decision to disable attester slashings while keeping proposer slashings on next week's call.
- ethDreamer: Open a PR to the spec for the proposal to apply regular consolidations before PQ consolidations or consolidations via PQ registration.
- Client teams: Review the PR opened by ethDreamer and discuss further on Discord.
- Francesco: Provide a link to the existing Discord thread regarding the new validator deposit contract redesign.
- Francesco: Take the discussion about providing a view method for pre-registered hashes in the deposit contract offline with Dima.
- Ben: Revisit the PQ registration fee discussion on Tuesday if a strong consensus for change emerges on Discord.

### Recording Access:
- [Join Recording Session](https://ethereumfoundation.zoom.us/rec/play/zi6XZhHfCbDX53fkIw_M7CS642wyzQ4LHp_rGWiCoC-RF6cHDibzBVZuVsxwd81ed7SgYnGgqyLE8Yhn.Bdh5LlqaS3TgAuq8?pwd=DL5Wum4O9j8nr-cC1QAAIAAAADyzRzkM1-e9FOp8BqtSXZxyIxCSynpMyhSG3LxL50KI5vPqMUjd-sseiuLtMyfmhDAwMDAwNA)
- [Download Transcript](https://ethereumfoundation.zoom.us/rec/download/jEDy9pFFnweL58yDAzAdANyZWP2YXdivWYkiKpSDZtmPR7Nilt7zbwq1uUe35JK1o7H1eVp6AJklMd6j.yHWSRga20Ympoauv?pwd=DL5Wum4O9j8nr-cC1QAAIAAAADyzRzkM1-e9FOp8BqtSXZxyIxCSynpMyhSG3LxL50KI5vPqMUjd-sseiuLtMyfmhDAwMDAwNA) (Passcode: `dGY6=Hi=`)
- [Download Chat](https://ethereumfoundation.zoom.us/rec/download/IzsMWFoTHMPNulSC4tX4MncV7ZT2Z4Kv0PtGO8YxH_AUzsbxom_Pmz966ln8Z5vxLR4iUfPC5Dpo1SH6.kGmH4ksq3W4qqNqf?pwd=DL5Wum4O9j8nr-cC1QAAIAAAADyzRzkM1-e9FOp8BqtSXZxyIxCSynpMyhSG3LxL50KI5vPqMUjd-sseiuLtMyfmhDAwMDAwNA) (Passcode: `dGY6=Hi=`)
- [Download Audio](https://ethereumfoundation.zoom.us/rec/download/Tet2iprLBB5aHEvk-s0u4sl1pjlBO2FVcanZ1qtnuOqTEalS0fjFbjLPgLJ4YkmLnczTnMXsAZe2DPLj.yG4fM35X9YTI6WNp?pwd=DL5Wum4O9j8nr-cC1QAAIAAAADyzRzkM1-e9FOp8BqtSXZxyIxCSynpMyhSG3LxL50KI5vPqMUjd-sseiuLtMyfmhDAwMDAwNA) (Passcode: `dGY6=Hi=`)

-------------------------

system | 2026-12-18 17:06:15 UTC | #3

YouTube recording available: https://youtu.be/_dGCrhgG_Mc

-------------------------

