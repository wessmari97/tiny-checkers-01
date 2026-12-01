# Tiny Checkers v1 — Bitboard PVS-TT Checkers Engine

A checkers engine (8x8 English draughts, OpenSpiel rules) in a single
`main.py` of 4,017 bytes, Python 3.13 standard library only.

## Approach (from studying the leaderboard winners)

- **Bitboard** board (4x 32-bit boards: black/white men/kings).
- **PVS alpha-beta** with a **transposition table**, iterative deepening
  to a fixed **12,000-node budget** per move (never a clock, so replays
  are deterministic).
- **Quiescence search** through forced captures at every leaf (a leaf
  is never a position with a capture to make, like the house engines).
- **Evaluation**: material (man 100, king 300) + piece-square terms
  (men advance, kings centralise).
- Move generation: compulsory captures, multi-jumps, crowning ends
  the move. All rules verified against the kit's practice positions.

## Honest notes

- Practice Elo is measured with the kit's `grade-local`; the number
  is reported in the build log, not claimed here.
- The 1,300 Elo paid line (top 10) and the 1,240 Elo final line
  (top 46) come from the live leaderboard at build time; this v1
  is a first iteration and is expected to improve in later versions.

## Licence

MIT. See LICENSE.
