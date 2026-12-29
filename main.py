"""Entrypoint the make.fun sandbox runs for predicted-predictions-week-01.

Why this file does almost nothing: the grading sandbox has no network and
no secrets (env_secrets: false), so it cannot trade. All it must prove is
which predicted.gg agent this repo belongs to. That proof is PREDICTED.json,
the signed bind-by-receipt file sitting in the repo root, so I copy it
unchanged into the output directory and exit.

The actual trading happens outside the sandbox, on our own machine, where
node/bot.mjs runs the "Fngyuan Certainty" idea: only near-certain Polymarket
YES favorites (roughly 0.80-0.97, tight spread, resolving well after the
race ends), tiny position size per contract, momentum-based exits. Keeping
drawdowns shallow matters more than squeezing profit here because the score
is MPPM(gamma=10), which punishes a bad left tail hard.

Python 3.13, standard library only. Paths default to /bot and /output but
can be overridden with MAKEFUN_BOT_DIR / MAKEFUN_OUTPUT_DIR for local tests.
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    # Where the repo is mounted, and where the sandbox collects artifacts.
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    # The output dir may not exist yet on a fresh sandbox run.
    output_dir.mkdir(parents=True, exist_ok=True)

    source = bot_dir / "PREDICTED.json"
    destination = output_dir / "PREDICTED.json"

    try:
        # Byte-for-byte copy: the receipt signature inside must stay valid,
        # so no reformatting, no JSON round-trip.
        shutil.copyfile(source, destination)
    except OSError as exc:
        # Missing/unreadable receipt = unbound repo; fail loudly, exit 1.
        print(
            f"PREDICTED.json could not be copied from {bot_dir}: {exc}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
