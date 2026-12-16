# leanSPHINCS explainer video: outline

*As of 2026-12-16. A script for a short video, about 90 seconds. The facts come from [leanSPHINCS, explained simply](leansphincs.md). The tree picture is Austin's.*

## The analogy: a seed and a tree

| In the picture | In leanSPHINCS |
|---|---|
| The seed | Your 32-byte secret. The only thing you back up. |
| Growing | Hashing. It goes one way. You can't turn a tree back into a seed. |
| The tree | Millions of one-time keys, hashed together |
| The trunk | Your public key |
| Trunk and main branches grow first | Only the top tree is built to make a key |
| Twigs and leaves grow when needed | The lower trees are built when you sign, the same way each time |
| Your message points at a leaf | A hash of your message and a secret picks the leaf |
| The path from leaf to trunk | The signature |
| Anyone can walk the path | Checking: hash upward and land on the public key |
| Dots hidden on each leaf | The leaf's few-time key: thousands of secrets, a signature shows a few |
| A leaf picked twice shows more dots | Reuse slowly weakens the key |
| Plant a new tree | Move to a new key at the signature limit |

## Numbers

Two parameter sets exist (see [the two sets](leansphincs.md#the-two-sets)), so the video uses round numbers that hold for both:

- Signature: "about 6,000 bytes, about 100 times bigger than today's".
- Limit: "more than 100,000 signatures".
- Per leaf: "thousands of secrets, a signature shows a few".

## Scenes

| # | Picture | Words |
|---|---|---|
| 1 | A padlock made of curved lines cracks | Today your Ethereum key is a math problem. A quantum computer could solve it. |
| 2 | A seed grows into a sapling. An arrow going back is crossed out. | leanSPHINCS uses only hashes. A hash goes one way, like growing. You can't turn a tree back into a seed. |
| 3 | One glowing seed in a hand | You start with a seed. Keep it secret. It is the only thing you back up. |
| 4 | The seed is planted twice; two identical trees grow | Plant it and a tree grows. Same seed, same tree, every time. |
| 5 | The trunk lights up with a label: public key | The trunk is your public key. Everyone can see it. |
| 6 | Only trunk and main branches are solid; the rest is faint outline | The full tree is huge. So only the trunk and main branches grow at first. The rest grows when you need it. |
| 7 | A message card and a small secret mix; a line shoots to one leaf | To sign, your wallet mixes your message with a secret from the seed. The result points at one leaf. |
| 8 | The path from that leaf down to the trunk lights up | You show that leaf and the path from it down to the trunk. That path is your signature. |
| 9 | A second figure traces the path and gets a check mark at the trunk | Anyone can follow the path. If it ends at your trunk, the signature is real. |
| 10 | An attacker tries to drag the pointer to another leaf; it snaps back | Nobody else can choose the leaf. That takes your seed. And your wallet keeps no list of used leaves, so backups are safe. |
| 11 | Zoom into a leaf covered in tiny dots; a few light up, then a few more | Each leaf hides thousands of tiny secrets. A signature shows a few. If a leaf is picked again, it shows a few more. |
| 12 | A counter climbs; a new seed is planted beside the old tree | After more than 100,000 signatures, plant a new tree. |
| 13 | A short bar (today) next to a very long bar (leanSPHINCS) | The price is size. A signature is about 6,000 bytes, about 100 times bigger than today's. |
| 14 | The tree, with the title | leanSPHINCS. Ethereum's post-quantum signature. Still under audit. |

## Where the picture bends

Left out to keep it short:

- A leaf does not hold your message directly. It holds a few-time key, and three one-time signatures link it to the trunk.
- A normal wallet grows only part of the top tree and fills in the rest with stand-ins.
- The wallet retries a counter and a random value while signing.
