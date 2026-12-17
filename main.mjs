// JSON cleanup: keep the FIRST record per id, sort by ascending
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

process.stdout.write(JSON.stringify(cleaned) + '\n');
