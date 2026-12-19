# Eisblume Decision Log

- If wallet teams broadly support the keystore and can present a keystore implementation that is safe in the mempool, we would accept supporting it in the public mempool
- Default account should be codeless native definition and handle migration
- Allow people to delegate to default code
- Allow any crypto in default account that can be done with PROOF
	- Will write scheme to state
- Allow SETSELFDELEGATE in initcode
	- We should standardize that the public key must in the initcode so the address can be derived from the code
    - Allow SETSELFDELEGATE to be as consistent as possible, even in DELEGATECALL
- Either make SELFDESTRUCT revert in frames unilaterally or behave as SENDALL always
- Minimize as much as possible in mempool, but expiry is easy and probably high value
    - Codify peer rules
- Data not in VERIFY gas limit
- Benchmark the 9000 base gas for frame tx
    - Normally the 12,000 gas charges 3,000 for ecrecover, but frames doesn't do that until later so we postpone that charge until it actually happens
- Lower floor for signatures to 48/50 gas per bytes
    - You can't read signature in evm, so no data smuggling
    - Temp until 8288
- 40 byte signature hash, 32 byte txRoot (mpt value), 32 byte txHash (rpc)
- Default to FIPS/NIST/SHAKE256/320, but reconsider ssz in 2 weeks ACDE
- Remove sighash from txparam
- (tent) support ERC-1271 signatures
- Use the sighash as the user-facing tx hash identifier, internally continue using the hash of the full tx object
    - This keeps the user facing hash stable even if there is malleability in the signature schemes


hegota-devnet-1 Dec 21

## Added 2026-12-17 from the recordings

- Keystore: "broadly support" means wallets covering ~80% of users (~3 wallets); the wallet group comes back within 1–2 weeks with both options (in-account vs keystore) presented; must not delay the default account work; the key row layout is standardized either way; a keystore maps account → key one-to-one
- Store the full 40-byte leanSPHINCS key (two slots) instead of a 32-byte hash of it
	- A 32-byte identifier caps collision resistance at 128-bit (preimage stays 256); matters only where an attacker can choose both keys
- PQ key lives in storage (or the keystore), never in code; default code does not derive the address from the key
- No un-delegation / return to ECDSA
	- A temporary in-tx re-enable was floated as an idea only; no plan to do it
- EIP-8151 ships with vouching via a VOUCH opcode (EIPs #12965); ecrecover 2,800 incl. the 200 code check, needs a warm address; accept residual losses; outreach to the top 10–20 findings per family; wallets do a pre-migration check
- Mempool v1: PROOF/VERIFY shapes only; paymasters out (users pay their own tx); expiry kept (required vs recommended still open); strict disconnect on stateless-invalid payloads, rate-limit state-dependent failures; no mass-invalidation surface
- Multi-proof txs under the VERIFY cap (Safe): nested-Safe pattern now, aggregation later; no protocol change
- Working timeline: Hegota end of Q1 2027, client release cut early February; SSZ decision at ACDE Dec 29 with libraries and the SSZ2 proposal in hand, not automatic
