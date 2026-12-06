# archive - retired card scripts

Nothing here is on the live path. Kept as history, not for reuse.

- `mkbaker_deckle.py` - by-eye rebuild of the H1 card (deckle + rim + grain, all hand-tuned numbers).
  Superseded: H1 is the output of `cardfx/wordCards6.html`, so the card is rendered through that
  pipeline by `cardfx/mkbaker_h1.py` instead. This file drifted 5-6% off H1 on every measurement.
- `match_h1.py` - measured our render against a crop of the sheet. It existed to close a gap that
  turned out not to exist; the sheet is our own output.
- `mkcard_muse.py`, `mkpaper_sheet.py` - earlier paper/card experiments, superseded the same way.

Card output size is 680x435 (the game's 100x64 card viewBox). 680x460 was the old offline package
ratio and is retired - see DECISIONS.md.
