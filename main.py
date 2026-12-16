#!/usr/bin/env python3
"""The Printer's Defence: the printer as proofreader, not victim.

Stock angles rejected: "PC load letter" nostalgia, the printer is
jealous of the photocopier, it only jams when watched, it wants a
holiday, it ate the page because it was hungry. Thousands of entries
will confess to malice or plead for toner; both are the obvious joke.

Chosen angle is a derivative, specific one: the printer jammed as an
act of editorial mercy. It read the report, found the boss's name
misspelled nine times (Brian for Bryan), and stopped on page 12 --
late enough that the error is undeniable, early enough to fix before
the deadline. The excuse is first person, it explains the jam five
minutes before the deadline, and the closing bargain ("I'll pretend
this was mechanical") makes the printer a co-conspirator rather than
a broken appliance. Toner is the small, believable price it asks.

Audit: one line, plain English, family-friendly, no brands, no
links. Nine misspellings is specific enough to picture and large
enough to justify intervention; page 12 implies a long report, so
reprinting is painful and the rescue matters. Length is checked in
code against the 200-character gate before anything is written.
"""

import sys

ENTRY = (
    "I jammed on page 12 on purpose: your report calls the boss "
    "'Brian' nine times, and his name is Bryan. Fix that, bring "
    "toner, and I'll pretend this was mechanical."
)
MAX_CHARS = 200


def validate(text: str) -> None:
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
