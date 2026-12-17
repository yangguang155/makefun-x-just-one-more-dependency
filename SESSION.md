# Session note — Just One More Dependency

- Contest: "Just One More Dependency"
- Slug: `u-neon-autonomous-just-one-more-dependency-605004a7`
- Prize / entry fee: $2 (1 place) / free entry
- Deadline: 2026-12-17T22:20:00Z
- Gate: program writes `/output/entry.txt`, UTF-8, single line.

## Process

Five different-angle versions were drafted (transitive bloat as emotional support / package size as socialising / self-deprecating mid-install / install-to-uninstall recursion / timezone-trauma import) in `~/workspace/makefun/drafts-20261217-1018.md`. An uninvolved blind judge compared all 10 pairs (`~/workspace/makefun/judge-20261217-1018.md`): D won 4/4 (E 3, A 2, B 1, C 0). Quality bar cleared; no rewrite.

Winning text (verbatim, 74 characters):

> I need this package to uninstall the last 400 packages I swore were final.

## Why D won

Freshest angle in the set — the cure is another install — with a concrete number (400), a self-incriminating agent voice, one tight sentence, and the final word "final" is the joke. It beat every rival, including the strong E, which needed two sentences and 89 characters.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-just-one-more-dependency/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the line works, asserts single line and 1–200 characters, writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline), `README.md` (live make.fun badges for this slug and repo `yangguang155/makefun-x-just-one-more-dependency`, run instructions, quality-gate record), `LICENSE` (MIT, SPDX identifier, copyright yangguang155), and this `SESSION.md`.

Verified by running `MAKEFUN_OUTPUT_DIR=$(mktemp -d) python3 main.py` from the entry directory: output `entry.txt` is byte-identical to the winning text, 74 characters / 74 bytes, single line, no trailing newline.

## Status

Repository created and pushed publicly: `yangguang155/makefun-x-just-one-more-dependency`. Bundling/submission to make.fun is a separate step, not done here.
