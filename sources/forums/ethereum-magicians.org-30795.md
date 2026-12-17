# P2P networking #13 December 16, 2026

https://ethereum-magicians.org/t/30795 , fetched 2026-12-17, 4 posts

system | 2026-12-16 08:44:57 UTC | #1

### Agenda

– pq-devnets update (Kamil)
– Pollinate (Sukun)
– quic transport for node to node connection
– TCP + Noize deprecation discussion

**Meeting Time:** Wednesday, December 16, 2026 at 09:00 UTC (60 minutes)


[GitHub Issue](https://github.com/ethereum/pm/issues/2340)

-------------------------

system | 2026-12-16 11:05:30 UTC | #2

YouTube recording available: https://youtu.be/vqCroIwTSNQ

-------------------------

system | 2026-12-16 12:06:12 UTC | #3

### Meeting Summary:
The meeting focused on reviewing recent PQDevNet test results and discussing future protocol improvements. Kamil presented findings from DevNet tests comparing different transport protocols, noting that GossipSub performed well for supernodes but slower nodes struggled with Woof and Woof with announce and pull. The team discussed potential improvements including increasing request limits and exploring erasure coding techniques, though concerns were raised about introducing new dependencies. Sukun presented Pollinate, a waggle-based protocol for attestation broadcast that shares similarities with existing protocols like Woof, leading to a discussion about whether to converge these similar protocols into a unified framework versus keeping them separate for better customization. Felix and Bosul discussed their draft for a new quick transport protocol that would replace libp2p, focusing on integrating QUIC and post-quantum TLS while maintaining backwards compatibility. The team also briefly discussed deprecating Noise in favor of TLS after the Amsterdam fork, though concerns were raised about TLS overhead and implementation complexity.

<details>
<summary>Click to expand detailed summary</summary>

Kamil Salakhiev presented results from recent PQ DevNets, which compared GossipSub, WOOF, and WOOF with announce and pull (WAP) for attestation broadcast. He noted that GossipSub performed well for supernodes but that WAP showed better results for large and small nodes, especially when certain clients were excluded from statistics. He highlighted that the tests did not cover worst-case scenarios, such as when all four aggregates are present, and that mainnet committee sizes would be much larger. The group discussed potential improvements, including increasing the number of requests for supernodes and exploring erasure coding (EC).

The conversation shifted to the use of erasure coding and which libraries to use. Csaba explained that the CKZG library was not suitable and that both he and Silva used Leopard, which supports non-power-of-two sizes. Francesco Risitano (Tau) raised the point that using a different erasure coding algorithm for networking than for blobs could lead to divergence and duplication of dependencies. The group agreed that while EC could be beneficial, especially in adversarial environments, it should be added carefully and only if the benefits outweigh the complexity.

Sukun Tarachandani introduced Pollinate, a waggle-based protocol for attestation broadcast, and discussed whether it should be converged with WOOF. He argued that since the algorithms are similar, they could be parameterized into a single protocol. Daniel Knopik expressed concern that over-generalization could make the protocol harder to fine-tune and verify. The discussion also touched on CCAST, with Csaba explaining that its mesh formation and sampling features are useful for certain use cases like blobs but not strictly necessary for all traffic patterns.

Felix (Geth) presented a draft for a new QUIC-based node-to-node connection protocol, which aims to reduce round trips and integrate better with post-quantum TLS and ENRs. He explained that the proposal was influenced by Multistream Select V2 and the need to handle post-quantum discovery. Sukun Tarachandani supported the move away from the libp2p handshake due to the overhead of multiple signatures with ML-DSA. Daniel Knopik expressed caution about moving away from libp2p, citing past issues with stateful relations and control messages.

The group discussed the future of Noise and whether to deprecate it in favor of TLS. Lucas Saldanha recalled a previous decision to make QUIC mandatory for Glamcidan and then deprecate TCP/MPlex. Daniel Knopik argued for keeping TCP with IAMUX as an optional transport. Felix (Geth) explained that post-quantum Noise would require a new handshake pattern because public keys cannot be stored in ENRs, while TLS already has a path forward. The discussion concluded with a general inclination toward using TLS for both QUIC and TCP, though some concerns about TLS overhead and handshake flexibility remained.
</details>

### Next Steps:
- Kamil: Share the link to the PQ DevNet results after the meeting.
- Kamil: Explore the possibility of increasing the number of requests per peer/message/aggregate, specifically for supernodes, to see if it helps them receive the first proof faster and avoid creating second proofs.
- Kamil: Clean up and share the simulations on erasure coding (EC) to see if it helps in adversarial environments where some peers do not respond to chunk requests.
- Kamil: Consult with the cryptography team to get their opinion on which erasure coding library should be used, considering the need to avoid new dependencies and potential reuse from zkvm or other areas.
- Kamil: Continue iterating on the protocol for PQ DevNet 5, potentially sticking with WAP for now while exploring EC and fine-tuning request parameters.
- Sukun: Continue developing and refining the Pollinate protocol and consider how it might converge with Woof and CCAST.
- Felix: Continue working on the draft for the new QUIC-based node-to-node connection protocol and integrate it with post-quantum TLS and ENR record exchange.
- Daniel: Read the draft for the new QUIC transport protocol shared by Felix and provide feedback.
- Daniel: Investigate how the proposed QUIC transport would integrate with the existing libp2p-based GossipSub implementation, including the need for a compatible interface or adapter.
- Felix: Further investigate the integration issues between the new QUIC transport and the discovery protocol, specifically regarding socket sharing and connection management in Go.
- All: Revisit the discussion on deprecating Noise and TCP/MPlex after the Glamsterdam upgrade, once all clients support QUIC.

### Recording Access:
- [Join Recording Session](https://ethereumfoundation.zoom.us/rec/play/twuaPU5qG4QTGtMrWyFlvl2FREg8JtwHH_EvGE0ObTjCtSyB2JPpqOcuMBogZHZmn_7q7Ilc7dag_Vhf.8cxIzyQPOcwR-bov?pwd=DGaWx7dLvfMg7ZIgnAAAIAAAAMrKL0d6fe2Yx4CPp_cZdlTsvXzF9aFx0kwPn_h5eNc0Qs6ThemA1q8BH040Jr5PZTAwMDAwNA)
- [Download Transcript](https://ethereumfoundation.zoom.us/rec/download/AtOWAQN0m4B7SvOhKW0RvgK3ows8lX9LY2bVGWNE6RIZqTETo-HDk5sYjaHFvSlyUR1tHmXe_Lm7sdXG.H6BSDwr9p3Hw1FQC?pwd=DGaWx7dLvfMg7ZIgnAAAIAAAAMrKL0d6fe2Yx4CPp_cZdlTsvXzF9aFx0kwPn_h5eNc0Qs6ThemA1q8BH040Jr5PZTAwMDAwNA) (Passcode: `iEu$d74G`)
- [Download Chat](https://ethereumfoundation.zoom.us/rec/download/Dq-BURlxPBre-ufl668YGK3wl2JAbUSizy9rAeZuj8y5BIb143XjzRT6Mtu_DLjpvWBkJlmHD4wf1ldW.IN64GdyqPxXNhFid?pwd=DGaWx7dLvfMg7ZIgnAAAIAAAAMrKL0d6fe2Yx4CPp_cZdlTsvXzF9aFx0kwPn_h5eNc0Qs6ThemA1q8BH040Jr5PZTAwMDAwNA) (Passcode: `iEu$d74G`)
- [Download Audio](https://ethereumfoundation.zoom.us/rec/download/13W7ePj2qmDOo_aHkfleumO3rNyuX_bJ-XX-HSYPh9N2Zp2v0Y9KeMqfpDvILUlhXAK1Pj2kWuwf5omp.Sz0pX0i6gm7Nxeub?pwd=DGaWx7dLvfMg7ZIgnAAAIAAAAMrKL0d6fe2Yx4CPp_cZdlTsvXzF9aFx0kwPn_h5eNc0Qs6ThemA1q8BH040Jr5PZTAwMDAwNA) (Passcode: `iEu$d74G`)

-------------------------

eipsinsight | 2026-12-16 14:21:53 UTC | #4

Our notes from P2P Networking #13, for the detail behind the summary.

**PQ DevNet:** Across 65K validators and \~180 nodes, GossipSub's P95 propagation was \~15s for small nodes; WOOF with the announcement pool cut that to \~2.6s with better link efficiency. Push-only WOOF was worst. Numbers were skewed by outlier clients (Lodestar, Nimbus, Prysm), so more tuning is needed. DevNet 5 targets WOOF, with request limits and erasure coding next (Leopard a candidate, dependency concerns open).

**Pollinate:** Announce-and-pull, structurally close to WOOF plus the announcement pool. No agreement to merge; they stay separate while commonalities get explored. Deferred from PQ-Orbit (GossipSub is enough for \~256 sigs/slot), aimed at PQ-Gasper instead.

**QUIC:** Mandatory at Glamsterdam. First draft of a node-to-node transport spec is in network-specs PR #340, replacing the libp2p handshake and folding ENR exchange into TLS ALPN. PQ signatures make the old handshake costly, so the savings come from dropping redundant signatures. Open issue: QUIC's anti-amplification limit vs PQ certificate size, with client padding floated as a fix. Direction is leaning TLS for both QUIC and TCP.

**Deprecation:** TCP and Noise/MPLEX deferred to the fork after Glamsterdam. Lighthouse wants MPLEX gone but TCP kept with Yamux; Teku's lack of Yamux leaves that unresolved.

Full notes and transcript: https://eipsinsight.com/calls/p2p/013

-------------------------

