# leo.gwei (@Leo_Glisic), 2026-12-09

https://x.com/Leo_Glisic/status/2130685080624586914

16-part thread. Read in full 2026-12-10. One person's explainer, not a decision.

---

**1/16** How will EOAs migrate to PQAI? The smoke has turned [mostly] white. Three EIPs will do it: 7851 : retires ECDSA keys. 8141 : allows for new signature schemes. 8151 : prevents ecRecover from breaking. Let's dive in!

**2/16** An EOA is an Externally Owned Account, which is a user's address. Only EOAs can initiate transactions on the network. An EOA by default has no code, but it can take on code and delegate authority via EIP-7702. We'll call these 'Smart Accounts'

**3/16** But delegation is not a transfer of authority. With 7702 alone, the original key still controls the account. And if elliptic curves are broken, the EOA is vulnerable. So we need a way to disable to original ECDSA key, and make sure new keys work.

**4/16** A while back, 7702 enabled an EOA to also become a Smart Account. 7851 will now enable the Smart Account to call SETSELFDELEGATE (newDelegate). The old key can never again send a tx or change the delegate. So how are transactions authorized after that? Enter 8141.

**5/16** 8141 breaks down a transaction into steps called Frames, and each Frame has a mode. The four modes are PROOF, VERIFY, SENDER, and DEFAULT. PROOF + VERIFY authorize the transaction, while SENDER + DEFAULT is the transaction itself.

**6/16** PROOF frames contain a public key, transaction hash, a signature, and the verifier contract, which they run to confirm that the signature is valid. We use one PROOF frame per sig. If any fails, the whole transaction is invalid. Else it proceeds to VERIFY.

**7/16** VERIFY confirms that the signature claims are valid from the PROOF mode and enforces the smart account policy, such as a 2 of 3 multisig. It then calls the APPROVE opcode to proceed with the transaction as specified in SENDER and DEFAULT frames.

**8/16** The design is highly modular. Signature schemes do not need to be verified by precompiled contracts (which can only be done via PROOF), and can be verified by a regular contract (which can be run done in PROOF or in VERIFY frames).

**9/16** This means PROOF is optional, while VERIFY is required, to either check the signature(s) itself, or to check that the PROOF mode did it. Either way, we now have a way to proceed with a transaction without the original ECDSA signature. So what does it all look like?

**10/16** Say we want to migrate from an EOA w/out code to a Smart Account requiring two signatures from different schemes. Let's suppose that code is already deployed at contract Bob. First, we generate two public/private key pairs corresponding to the two signature schemes.

**11/16** Next, we delegate to Bob, via EIP-7702, and write the two public keys. The code for Bob is stored at Bob's address, the two public keys are stored at our EOA address. This enables many EOAs to use the same Bob code, each storing their own new public keys.

**12/16** Third step: we call Bob's SETSELFDELEGATE, and we name Bob as the self-delegate, permanently disabling our ECDSA private key. From now on, our address is purely a storage location, permanently decoupled from our public keys. Now, let's do a simple transfer.

**13/16** Say we want to send 1 ETH. We generate the two signatures and submit them along with the transaction. This results in two PROOF frames (one for each sig). Then the VERIFY frame checks that both signatures passed, and calls APPROVE to proceed with the ETH transfer.

**14/16** That sums up 7851 and 8141. Now 8151. ecRecover takes an ECDSA sig and returns the public address. But that shouldn't work if the ECDSA key has been disabled. How can it tell? With 7702 today, a Smart Account's code reads [0xef0100]+[delegate contract address]. The prefix says 'This is 7702, go execute this code instead.' Once SETSELFDELEGATE is invoked, the prefix changes to [0xef0101]. That's how ecRecover knows the ECDSA key is no longer valid, so it returns no address. But that distinction can be useful elsewhere!

**15/16** For example, in governance. If ECDSA breaks, forged votes from unmigrated addresses could put the whole protocol at risk. One mitigation could be that their voting power is discounted more and more over time until they migrate.

**16/16** You're now up to speed on what's changing w/ respect to EOA migration. Just remember, they all use 8, 5, and 1 a lot: 7851, 8141, 8151. 7851 retires the old key. 8141 gives us frames. 8151 is about backward compatibility. Ticker, ETH be thy name.

## Replies by the author

- On EIP-1271 when ecRecover returns empty: "that depends on Bob's code. A proper implementation of isValidSignature() would handle that case, and look to see how the signature should be verified (ie what are the verifier contracts)... Bob can also choose not to support isValidSignature() tho." ([reply](https://x.com/Leo_Glisic/status/2130772139108360240))
- "Disabling ECDSA is opt-in. If an EOA doesn't do it, it doesn't get disabled." ([reply](https://x.com/Leo_Glisic/status/2130810887300894861))

## My notes against the EIP texts

- Matches EIP-8141, 7851 and 8151 as I read them on Dec 10.
- The thread migrates in three steps (7702 delegate, write keys, SETSELFDELEGATE). EIP-8141's example 1c does it in one frame transaction.
- New idea not in any EIP: apps (governance) can read the `0xef0101` prefix to tell migrated accounts from unmigrated ones, and discount unmigrated voters over time.
