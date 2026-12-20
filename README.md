# Bitprobe Maze Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/hioraeriska/maze-py-v7/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/hioraeriska/maze-py-v7/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fastest Python maze shortest-path solver: a bit-parallel BFS probe over the
whole grid as one big integer, switching to bucket A* on open grids and to
bidirectional cell BFS when the frontier stays sparse (perfect/serpentine
mazes). Reads mazes from the input directory and writes one shortest-path
length per maze.
