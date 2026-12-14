# Why 160 bits should be Ethereum's long-term security level

https://ethereum-magicians.org/t/30775 , fetched 2026-12-14, 1 posts

vbuterin | 2026-12-14 13:32:04 UTC | #1

*Special thanks to Kev, Nico, Barnabe, Emile, Antonio for discussion.*

Today, the latest proposed leanSPHINCS and leanXMSS parameters increase security level from the 144 bits that were proposed last week, to 160 bits.

I think that we should treat this decision very seriously, because it is not just an isolated choice of one single parameter in one subsystem. Rather, **if we take this path, we are effectively committing to eventually - not soon, but eventually - upgrade all of Ethereum’s security to 160 bits. I will argue that this is the right decision, and now is the best time to make this decision.**

### Why decide now?

Last week, we already agreed to bump up leanSPHINCS and leanXMSS security to 144 bits (here, I will use “144” as shorthand for “144 minus tiny noise”, because basically any cryptographic object with a security reduction will have a “minus tiny noise” component in it, so we should always assume that as given).

At that point, if we later never increase the security level of any other component of Ethereum, we will be left with an inconsistent security posture: it takes 2<sup>144</sup> work to break a signature, but 2<sup>128</sup> work to break any other component. We would be needlessly paying an extra few hundred bytes per XMSS and kilobyte per SPHINCS to secure one door with futuristic nanotube armor, while the other door remains secured with “mere” reinforced steel. Hence, the only sensible position is to either (i) go back down to 128 bits now, or (ii) eventually upgrade every other component to 144 bits (or whatever greater-than-128 number we choose).

I believe it will be easier if we simply make the decision on the new security level sooner - not as a short term “treat everything that’s not there yet as insecure” matter of urgency, but as an eventual goal. It will allow for planning of protocol features, networking, testing, etc around the new security levels to start sooner, and reduce the need to redo work down the line. In particular, there is one other component that requires updating to this new security level very soon: **leanVM**, because the higher security level requires it to bump up to a larger field size.

### Why 160 bits?

The basic reason to go above 128 bits is the need to be really sure about security for a long period of time, in the face of great uncertainty about AI cryptanalysis capabilities on hashes.

Many important potential blockchain applications depend on being able to read the chain without a backdoor upgrade key. For example:

* Private account abstraction requires a ZK-STARK verifier over the Ethereum state tree to be hardcoded into smart contract code
* Hardware wallets and TPMs will eventually want to verify authenticity of reads of the blockchain, and not just writes (ie. transactions)
* Cross-chain trustless bridges require proof formats to be fixed
* Many high-value hardware security and IoT uses of Ethereum often require an Ethereum light client to be irreversibly baked into a hardware device to gain actual trust-minimization guarantees

But even for more basic use cases that already exist today, the more rarely core infrastructure changes, the more confident people can feel building applications without centralized upgrade keys. This is very important given Ethereum’s goals.

Hence, we want to be as sure as we can that we won’t have to upgrade *yet again*. Keccak is currently the most secure known hash function - [as of today](https://www.yukon.org/hashsmash), only a 6-round version of it has seen significant weakening to attacks, and the live version has 24 rounds. But we want to have an even further extra buffer on top, hence the desire to increase the width.

The cost of increasing the security level is substantial. The 32-byte hash width is deeply ingrained in Ethereum at many levels. **If we are going to pay this cost, we may as well get a significant gain out of it. Going to 144 bits is too small, going to 160 bits is a significant gain that is worth it**.

There are two reasons not to go even higher (eg. to 192):

* **Diminishing returns** - *at some point*, extra width is overkill
* Going above 160 bits will require **changing the address format** (currently 20 bytes long), and at present we don’t have a nice way to do that, despite years of research into this question. Even keeping 20-byte addresses at the 160 bit level requires explicitly accepting that we are [giving up on collision resistance, which sacrifices a few applications](https://ethresear.ch/t/what-would-break-if-we-lose-address-collision-resistance/11356) (I believe we should tentatively pursue this path, the door is always open to switch to a 40-byte-address rollout if we figure out an acceptable way to)

These two constraints together seem to make 160 bits the optimal choice.

### What this means

This week, nothing that has not already been set in motion given the 144-bit hash security level proposed last week.

In the next week or two, leanVM going with a 192-bit field instead of 128-bit.

In six months, EIP-8288 with leanPCS launching, which will inherit the leanVM field, both because it requires a field multiplication opcode in-EVM and because it requires a STARK to verify a polynomial commitment aggregate proof. Both would be using a 192-bit field instead of 128-bit.

Over the next few years, the next time we do a major revamp of any feature of Ethereum on CL, EL or DL, we should revamp it with the 160 bit security level directly in mind.

### What are the costs of going 160 bit?

The costs of security level are generally either O(λ) or O(λ²). The former implies a 1.25x increase, the latter a 1.5625x increase. The only pieces of Ethereum that are O(λ²) are signatures and STARKs. For signatures, 7 kB signature sizes have already been previously considered acceptable. STARKs are now [around 70 kB](https://www.yukon.org/recursion.fast), already far lower than the 128 kB we have been planning around for a long time, and so bumping back up to somewhere around 87-110 kB will still keep us in a very comfortable position.

All other parts of Ethereum would increase by 1.25x at most, and in many cases not increase at all.

-------------------------

