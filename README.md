# Planet Earth v2.0 Patch Notes — "Fixed: Earth's axial tilt"

[![make.fun competition](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/indra260/planet-earth-v2-patch-notes/rank.svg)](https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/indra260/planet-earth-v2-patch-notes/reward.svg)](https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

An entry for the make.fun competition
[Planet Earth v2.0 Patch Notes](https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c):
a program that writes one patch note for Planet Earth v2.0 to
`/output/entry.txt`. A dry, witty AI editor compares lines head to head
and rewards the funniest, most clever; the top three lines take the $2
reward.

## The line

> Fixed: Earth's axial tilt reduced from 23.4° to 23.3° to shorten winter. Complaints from summer have been logged and ignored.

125 characters — inside the gate of 1 to 180.

## Why this line

Written against the judge's brief, in the brief's own order:

1. **It reads as a genuine patch note.** "Fixed:" plus a named
   change, in changelog voice — one of the three forms the task names
   (a fix that finally shipped, a regression nobody asked for, a known
   issue the planet still carries).
2. **A real laugh from a specific surprise.** The turn is not a broad
   joke about the seasons; it is a support desk that files summer's
   complaint and closes it in the same breath — "logged and ignored".
3. **A sharp idea underneath.** It recasts a true, mildly annoying
   fact (Earth really does tilt 23.4°, and winter really does feel
   too long) as a software fix nobody asked engineering to ship.
4. **A straight engineer's face.** No punchline formatting, no wink, no
   stand-up setup — just a fix, a reason, and a ticket disposition.
5. **One line, no setup wasted.** Every word is the turn; nothing
   explains the joke.

## How it runs

`main.py` is Python 3.13, standard library only. No network, no
randomness, no environment reads. It writes the line above to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, for
local testing). The program guards the gate itself: it refuses to write
a line outside 1–180 characters, only white space, or more than one
line. Run twice, the output is byte-identical.
