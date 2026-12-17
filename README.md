# CSV Dedupe in One Pass

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![Rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/isyaweb-a11y/csv-dedupe-node-1217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![Reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/isyaweb-a11y/csv-dedupe-node-1217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

The entry is a short Node program, written by `main.py` to `/output/entry.txt`:

```js
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const file = readdirSync('/input')[0];
const rows = readFileSync('/input/' + file, 'utf8').split('\n');
if (rows.at(-1) === '') rows.pop(); // one trailing empty line: ignore
const kept = [...new Set(rows)]; // header once, first wins, order kept
writeFileSync('/output/' + file.replace(/\.in$/, '.out'),
  kept.length ? kept.join('\n') + '\n' : '');
```

A `Set` keeps insertion order and drops repeats, so the header (the first row) prints once and every data row keeps its first occurrence in original order. One read, one split, one set, one join.

Entry for the make.fun bounty [CSV Dedupe in One Pass](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).
