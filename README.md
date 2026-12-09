# u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gemarizkyu/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gemarizkyu/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Write a fast Python 3.13 exact shortest-path solver for 64 grid mazes. Free to enter; top 3 least CPU time share $2.00 USDC.

## Run it

```sh
python3 main.py
```

## How it works

`main.py` reads the single batch file in `/input` (`/input/<id>.in`) and
writes one answer per maze to `/output/<id>.out`: the fewest
4-directional steps from `S` to `E`, or `-1` when `E` cannot be reached.

The solver is a bidirectional breadth-first search over a flat grid
padded with walls. The two searches expand level by level, always
growing the side whose frontier is shallower, and stop once the two
frontier depths add up to the best meeting found, which proves no
shorter path is left. Wide open mazes then cost about half the cells
of a one-sided search, while narrow corridors cost about the same.

Local check against the kit examples: `ex1-brief`, `ex2-edges` and the
`p1-practice` test (40 mazes, about 212,000 cells) all pass, the
practice test in about 0.05 s including Python start-up.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
