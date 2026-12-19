// Model of Instant Wallet's post-quantum status on one network (iw-pq origin/pq).
// The UI's green "Post-quantum" = upgraded(s) && !outdated(s) && !partly(s)  (components/safe/Keys.tsx:598).
// Owners are kinds, not addresses. Recovery addresses are left out on purpose: docs/PQ.md already says they are curve keys.

type Kind = "pass" | "passPQ" | "wedgie" | "wedgiePQ" | "wallet";
type Add = "wedgie" | "wedgiePQ" | "wallet";

let owners: Kind[] = ["pass"];
let threshold = 1;
let roles = false; // the daily limit (Roles modifier on)
let rolesMember: "pass" | "passPQ" | null = null;
let allowance = false; // Safe's AllowanceModule on (repeat.ts allowanceCalls): a delegate wallet takes what it was given
let delegate = false; // some delegate holds an allowance

const has = (k: Kind) => owners.includes(k);
const pqKind = (k: Kind) => k === "passPQ" || k === "wedgiePQ";

// --- the app's own predicates, as in web/lib/safe/pq/upgrade.ts ---
// fits: threshold === 1 && owner among owners && !roles
const fits = () => threshold === 1 && (has("pass") || has("passPQ")) && !roles;
const upgradedNow = () => has("passPQ"); // st.pq: this passkey's both-keys signer is an owner
const canUpgrade = () => !upgradedNow() && has("pass") && fits();
// partly: owners.length - 1 > Object.keys(pqWedgies).length
const partly = () => upgradedNow() && owners.length - 1 > owners.filter(k => k === "wedgiePQ").length;
const green = () => upgradedNow() && !partly(); // (outdated left out: builds don't change what keys sign)

// --- what the UI lets the owner do ---
export const upgrade = () => {
  if (!canUpgrade()) return;
  owners = owners.map(k => (k === "pass" ? "passPQ" : k));
};

// Keys.tsx: add a signer, keep or raise the threshold. Going from 1 to 2 adds the daily limit for this
// network's own signer first (budgetFirst, Keys.tsx:412: account = onChain(...), the both-keys one once upgraded).
export const addSigner = (k: Add, need: 1 | 2) => {
  if (owners.length >= 3 || has(k)) return;
  if (need > owners.length + 1) return;
  if (threshold <= 1 && need > 1 && !roles) {
    roles = true;
    rolesMember = has("passPQ") ? "passPQ" : "pass";
  }
  owners = [...owners, k];
  threshold = need;
};

export const removeSigner = (k: Add) => {
  if (!has(k)) return;
  owners = owners.filter(x => x !== k);
  if (threshold > owners.length) threshold = owners.length;
};

// the Allowance app (repeat.ts): the wallet turns the module on, the app gives another wallet an allowance
export const allowanceOn = () => {
  if (allowance) return;
  allowance = true;
};
export const giveAllowance = () => {
  if (!allowance || delegate) return;
  delegate = true;
};

// --- properties ---
// Green means no key that isn't post-quantum can move money on this network.
const plainPathToMoney = () =>
  // a set of plain-key owners that meets the threshold
  owners.filter(k => !pqKind(k)).length >= threshold ||
  // the daily limit spent by a plain passkey signer
  (roles && rolesMember === "pass") ||
  // an allowance taken by a delegate wallet (an EOA: a curve key)
  (allowance && delegate);

export const greenIsTrue = () => !green() || !plainPathToMoney();
