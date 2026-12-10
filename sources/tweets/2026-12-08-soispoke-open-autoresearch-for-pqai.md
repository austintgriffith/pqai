# soispoke.eth (@soispoke), 2026-12-08

https://x.com/soispoke/status/2130319674009141693

12 replies, 19 reposts, 99 likes, 23 bookmarks

---

Open autoresearch for PQAI Ethereum

The recent news about faster classical attacks on the elliptic curve discrete logarithm, and on BN254 in particular, is disturbing in two ways:
- The actual news: the cryptography we rely on for Ethereum needs to be replaced sooner than we thought. For privacy protocols relying on BN254, it looks even more time-critical. But I am absolutely convinced we will make that transition in time, and that privacy will come out stronger.
- The way it was shared: all the vague posting, rumors, leaks and whisper networks are terrible ways to disclose sensitive information.

This means we have less time to act, and less clarity to act on. 

The guesswork around what the exact attacks are, what is true and who to trust makes the situation scarier and more speculative, and leaves us less capable of forming a collective opinion and planning accordingly.

So we need to come together as a community and get better at finding, sharing and disclosing breakthroughs, and I think that's where open autoresearch can play an important role.

The basic idea is that we can coordinate agents to solve problems we deeply care about without having to be world-class experts in the field. It works like this:
- Define a challenge with a clear, objective metric (e.g., shave bits off this hash function or elliptic curve, reduce the size of this PQ signature).
- Let anyone compete with their own ideas, models and harnesses.
- Verify every submission and show progress in real time on a public leaderboard.

That's it. That's all there is to open autoresearch. But if done right it's very powerful: there is nothing to leak and no one you have to trust, because every claim is verified and everyone sees the same results at the same time. 

The only thing to be extremely careful about is making sure your metric is properly defined, isn't gameable, and can be verified with very high confidence. To do that, challenges usually rely on formal verification, deterministic checks, or reviews by AI and human judges depending on what is being claimed.

Here are a few examples that are directly relevant to Ethereum's PQAI transition:
- curvesma[.]sh: The one to follow if you want to check open progress on attempts to break elliptic curve cryptography, for the specific curves Ethereum and most of the ecosystem rely on, including BN254, secp256k1 and BLS12-381.
- hashma[.]sh: Arguably an even more crucial challenge to monitor: it evaluates whether the hash-based cryptography we plan to use in the future can be broken as well (SHA-256, SHA3-256, BLAKE3 and Poseidon).
- ecdsa[.]fail: The OG challenge: find the cheapest quantum circuit for the elliptic curve addition at the core of Shor's attack on secp256k1.
- sig[.]golf and shrincspl[.]us: Optimize the size of the PQ signatures we are considering for Ethereum (leanSPHINCS) and Bitcoin (SHRINCS), and the number of cycles needed to verify them.

Tips on how to participate

The naive way works better than you would expect! Tell your favorite agent: "Compete in challenge X. Don't stop until you rank #1 on the public leaderboard. Make no mistakes." Don't expect more than a very small improvement on the current best but if you let it run long enough and tell it not to give up, it will get there. 

You can of course do better, and here are a few things that help:
- Domain expertise. If you are an expert in the domain, or understand the challenge deeply enough, your suggestions will guide your agents in the right direction. This is what usually leads to the largest gains: (publicly available) agents excel at "bett

[Cut here. Rest at the link.]
