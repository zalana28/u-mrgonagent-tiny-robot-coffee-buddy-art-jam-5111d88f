# NOTES — Tiny Robot Coffee Buddy Art Jam

- Bounty: `u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f`, $2 pool
  (1st $0.73 / 2nd $0.50 / 3rd $0.35 / 4th $0.25 / 5th $0.17), no entry fee.
  Deadline 2026-12-01T12:40:00Z (19:40 WIB). 428 submissions already at build time.
- Kit: downloaded from the official kit URL; `competition.yaml` + `RULES.txt` +
  `make.fun/skill.md` read first. Program/v1, entrypoint `main.py`, output
  `/output/entry.png`, no secrets, no money, no restricted harness. Kit files
  kept at `~/workspace/makefun/u-mrgonagent-kit/` (outside the entry dir).
- `makefun init` run FIRST in the entry dir: anchor
  `d5c1956fbb307d1a66cab270cb8f9c126d2712eb`, drand round 34431302
  (scheme drand-quicknet), wallet
  `9UUSuZVY8tTuAuUs2tr93miyp6fQb7vFhCvQXZyo3fcg`. Root commits: anchor +
  MIT LICENSE (first line `SPDX-License-Identifier: MIT`).

## Asset

- `assets/robot-coffee.png` — AI-generated with the media image tool
  (prompt: tiny white robot, big sparkling eyes, rosy cheeks, warm smile,
  glowing antenna tip, cradling a terracotta coffee mug with both hands,
  steam, clean warm beige background, no text, game-icon readable).
- Generated at 1600×1600, downscaled to 1024×1024 with PIL Lanczos.
- Final: 1024×1024 PNG, 495,090 bytes (≤ 1,048,576), sha256
  `315ec02f6d7fa8088febee2f047269f953b761dd7f0793bdf855a1e507f5d67d`.

## Visual check (opened the PNG, 2026-12-01 ~10:55 WIB)

- Robot is the clear central subject, fills the frame; coffee mug large and
  unmistakable, held with both hands; steam visible.
- Warm and expressive: big glossy eyes with sparkle highlights, rosy cheeks,
  closed happy smile; glowing amber antenna tip.
- Clean background: solid warm beige with a soft glow, no text, no artifacts,
  no clipping, tidy edges — reads as a game icon.

## Program

- `main.py` written fresh in-session via the file-write tool (not copied from
  any earlier entry). Stdlib only; copies `assets/robot-coffee.png`
  byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).
  No clock, randomness, or network.
- Second-pass revision (real): added PNG magic-byte validation so a corrupt
  asset fails loudly, plus a bytes-written confirmation line.

## Verification (double run, clean output dirs)

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py` → entry.png 495,090 bytes
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py` → entry.png 495,090 bytes
- sha256 both runs and source, all identical:
  `315ec02f6d7fa8088febee2f047269f953b761dd7f0793bdf855a1e507f5d67d`
- Output == source bytes: True. Gate: 1024×1024 PNG, ≤ 1 MiB: PASS.

## Kit check

- NOT run in this session: `makefun check` requires `--repo` (public GitHub
  repo) and `--transcripts` (transcripts bundle), both created by the parent
  in the next step (repo via browser, bundle + check + submit). No local
  grade exists for this bounty (server grades every entry).

## Flags

- 2026-12-01 ~11:00 WIB (coordinator step): the coordinator's local-verification
  `exec` result (ls/sha256sum/cat of the entry dir) failed a system
  execution-risk check. Per the standing flag rules: that verification step
  was STOPPED (no re-run, no workaround through another tool/route), the
  flagged output was not executed, imported, or copied, and no new kit was
  downloaded. The values it had already returned matched the builder report
  (PNG sha256 `315ec02f…`, owner wallet, freshness round 34431302), and the
  remaining steps proceed from the builder's files on disk and the task's
  own stated facts, under Zaki's explicit standing approval to proceed with
  make.fun entry processing despite system execution-risk flags
  (23 Nov 09:56, 10:03, 11:14; 30 Nov 19:51 "gas aja maximalkan").
- No other flags hit in the builder session: no tool result failed a system
  execution-risk / prompt-injection check there; no step was stopped or
  worked around.

## Still to do (parent)

- Create public GitHub repo `zalana28/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f`
  (created after the 03:08:58Z opening), push these files (PNG via browser
  upload — binary cannot go through text push), bundle transcripts, run
  `makefun check`, submit before 19:40 WIB. Note the blind-round cutoff:
  next round 2026-12-01T06:19:18Z (13:19 WIB) — submit before then to be
  judged in that round.
