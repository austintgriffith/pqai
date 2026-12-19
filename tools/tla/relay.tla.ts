// Model of Instant Wallet's relay send (iw-pq origin/pq, web/lib/safe/relayGuard.ts relaySend + withLock).
// Two sends, A and B, on one chain, one relay key. Each send: take the lock (SET NX EX 20), read the pending
// count and the remembered nonce, pick a nonce, send, remember it (SET EX 10), unlock (only if still mine).
// Timeouts are actions that can fire at any moment: the lock's 20 s, and the remembered nonce's 10 s.

type R = "A" | "B";
type Phase = "idle" | "locked" | "picked" | "sent" | "done";

// pickNonce, copied verbatim from relayGuard.ts:167
const pickNonce = (pending: number, last: number | null) => (last !== null && last + 1 > pending ? last + 1 : pending);

let phase = { A: "idle" as Phase, B: "idle" as Phase };
let nonceOf = { A: -1, B: -1 };
let lock: R | null = null;
let kvNonce: number | null = null;
let sent: number[] = []; // nonces the relay key put on the chain, in order
let lagged = false; // a load-balanced RPC may answer one send behind (route.ts:276 comment); at most once

export const take = (r: R) => {
  if (phase[r] !== "idle" || lock !== null) return;
  lock = r;
  phase[r] = "locked";
};

// count(): getTransactionCount(pending). Fresh = sent.length. A lagging node may miss the newest one.
export const pick = (r: R, lag: boolean) => {
  if (phase[r] !== "locked") return;
  if (lag && (lagged || sent.length === 0)) return;
  const pending = lag ? sent.length - 1 : sent.length;
  if (lag) lagged = true;
  nonceOf[r] = pickNonce(pending, kvNonce);
  phase[r] = "picked";
};

export const send = (r: R) => {
  if (phase[r] !== "picked") return;
  sent = [...sent, nonceOf[r]];
  phase[r] = "sent";
};

export const remember = (r: R) => {
  if (phase[r] !== "sent") return;
  kvNonce = nonceOf[r];
  if (lock === r) lock = null; // unlock(key, mine)
  phase[r] = "done";
};

// the lock's EX 20 runs out while its holder is still between take and remember (a slow send)
export const lockTimesOut = () => {
  if (lock === null) return;
  lock = null;
};

// the remembered nonce's EX 10 runs out
export const memoryTimesOut = () => {
  if (kvNonce === null) return;
  kvNonce = null;
};

export const noNonceTwice = () => new Set(sent).size === sent.length;
