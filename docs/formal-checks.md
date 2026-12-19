# Formal checks of the PQ wallet code

As of Dec 19, 2026. What a model checker found in wedgie.dev and Instant Wallet's post-quantum code, and how.

## Result

Three problems. 1 and 2 fixed Dec 19; the models pass with the fixes. 3 is open.

| # | Where | Problem | How bad |
|---|---|---|---|
| 1 | wedgie.dev `/pqsafe` | "Make it need both keys" turns a 2-of-2 Safe into 1-of-2. The other owner's normal key can then sign alone. | Real. Weakens a Safe without saying so. The other owner must co-sign step 1, but its label doesn't mention the threshold. |
| 2 | Instant Wallet (`pq` branch) | Shows green "post-quantum" while another wallet holds an allowance it can take with a normal key. | A wrong label. The amount is capped by the allowance. Not in `docs/PQ.md`. |
| 3 | Instant Wallet relay | Two sends can get the same nonce. | Rare. One transaction fails or replaces the other. Money is safe. |

Code checked: Instant Wallet `pq` branch at [`ffb16ff`](https://github.com/clawdbotatg/instant-wallet/tree/ffb16ff), wedgie-dev `main` at [`423468f7`](https://github.com/clawdbotatg/wedgie-dev/tree/423468f7).

## The tool

[TLA-ts](https://github.com/aidenybai/tla-ts) (Aiden Bai, [Dec 18](https://x.com/aidenybai/status/2133966772025901418)). It turns TypeScript into TLA+ and checks it.

- You write state as top-level `let`s, actions as exported functions, and rules as exported functions that return true or false.
- It tries every order of actions, with every argument value, and reports the shortest path that breaks a rule.
- It checks logic: order of steps, races, state. It does not check crypto. It says nothing about leanSPHINCS itself.

## The process

1. **Read the code, pick the logic.** The app code calls chains, passkeys and a USB device, so the checker can't run it as it is. I picked three pieces where order and state matter: the relay's nonce lock, the rule that turns the PQ status green, and wedgie.dev's owner changes.
2. **Write a small model of each.** One file each, in `tools/tla/`. Each action matches one step in the code, with the file and line in a comment. Where the code is pure, it is copied as is (`pickNonce`, `partly`, `fits`). Timeouts and a lagging RPC node are actions that can happen at any moment.
3. **Write down the rule that must always hold.** No nonce used twice. Green means no normal key can move money. Moving to both keys never lowers the threshold.
4. **Run it.** `npx tla <file>.tla.ts`. Each run took seconds.
5. **Read each failing path, then check it in the real code.** A path is only a bug if the real code allows every step. For each one I found the line that allows it.
6. **Find the cause.** Turn off one action at a time and run again. That shows which step causes the break.

## 1. wedgie.dev: the move to both keys drops the threshold

Model: [`tools/tla/pqsafe.tla.ts`](../tools/tla/pqsafe.tla.ts). Rule: the move must not lower the number of signatures the Safe needs.

The path it found:

1. A Safe has the wedgie's one-key owner. 1 of 1.
2. A browser wallet is added. 2 of 2.
3. Step 1 of the move adds the both-keys owner with threshold **1**. Now 1 of 3.

Step 2 removes the old owner, again with threshold 1. End state: browser wallet + both-keys owner, 1 of 2.

In the code (`src/pages/safe.ts`):
- Line 849 offers the button whenever the one-key owner is an owner. No check of the threshold or other owners.
- Line 1731: `addOwnerData(both, 1)`. Line 1733: `removeOwnerData(..., old, 1)`. The 1 is hard-coded.

**Fixed Dec 19** in wedgie-dev [`a3bc3cb4`](https://github.com/clawdbotatg/wedgie-dev/commit/a3bc3cb4): both steps keep the Safe's threshold. Not tried on a wedgie yet.

## 2. Instant Wallet: green ignores allowances

Model: [`tools/tla/status.tla.ts`](../tools/tla/status.tla.ts). Rule: if the status is green, no key that isn't post-quantum can move money. The model counts three ways to move money: enough normal-key owners, a daily limit held by a normal key, and an allowance taken by another wallet.

The path it found:

1. Upgrade. The status is green.
2. Turn on allowances (the Allowance app).
3. Give another wallet an allowance. Still green.

In the code:
- `web/lib/safe/pq/upgrade.ts:41`: `partly()` counts owners only.
- `web/components/safe/Keys.tsx:598`: green = upgraded, not outdated, not `partly`.
- `web/lib/safe/state.ts:493` already reads whether allowances are on (`st.allowances`). Nothing uses it for the status.

With allowances turned off in the model, it passes: 58 states, no break. The daily limit is fine: after the upgrade it is given to the both-keys signer (`Keys.tsx:105`, `onChain`), and a wallet that already has one can't upgrade (`fits`).

**Fixed Dec 19** in instant-wallet `pq` [`cd14f31`](https://github.com/clawdbotatg/instant-wallet/commit/cd14f31): allowances on makes it Partly (yellow), and `docs/PQ.md` lists it. Recovery addresses were already listed there and were left out of the model.

## 3. Instant Wallet relay: same nonce twice

Model: [`tools/tla/relay.tla.ts`](../tools/tla/relay.tla.ts). Two sends, one relay key. Each send takes a lock, reads the pending count and the last nonce it remembers, sends, then remembers the nonce. Rule: no nonce used twice.

Run with each cause turned on alone:

| Lock can time out (20 s) | RPC node can lag | Result |
|---|---|---|
| no | no | passes (27 states) |
| no | yes | breaks |
| yes | no | breaks |

- **Lag:** send A finishes. 10 s later the remembered nonce expires (`NONCE_MEMORY = 10`, `relayGuard.ts:165`). Send B reads the count from a node that hasn't seen A yet and picks A's nonce.
- **Lock timeout:** send A takes the lock and picks a nonce, but takes over 20 s to send (`EX 20`, `relayGuard.ts:205`). The lock expires. Send B takes it, reads the same count and picks the same nonce.

Both need something slow or stale, so this is rare. Fixes: remember the nonce longer than a block or two, or don't let a send run after its lock expires.

## Limits

- These are models of the code, not the code itself. A model can be wrong. Each failing path was checked against the real code by hand.
- Small bounds: two sends, up to three owners. A bug that needs more isn't covered.
- A pass covers only the rules written down.
- The firmware (MicroPython), the contracts (Solidity) and the crypto were not checked.

## Run it again

```sh
cd tools/tla
npx tla relay.tla.ts -noTE
npx tla status.tla.ts -noTE
npx tla pqsafe.tla.ts -noTE
```

Needs Node 22 or newer. `npx` fetches the `tla` package.
