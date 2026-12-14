# Notes on comparison between leanSPHINCS vs Bonsai vs SHRINCS

https://ethereum-magicians.org/t/30776 , fetched 2026-12-14, 1 posts

vbuterin | 2026-12-14 13:47:40 UTC | #1

Ethereum, Zcash and Bonsai all intend to "SPHINCS-" style hash-based signature constructions. They have three distinct parametrizations.

Here is a comparison chart of both their security and efficiency-relevant properties, and the consequences of those properties.

![s2|690x203](upload://Wt0RqK0Xb0SCzyR5leufkNVfCc.png)

This post will provide some basic notes on what meaningful tradeoffs these different parametrization get you.

---

The most different of the three is Bitcoin's candidate, SHRINCS. SHRINCS targets a lower security level (128 bits), and yet is only slightly smaller than the others. The main reason is that **SHRINCS targets an extremely high lifetime, 2^40 (\~1.1 trillion) signatures**.

leanSPHINCS targets a lifetime of \~131k signatures at 160-bit security in pruned mode (the mode we expect most people to use), and Bonsai targets a lifetime of \~2.92m signatures. Note that **security degrades extremely gracefully: if you exceed the lifetime by an entire 10x, security only drops from \~160 bits to \~144 bits**. Also, users who want much longer lifetimes can use the non-pruned mode, which supports tens to hundreds of millions of signatures.

Additionally, leanSPHINCS and Bonsai both have de-facto "grinding" with the pruning mechanism. Grinding is basically a free win, at a cost of \~1000 extra hashes (compared to a total cost near \~100k), you get a size gain equivalent to shaving off 10 bits of security, without losing those 10 bits of security. SHRINCS rejects this gain basically because they more highly value being closer to mainstream standards.

**leanSPHINCS and Bonsai in practice take a roughly equal amount of time to sign. leanSPHINCS uses KECCAK, which is a more expensive hash function (chosen to be maximally conservative on security), and to get those costs back leanSPHINCS adjusts other parameters.** Notably, the bottom-level tree sizes are decreased to 2^5. This step decreases lifetime, and this is compensated for by a larger top layer, which increases setup time.

leanSPHINCS also values signature size minimization more highly. It achieves this with two main tradeoffs: (i) a depth-16 hash ladder (vs depth-8 for Bonsai), (ii) 17 FORS trees, instead of 18. The former increases the hashing cost of signing and verification (the former is made up for by smaller bottom-level trees, the latter is a cost we eat) and the latter decreases lifetime.

In general, it's a common opinion in Ethereum core dev circles that of the three main resources, compute is cheapest, data bandwidth is medium and permanent storage is most expensive, so we make more tradeoffs to save data at the expense of compute than Zcash does.

### Aren't the leanSPHINCS vs Bonsai differences small, couldn't we just agree on one?

Probably not, because the two blockchains are converging on different cryptography standards: Zcash using BLAKE and lattices, Ethereum using KECCAK. Given this, the two signatures will inevitably use different hashes and hence not be *exactly* identical, and at that point, the marginal cost of also differing in a few parameter settings is relatively small.

-------------------------

