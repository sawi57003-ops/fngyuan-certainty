// Sandbox entrypoint for predicted-predictions-week-01 (program/v1, Node 22, standard library only).
//
// Strategy (live bot in node/bot.mjs, run on our own infrastructure):
// "Fngyuan Certainty" — trade only near-certain favorites. Once a day the bot
// picks up to eight open Polymarket YES contracts priced between 0.80 and 0.97
// with a tight book (spread <= 0.05), most-traded first, ending at least eight
// days out so nothing resolves mid-race. Prices are read from Polymarket's
// public order book every poll; a short-vs-long moving-average momentum
// signal (fast 4 vs slow 12, threshold 0.1%) decides hold vs exit, and each
// position is capped at a small fraction of equity (MAX_POSITION_FRAC,
// run at 0.02) so a single upset cannot dent the MPPM(gamma=10) score, which
// punishes left-tail drawdowns far more than it rewards raw profit. Orders
// are tagged mf1.<commit8>.<n> for repo-to-tape attribution.
//
// This sandbox runs with no network and env_secrets: false, so the entrypoint
// itself only copies PREDICTED.json (the signed bind-by-receipt file) from the
// repository root (/bot) to /output/PREDICTED.json, byte for byte — the
// receipt signature must survive untouched, so no parsing or reformatting.
// main.py is the Python twin of this file; both do exactly this one copy.

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(join(BOT_DIR, 'PREDICTED.json'), join(OUTPUT_DIR, 'PREDICTED.json'));
} catch (err) {
  console.error(`PREDICTED.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
