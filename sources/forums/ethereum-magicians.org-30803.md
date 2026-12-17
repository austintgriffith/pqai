# PQ Stealth Account Bootstrap: spend a stealth address with one frame transaction (draft ERC)

https://ethereum-magicians.org/t/30803 , fetched 2026-12-17, 3 posts

siriusthemaster | 2026-12-16 16:40:00 UTC | #1

This is a new proposal of my own. 

It turns candidate B from my ethresear.ch post of 6 December (https://ethresear.ch/t/binding-a-one-time-stealth-address-to-a-pre-registered-pq-commitment-two-constructions-and-what-an-slh-dsa-backup-path-costs-on-a-7702-delegate/26353) into an ERC, now that Hegotá devnet-0 runs EIP-8141 frame transactions with leanSPHINCS proof frames. It follows the flow of namnc's PQ spending post (schemeId 5 and 6, https://ethresear.ch/t/pq-spending-for-stealth-address-protocol/26095) and I would like it to fit with it.

Problem

ERC-8441 makes the announcement layer post-quantum, but each output is still a secp256k1 EOA. Binding a PQ key to such an output needs a signature by the output (registry write, 7702 authorization, or the set-key operation in pr 12803), and that signature reveals the one-time public key that scheme 3 keeps hidden until spend. The only binding that needs no signature is the address itself.

Proposal

A new schemeId whose output is a counterfactual account: a CREATE2 address under the EIP-7997 factory whose init code commits to key_id = keccak256(verifier || claim_key), the same key id format as pr 12803.
Discovery is ERC-8441 unchanged: same KEM, view tag and announcement.
The sender only transfers and announces. Nothing is deployed, stored or signed per output.
The first spend is one frame transaction: proof frame (leanSPHINCS protocol verifier), deploy frame through the factory, a verify frame (self paid, or sponsored by the canonical paymaster), then the sweep. Both shapes follow EIP-8141 mempool prefixes, so an output that holds only ERC-20 assets can be sponsored and the fee reimbursed from the sweep.
Two modes: PQ only, or AND hybrid (PQ plus a secp256k1 claim by the one-time key).

What it does not do

The first spend reveals claim_key, so spent outputs are linkable to the meta-address. Unspent outputs stay unlinkable. Removing this needs a PQ signature with key blinding, or a proof of key knowledge such as the HSAP construction in namnc's post, and the verifier slot is there for it. I would rather say this up front.

Numbers, measured on hegota-devnet-0 on 15 December

Payment of ETH to a stealth address 204,600 gas, announcement 105,368, EIP-7851 migration of the stealth EOA 178,040. Then one frame transaction with a leanSPHINCS proof frame, a verify frame and a transfer: 385,184 gas (https://dora.hegota-devnet-0.ethpandaops.io/tx/0x07bca45e7307f34a83d773454dc785b63dd924cfd8d74891c34e4300fe92c9da).

Please do not read 385,184 as the cost of verification. 367,744 of it (95.5%) is the calldata floor on the 5,746 byte proof, the leanSPHINCS verification itself is 21,300 gas, and the transaction is about 140,570 gas without the floor. A sweep to a fresh address adds 183,600 state gas for the new account (568,976 in total, https://dora.hegota-devnet-0.ethpandaops.io/tx/0x0597268b690b3eca9351d353d11bb3d6a2dd0e714e25f9154131c06025b0a059 ). The top level status of a frame transaction reads 0x1 or 0x0 depending on which client answers, while every frame status is 0x1, so tooling should read the frame receipts.

These are the first stealth payments on Hegotá devnet-0 that we could find, so there is no earlier public number to compare with.

Not measured yet

This ERC's own layout. The spend above starts from a migrated EOA, so it has no deploy frame and no paymaster. The deploy frame, the sponsored layout and the AND mode are next, and I will post the receipts here. An SLH-DSA verification in a contract costs 767k to 894k gas in my runs, and of 152 sends of contract-verified SLH-DSA proof frames (38 cases at 4 validation budgets up to 2M gas), none of the 152 was included on chain: at the three larger budgets every response either lists all seven client families rejecting it or carries the verify gas exceeded error, and at 100k one valid case got a hash back but never landed. That is why this uses the protocol verifier. The corpus, the signed transactions and every RPC answer are public: https://github.com/siriusthemaster/erc8441-hegota-lifecycle/tree/main/corpus/slhdsa-128s

leanSPHINCS is under audit and may change.

Draft: https://github.com/siriusthemaster/ERCs/blob/pq-stealth-account-bootstrap/ERCS/erc-draft_pq_stealth_account_bootstrap.md
Key derivation draft it builds on (my companion proposal): https://github.com/siriusthemaster/ERCs/blob/pq-stealth-key-derivation/ERCS/erc-draft_pq_stealth_key_derivation.md
Harness: https://github.com/siriusthemaster/ecrecover-lockout-harness
Explorer: https://dora.hegota-devnet-0.ethpandaops.io

Questions

1. Does the validation prefix (proof, deploy, verify) fit MAX_VERIFY_GAS at 100k, or does this need the 300k under discussion? Without the deploy frame the measured prefix is 26,593 gas.
2. Should the account carry key_id immutably, or reference a registry for rotation at the cost of a visible link?
3. Is AND hybrid the right default, given the liveness cost of two keys?
4. Does anyone know a key blinding construction for FIPS 204, FIPS 205 or leanSPHINCS that a payer can compute without being able to sign?
5. Should this be its own schemeId, or a spending profile under schemeId 6?

Corrections are welcome. Errors are mine.

-------------------------

Zealynx | 2026-12-17 13:37:58 UTC | #2

For the sponsored path, the canonical paymaster is repaid from the sweep, so it carries the risk that the sweep frame fails after verification has passed: a token that pauses or blocks the transfer, or a balance that has already moved. Does the EIP-8141 mempool prefix let the paymaster's verify frame check that the sweep will succeed, or should the ERC limit sponsorship to tokens whose transfer can't fail for that address? Either way, saying which side absorbs a failed sweep would help paymaster operators decide whether to support it.

-------------------------

siriusthemaster | 2026-12-17 15:18:39 UTC | #3

good question

the validation prefix runs before the sweep, so a paymaster can simulate the sweep, but it cannot rule out a token that pauses later or a balance that moves before inclusion. my preference is to say in the draft which side absorbs a failed sweep: the paymaster is repaid only from a successful sweep, so it carries that risk, and sponsorship can be limited to tokens whose transfer cannot fail for that address. i will add a section on this to the draft. corrections welcome.

-------------------------

