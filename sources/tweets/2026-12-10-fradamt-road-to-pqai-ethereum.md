# Francesco (@fradamt), 2026-12-10

https://x.com/fradamt/status/2131170183687401652

Saved 2026-12-10, about 30 minutes after posting. 10 reposts, 28 likes at that time.

---

Road to pqai Ethereum - Day#6

Today's update writes itself, again (it's past midnight here but it's day6 somewhere 😇).

As you probably already heard, ACDC (the consensus layer governance call) has discussed pq-orbit, a fast path to a pqai consensus layer. It's a minimum viable approach that attempts to remove all possible timeline risks. In particular, it does away with attestation aggregation and recursive aggregation of those proofs through LeanVM (for now).

To do so, it restricts the number of attesters per epoch to few thousands, so that the pq signature load is manageable (even with ~23x larger signatures). Intuitively, this can be achieved by having validators rotate instead of voting in every epoch, and adjusting rewards so that they are the same as today: you vote less often, but you get a higher reward when you do.

However, doing so naively would compromise on finality. To anchor finality and economic security, we therefore keep a core of high stake validators that vote in every epoch (around which an "orbit" rotates).

You might ask: isn't it unacceptable that the long tail of stakers rotates while there's a core that does not, even if the expected rewards are the same? My answer would be that the long tail of stakers has two key roles:
- censorship resistance through proposing (and eventually FOCIL)
- "reserve army in high state of alert": were they to be needed (the largest stakers are colluding to hard fork!), they are there, they already run nodes, they are already staking. They'll be the foundation to coordinate a minority fork and give the community an option.

Crucially, in pq-orbit:
- all validators continue proposing blocks exactly as today, no distinction between core and orbit
- all validators are asked to *and incentivized to* continue participating regularly: the incentives are very similar to today's even for orbit validators, only with more variance. While we bridge the gap to LeanVM, the intention is not to leave anyone behind.

A few months later, once we are ready to bring back signature aggregation through LeanVM, everyone can go back to voting in every epoch.

Until then, we can rip off the bandaid and get to a fully pqai Ethereum (EL and CL!) maybe even in Q1, all without giving up on today's validator set, preserving permissionless entry to it and the incentives to participate.

Check out this visual explainer: https://x.com/ethlabs_org/status/2131100134620434789

And the ethmagicians post: https://ethereum-magicians.org/t/the-fastest-path-to-pqai-consensus-pq-orbit/30718

**Quoted tweet:** his own Day#5, https://x.com/fradamt/status/2130782895690150148 (saved as `2026-12-09-fradamt-road-to-pqai-ethereum.md`).
