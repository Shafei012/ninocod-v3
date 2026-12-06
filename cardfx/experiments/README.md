# cardfx/experiments

Parked looks. Kept because he asked that style experiments stay in the repo and are never deleted.
Nothing here is read by the game, by `ui-v2/`, or by the shipped `cardfx/mk*.py` pipeline.

| folder | what | made | used by |
| --- | --- | --- | --- |
| `neutral-seam-alts/` | Five ways to separate the neutral card's field from its frame without printing a black line: `alt-a` inner shadow, `alt-b` tone tilt, `alt-c` pressed crease, `alt-d` deckled edge, `alt-e` five-rule mix. `card-neutral-line.png` is the printed-line option he turned down. `mkneutral_alts.py` builds them. | 2026-12-06 08:09-08:12 | Nothing. Option `c` is the look that shipped (CHANGELOG-DESIGN-HISTORY.md: the shipped neutral card is pixel-identical to `alt-c`). |
| `neutral-card-variants/` | Four neutral card looks cut from his own sheet: `a` old paper, `a2` old paper lighter, `b` inverted frame, `c` clean, `d` inner rule. `mkvariant_neutral.py` builds them. | 2026-12-06 07:46 | Nothing. The shipped neutral card is `cardfx/assets/card-neutral.png`, written by `mkneutral_plain.py`. |

The PNGs here are the record of the run he saw. Re-running either script today gives slightly different
pixels: they import the shared `cardfx/mkcolours_from_red.py` and `cardfx/mkneutral_plain.py` pipeline, and
that pipeline changed after these were made (row-4 frame, crease, retouch). The scripts are kept as the recipe.

Both scripts run from inside their own folder and write their PNGs next to themselves:

    cd cardfx/experiments/neutral-seam-alts && python3 mkneutral_alts.py
    cd cardfx/experiments/neutral-card-variants && python3 mkvariant_neutral.py
