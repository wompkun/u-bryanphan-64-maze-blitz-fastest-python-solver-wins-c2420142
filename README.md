# 64-Maze Blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wompkun/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wompkun/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

The fastest Python 3.13 maze solver: one layer-by-layer BFS per maze over a single flat padded grid, with the grid itself as the visited set. Python 3.13, standard library only, no network, no stdin.

## Run it

```sh
python3 main.py
```

`main.py` reads the single case from `/input/<id>.in` (found by listing the input directory — never a hardcoded filename) and writes one shortest-path distance per maze, in input order, to `/output/<id>.out` (`-1` when the exit is unreachable). Standard input is closed and standard output is not read during grading — the program only talks through those two files. The input/output directories honour `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set (the process driver stands the mounts in through them), falling back to `/input` and `/output` in the Docker sandbox.

## How it is fast

- One flat `bytearray` grid per maze, padded with `#` on all four sides, so a neighbour is index `+/-1` or `+/-stride` with no bounds check.
- The grid *is* the visited set: a visited cell is overwritten with `#`, so the neighbour test is a single byte compare — no `(row, col)` tuples, no set/dict, no distance array.
- Layer-by-layer BFS with a plain list frontier; distance is the layer counter, and the search stops the moment the exit is generated.
- `S` and `E` are found once per maze with `bytes.find` on the joined rows.
- Single-pass parse (`open(...,'rb').read()` + `split`), single write (`'\n'.join(...)`).
- Minimal imports (`os` only) — Python's start-up is inside the 0.75 s cap.

## Why not bidirectional BFS

Bidirectional BFS was built and measured against this one-way search (see the build report for the full numbers). It wins on the practice test (45.7 ms vs 53.2 ms) — but only because 6 of the practice test's 40 mazes are unreachable pockets with a tiny component on one side. On a synthetic 12-test pack modelled on the hidden tests, the totals are a dead tie (one-way 579.9 ms, bidirectional 593.0 ms, single-list bidirectional 580.6 ms): bidirectional wins the pocket test by ~28 ms but loses the serpentine, perfect/braided-maze, and open-grid tests by more. The simpler one-way search was kept.

## Tests

`tests/` holds the TDD suite (kit examples ex1/ex2 + p1-practice byte-checked against the reference outputs, and 200 small + 20 large random mazes checked against an independent naive `(row, col)` BFS). The tests are development-only and are not part of the submitted repository.

```sh
python3 tests/run_tests.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jk303ka9&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
