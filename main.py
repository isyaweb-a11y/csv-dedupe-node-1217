#!/usr/bin/env python3
"""Fastest CSV Dedupe Sprint in Node: the entry is the program itself.

Writes one short Node program (main.mjs, under the 1000-character
gate) to /output/entry.txt. The program reads the CSV in /input,
keeps the header and the first occurrence of every row in original
order -- a Set does exactly that, since it keeps insertion order and
drops repeats, and the header, being the first row, is printed once
even if it turns up again below -- ignores a single trailing empty
line, and writes every kept line back with a newline. One read, one
split, one Set, one join: no per-row work beyond the set lookup.
"""

import os

PROGRAM = """\
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const file = readdirSync('/input')[0];
const rows = readFileSync('/input/' + file, 'utf8').split('\\n');
if (rows.at(-1) === '') rows.pop(); // one trailing empty line: ignore
const kept = [...new Set(rows)]; // header once, first wins, order kept
writeFileSync('/output/' + file.replace(/\\.in$/, '.out'),
  kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    text = PROGRAM.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
