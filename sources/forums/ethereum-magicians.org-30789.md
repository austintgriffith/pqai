# EIP Editing Office Hour (EIP + ERC ) Meeting #122, December 15, 2026

https://ethereum-magicians.org/t/30789 , fetched 2026-12-17, 2 posts

system | 2026-12-15 16:21:25 UTC | #1

### Agenda

Editor - @SamWilsn
Live analytics: https://eipsinsight.com/officehours
Zoom: [Link](https://us02web.zoom.us/j/84392811311?pwd=aStRRC9UZnZQbmFqbFh6T2NraFNYQT09)

---

### Note for Authors - Please Review 

<details>

EIP Editors are here to support authors, answer questions, and help resolve specific issues or blockers.

* Have a PR you’d like to discuss? Please add the PR number/link and your specific question or blocker in the comments. We’ll add it to the agenda for discussion.
* New EIP reviews follow the review queue and may be completed asynchronously. You do not need to attend Office Hours just to request a review.
* Have another EIP process question or topic you’d like to discuss? Please add it to the comments as well.

Authors are always welcome to join, ask questions, and participate in the discussion.

</details>

---

### 1. Author Questions (Live Q&A)
(PRs where authors are joining with a specific question)
- Author question (requires / Stagnant interaction): [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7289665847)

### 2. [ACD related](https://eipsinsight.com/officehours/board?tab=agenda)
Upgrade related 
- https://github.com/ethereum/EIPs/pull/12791
- https://github.com/ethereum/EIPs/pull/12823
- https://github.com/ethereum/EIPs/pull/12822
- https://github.com/ethereum/EIPs/pull/12821
- https://github.com/ethereum/EIPs/pull/12820
- https://github.com/ethereum/EIPs/pull/12819

PQ related
- https://github.com/ethereum/EIPs/pull/12825
- https://github.com/ethereum/EIPs/pull/12794 [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7387096912)
- https://github.com/ethereum/EIPs/pull/12812 (new)
- https://github.com/ethereum/EIPs/pull/12811 (new)

### 3. Quick Actions 
(Administrative updates, or other straightforward PRs that can be resolved quickly)
- [Add EIP Coordinator to EIP-1](https://github.com/ethereum/EIPs/pull/12643) for https://github.com/ethcatherders/EIPIP/issues/414

### 4. Review Queue 
(PRs taken from the EIPsInsight board in order, as time permits)
- [Status changes](https://eipsinsight.com/board?process=Status+Change)
    - https://github.com/ethereum/ERCs/pull/2184
    - https://github.com/ethereum/ERCs/pull/2099
    - https://github.com/ethereum/ERCs/pull/2063
    - https://github.com/ethereum/ERCs/pull/2072
    - https://github.com/ethereum/ERCs/pull/2148
    - https://github.com/ethereum/ERCs/pull/2236 [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7438484792)
    - https://github.com/ethereum/ERCs/pull/2296 [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7496640900)
    - https://github.com/ethereum/ERCs/pull/2198 (The timing question stands: https://github.com/ethereum/ERCs/pull/2198 could move ERC-6372 to Stagnant as early as 6 December, after which ERCs#2254 would fail preamble-requires-status. An approval before then would be much appreciated.) [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7301144711)
- [New Proposal](https://eipsinsight.com/officehours/board?process=New+EIP)
  - https://github.com/ethereum/ERCs/pull/2237 [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7289665847)
  - https://github.com/ethereum/ERCs/pull/2305 (ERC-8536) [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7496640900)
  -  https://github.com/ethereum/ERCs/pull/2307 (ERC-8537) [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7496640900)
  -  https://github.com/ethereum/ERCs/pull/2323 (ERC-8548) [Comment](https://github.com/ethereum/pm/issues/2325#issuecomment-7496640900)

### 5. Blockers / Issues Requiring Attention ([Misc](https://eipsinsight.com/board?repo=eips&process=Misc))
(PRs with a specific problem, blocker, or decision needed)

**Meeting Time:** Tuesday, December 15, 2026 at 16:00 UTC (60 minutes)


[GitHub Issue](https://github.com/ethereum/pm/issues/2350)

-------------------------

eipsinsight | 2026-12-15 18:41:22 UTC | #2

### Additional notes from EIPsInsight

**Editor guidance and decisions**

* Permissive licenses such as MIT, Apache, and most Creative Commons licenses are acceptable for EIPs. GPL and AGPL are not, because their copyleft requirements restrict downstream use.

* EIP-1930 (PR #12791) was confirmed as not withdrawn. The author had been referring to a different proposal, so the editors left it unchanged. The PR has since merged to Draft.

* The EIP-4758 approach in PR #12823, which halts execution without immediately deleting the account, was viewed positively and accepted in principle, subject to approval from both the author and editors.

**PRs requiring author follow-up**

* EIP-8141 PRs #12819, #12820 and #12821 remain waiting on author updates. Outstanding work includes resolving merge conflicts around the scope operand rename and SETCODEFROM handling, and fixing the data-efficiency tables.

* The editor bot is still failing to notify authors when PRs are closed and reopened. Sam Wilsn will follow up.

* The post-quantum PR reviews were largely deferred because the authors were still updating their changes. PR #12811 (Remove P256VERIFY Precompile) was flagged to keep moving forward.

**Review scope**

* The session covered nine PRs, but the review did not reach the ERC queue. Several PQ proposals therefore remain open rather than having received a final review.

Full notes: https://eipsinsight.com/calls/eipoh/122

-------------------------

