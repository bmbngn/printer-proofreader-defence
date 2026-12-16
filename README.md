# I jammed on page 12: the boss is Bryan, not Brian — nine times

[![make.fun · u-gentle-badger-68-the-printer-s-defence-f464cb25](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/bmbngn/printer-proofreader-defence/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/bmbngn/printer-proofreader-defence/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

A single-file Python program (`main.py`, standard library only) that writes
one line — the office printer's own first-person excuse after jamming five
minutes before the deadline — to `/output/entry.txt`. The printer is not
broken, jealous or hungry: it proofread the report, found the boss's name
misspelled nine times, and stopped on page 12 as an act of editorial mercy,
offering to pretend it was mechanical in exchange for toner. Candidate
lines and the rejected stock angles are judged in the `main.py` docstring.
The program validates the gate (UTF-8, one line, 1–200 characters; entry is
162) before writing and is deterministic.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```
