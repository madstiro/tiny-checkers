# Tiny Checkers

A checkers engine in 4,096 bytes of Python (standard library only) for
the make.fun tiny-checkers bounty. It plays 8x8 English draughts
(OpenSpiel dialect: Black first, compulsory captures, multi-jumps,
crowning ends the move, 40-ply no-capture draw, 400-ply cap) against the
house ladder over HTTP at `MAKEFUN_ENV_URL`.

The engine is a bitboard negamax search with alpha-beta pruning, a
transposition table, killer/history move ordering, capture quiescence,
and the house's own piece-square evaluation (man 100, king 130, advance
and centrality terms, plus a trade bonus when ahead). It searches to a
fixed node budget per move (5,000 nodes, tapering in long games), never
to a clock, so a replayed trial plays the same moves.

Run it with `MAKEFUN_ENV_URL` set to the env, e.g.:

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
