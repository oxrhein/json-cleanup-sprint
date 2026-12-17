"""JSON Cleanup Sprint: One Program, Perfect Output — make.fun entry.

Judged as text: writes the main.mjs program (<=1000 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt). The same
program ships in this repo as main.mjs and runs on Node 22 with the
standard library only: it reads a JSON array of objects from stdin,
keeps the first record for each id, sorts the survivors by ascending
numeric id, and writes the resulting JSON array to stdout with every
field preserved.
"""
import os

ENTRY = """// JSON cleanup: keep the FIRST record per id, sort by ascending
// numeric id, preserve every field. Node 22, standard library only.
import { readFileSync } from 'node:fs';

// Input is always a valid JSON array of objects with safe-integer ids.
const records = JSON.parse(readFileSync(0, 'utf8'));

// One O(n) pass: a Map remembers ids already kept, so the first
// record for each id wins; later duplicates drop, whatever their data.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Exact numeric order, negatives included. Comparing with > and <
// (instead of subtracting) stays correct for the largest safe ids,
// where a.id - b.id could lose precision. Records pass through
// untouched, so every field is preserved exactly as read.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);

process.stdout.write(JSON.stringify(cleaned) + '\\n');"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
