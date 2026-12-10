# Francesco (@fradamt), 2026-12-08

https://x.com/fradamt/status/2130418556261335375

6 replies, 24 reposts, 133 likes, 9 bookmarks

---

Road to pqai Ethereum - Day#4

Another full day (not a coincidence I keep making these updates in the evening 😶):
- pq-devnet-2 is live, testing a pqai consensus layer! Different networking approaches are being tried out 
https://dora.pq-devnet-2.ethpandaops.io.-  Road to Hegota is getting clearer every day: the EL breakout call has agreed to replace SETCODEFROM (8298) with SETSELFDELEGATE (7851) as the way for EOAs to give up their ECDSA key. Together with Frames and 8151, this completes the EOA migration story. The decision goes in the same direction as the rest of the Hegota choices: reduce scope, reduce risk, focus exclusively on pqai. 8298 is a multi purpose feature that's worth revisiting in the future, but 7851 does what's needed and has a much smaller interaction surface. One less potential roadblock on the way to a fully pqai EL in Q1!- the CL breakout had some discussions of what a fast path to pqai might look like, not requiring LeanVM, and of the tradeoffs involved. More on this in the next few days as the discussion progresses

**Quoted tweet (may be cut off):**
 It's that (unspecified) time of the day again! Day 3:

Lots of alpha in today's ACDT: 
https://forkcast.org/calls/acdt/106/There's broad support for a pq-only Hegota:
- On the EL, this would mean Frames + "the EOA migration bundle" of 8298 (or some alternative to it) + 8151 (migrate to a pq
