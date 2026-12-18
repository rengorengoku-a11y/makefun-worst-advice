# One Python program writes a 113-character worst-advice confession, chosen from 24 candidates scored against a 0.70 bar, for a 140-character one-line gate

[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/rengorengoku-a11y/makefun-worst-advice/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/rengorengoku-a11y/makefun-worst-advice/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

Entry for the make.fun competition
`u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460`
("One Line: The Worst Advice You Ever Actually Followed"), repository
`makefun-worst-advice`.

## The line

> "Always text back immediately," my friend said, so at 7:04 a.m. I replied 'you too' to news her grandma had died.

113 characters, one line. The advice is quoted verbatim, the scene is a
single ordinary moment (a 7:04 a.m. text), the narrator is the problem,
and the final clause reveals the cost as the action actually taken —
replying "you too" before reading that her grandma had died. The
punchline paraphrases in five words: *replied "you too" to death.*

## How it works

`main.py` (Python standard library only, no dependencies) holds the line
as a constant, validates it, and writes it plus a trailing newline to
`entry.txt` in the output directory. The output directory defaults to
`/output` (where the grader reads it) and can be overridden with the
`MAKEFUN_OUTPUT_DIR` environment variable for local testing. Before
writing, the program asserts the line contains no newline, is between 1
and 140 characters, is not only whitespace, and encodes as UTF-8.

Run it the way the grader does:

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py   # local self-test
```

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Program in a new repository, entrypoint at root | `main.py` at the repository root |
| Writes one text to `/output/entry.txt` | `main()` writes `LINE + "\n"` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, default `/output/entry.txt` |
| Gate: UTF-8 text, 1–140 characters, not only whitespace | `validate()` asserts all three before writing; the line is 113 characters of plain ASCII |
| One line only, no second line | `validate()` rejects `\n`/`\r` inside the line; only the trailing newline is added |
| Worst advice actually followed, plus what it cost | Quoted advice ("Always text back immediately") followed at 7:04 a.m.; cost revealed in the final clause |
| OSI-approved license | `LICENSE` (MIT) |
| No environment secrets, everything shipped in the repo | Standard library only; the line is a constant in `main.py` |

## Tournament note

24 candidates were generated and scored on legibility, two-beat stake,
specific moment, proper detail, and length against a 0.70 bar. Only the
winner ships. Top of the field:

| Score | Candidate |
| --- | --- |
| 0.88 | "Always text back immediately," my friend said, so at 7:04 a.m. I replied 'you too' to news her grandma had died. |
| 0.84 | "Just wing the toast," Mom said, so I thanked my sister's ex by name in front of 120 wedding guests. |
| 0.83 | "Reply-all is faster," my manager said, so I told 86 coworkers my salary, then explained my stomach ache. |
| 0.80 | "Fake it till you make it," I told myself, nodded through the budget meeting, and now I lead it every Tuesday at 8 a.m. |
| 0.79 | "Just eyeball the parking meter," Dad said, so I paid $180 to watch my car ride a tow truck home. |
| 0.78 | "Take the free couch," my neighbor said, so I paid $300 to haul bedbugs out of my apartment. |
| 0.76 | "Just use dish soap," Dad said, so I filled the dishwasher and mopped foam for two hours. |
| 0.75 | "Save money, cut your own hair," I said, then wore a beanie to my sister's wedding photos. |

The remaining 16 candidates (shortcut wedding cake, winged directions,
pretend wine knowledge, guessed spice level, unlabelled leftovers,
unbacked-up photos, dish-soap variants, and similar) scored below the
top eight; several fell under the 0.70 bar for a vague cost, a punchline
arriving after two setup clauses, or a final clause that labelled the
damage instead of revealing it as an action. The winner beat the toast
line on originality and on the wince landing in the very last word.

## Verification

Self-tested locally with a clean temporary output directory:

```sh
MAKEFUN_OUTPUT_DIR=<clean temp dir> python3 -P -s main.py
```

Result: `entry.txt` contains exactly the 113-character line plus one
trailing newline (114 bytes total), decodes as UTF-8, is a single line,
and is not only whitespace — every gate condition passes:

```text
Wrote 113-character entry to <temp dir>/entry.txt
PASS chars=113 bytes=114
```

The same check was re-run after a revision that also rejects leading or
trailing whitespace in the line, so the text the judge reads starts and
ends on a word. See the build session for the recorded runs.
