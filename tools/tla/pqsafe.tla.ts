// Model of wedgie.dev /pqsafe owner changes (wedgie-dev origin/main, src/pages/safe.ts).
// Owners are kinds: "one" = the wedgie's one-key (post-quantum only) owner, "both" = the owner that needs both of
// the wedgie's keys, "wallet" = a browser wallet (a curve key). `chosen` = the threshold the person last picked.

type Kind = "one" | "both" | "wallet";

let owners: Kind[] = ["one"];
let threshold = 1;
let chosen = 1;

const has = (k: Kind) => owners.includes(k);

// addOwner (safe.ts:1770): addOwnerWithThreshold(a, th), th picked in the sheet
export const addWallet = (th: 1 | 2) => {
  if (has("wallet") || th > owners.length + 1) return;
  owners = [...owners, "wallet"];
  threshold = th;
  chosen = th;
};

// changeThreshold (safe.ts:1823)
export const setThreshold = (th: 1 | 2 | 3) => {
  if (th > owners.length || th === threshold) return;
  threshold = th;
  chosen = th;
};

// pqMove (safe.ts:1717), offered whenever the one-key owner is an owner (safe.ts:849); no threshold check
export const moveStep1 = () => {
  if (!has("one") || has("both")) return;
  owners = [...owners, "both"];
  threshold = 1; // E.addOwnerData(both, 1)
};
export const moveStep2 = () => {
  if (!has("one") || !has("both")) return;
  owners = owners.filter(k => k !== "one");
  threshold = 1; // E.removeOwnerData(prev, old, 1)
};

// The move must not lower how many signatures the Safe needs.
export const moveKeepsThreshold = () => threshold >= Math.min(chosen, owners.length);
