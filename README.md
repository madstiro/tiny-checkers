# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/madstiro/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/madstiro/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python (standard library only) for the make.fun tiny-checkers bounty. It plays 8x8 English draughts (OpenSpiel dialect: Black first, compulsory captures, multi-jumps, crowning ends the move, 40-ply no-capture draw, 400-ply cap) against the house ladder over HTTP at `MAKEFUN_ENV_URL`.

The engine is a bitboard negamax search with alpha-beta pruning, a transposition table, killer/history move ordering, capture quiescence, and the house's own piece-square evaluation (man 100, king 130, advance and centrality terms, plus a trade bonus when ahead). It searches to a fixed node budget per move (5,000 nodes, tapering in long games), never to a clock, so a replayed trial plays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=azvh0aw2&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
