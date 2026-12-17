# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/oxrhein/json-cleanup-sprint/rank.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/oxrhein/json-cleanup-sprint/reward.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

make.fun entry: https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88 — `main.mjs` (Node 22, standard library only) reads a JSON array of objects from stdin, keeps the first record for each `id` in one Map pass, sorts survivors by ascending numeric `id` with an overflow-safe comparator, and writes the JSON array to stdout with every field preserved. `python3 main.py` writes the judged program text to `entry.txt`.
