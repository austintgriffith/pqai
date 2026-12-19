# EIP-8565: VOUCH Instruction for ecRecover

https://ethereum-magicians.org/t/30828 , fetched 2026-12-19, 2 posts

Nerolation | 2026-12-17 17:44:36 UTC | #1

Discussion topic for [EIP-8565](https://github.com/ethereum/EIPs/pull/12965) 

#### Update Log 

* 2026-10-20: [initial draft](https://github.com/ethereum/EIPs/pull/12965)

#### External Reviews

None as of 2026-12-17

#### Outstanding Issues 

None as of 2026-12-17

-------------------------

Zealynx | 2026-12-18 11:57:55 UTC | #2

Read through PR #12965, mainly the "Lifetime Across Frames" section.

Since a vouch stays live until the end of the transaction, any later contract or callback in the same tx that calls ecRecover on the same (hash, v, r, s) still succeeds.

Worth a Security Considerations note recommending accounts clear it with VOUCH(key, 0) after same-frame calls? Or is consume-once out of scope?

-------------------------

