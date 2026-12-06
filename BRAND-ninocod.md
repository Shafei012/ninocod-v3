# ninocod — Visual identity (v1, 2026-12-02)

One file for the whole look: colors, type, logo, usage and contrast.
Built with the unslop method (direction below); contrast ratios measured, not guessed.
Applied to the code as CSS custom properties in style.css — no hex outside this system.

## Direction (unslop)

- Product: a local two-team word-guessing party game, EN/AR, played across browser tabs.
- Character: playful, warm, card-table.
- World: the physical board game — cream card stock, inked word strips, team-colored agent tiles, a dim back-room mood.
- Moments: the 5x5 board and the page tint of the active team. Everything else stays quiet.
- Signature: slightly rotated cream cards with a white word strip, like cards dealt on a table.

## Colors

### Neutrals (dark, ink-tinted)
| Token | Hex | Use |
| --- | --- | --- |
| `--bg` | #0d1526 | page background (idle state) |
| `--bg-raise` | #16203a | overlay cards |
| `--bar` | #2b2620 | panels, clue bar (warm dark wood) |
| `--line` | #2a3350 | neutral border |
| `--hairline` | rgba(255,255,255,.14) | borders on dark |
| `--ink` | #f5f1e6 | primary text |
| `--ink-dim` | #aab3c8 | secondary text, log |

### Team colors
| Token | Hex | Use |
| --- | --- | --- |
| `--red` | #d94a30 | red fills (cards, score tile) — large surfaces only |
| `--red-text` | #c23a22 | red behind white text (5.35:1) |
| `--red-grad-a` | #c0402a | page tint top, red turn |
| `--red-grad-b` | #7c1f10 | page tint bottom, red turn |
| `--red-on-dark` | #ff8a76 | red text on dark surfaces (7.03:1) |
| `--blue` | #2f9be0 | blue fills — large surfaces only |
| `--blue-text` | #1f7cc2 | blue behind white text (4.45:1) |
| `--blue-grad-a` | #1f6fae | page tint top, blue turn |
| `--blue-grad-b` | #0d3f6e | page tint bottom, blue turn |
| `--blue-on-dark` | #8ac4ff | blue text on dark surfaces (8.77:1) |

### Card states
| Token | Hex | Use |
| --- | --- | --- |
| `--cream` | #f2e2c4 | card face, neutral card |
| `--cream-line` | #ddc9a3 | card border |
| `--strip` | #ffffff | word strip |
| `--word-ink` | #191919 | word text |
| `--assassin` | #3c4048 | assassin card |
| `--assassin-line` | #20232a | assassin border |

### Accent and brand
| Token | Hex | Use |
| --- | --- | --- |
| `--accent` | #41b25f | primary action fill — always with dark text #0c2f18 (5.4:1) |
| `--accent-ink` | #0c2f18 | text on accent |
| `--gold` | #e8b23a | brand mark and small highlights only (9.42:1 on bg) |

## Contrast (measured, WCAG 2.1)

Passes AA normal text (>= 4.5): ink/bg 16.15, ink-dim/bg 8.67, word ink/strip 17.58, word ink/cream 13.77, white/assassin 10.4, ink/bar 13.28, gold/bg 9.42, white/red-text 5.35, white/red-grad-a 5.24, white/blue-grad-a 5.33, accent-ink/accent 5.40, red-on-dark 7.03, blue-on-dark 8.77.

Large text only (>= 3:1, so 18px+ or 14px+ bold): white on --red (4.22), white on --blue (3.05). Rule: white text sits on raw --red/--blue fills only when it is a big score numeral or the uppercase banner. For anything smaller use --red-text/--blue-text fills or --*-on-dark text.

Never: white body text on --accent (2.71) or on --blue (3.05).

## Type

| Role | Family | Weight | Notes |
| --- | --- | --- | --- |
| Display, scores, word strips | Barlow Condensed | 800 | Latin caps; never below 13px |
| UI text | Inter | 400/600 | sizes 13-16 |
| Arabic (all roles) | Cairo | 400-900 | replaces both; letter-spacing always 0; no uppercase transform |

Rules: one display family, one UI family, one Arabic family. Arabic body 15-17px, line-height 1.6-1.8. No italic anywhere (Arabic has none). Letter-spacing 0 under 16px; display tracking .04-.06em Latin only.

## Logo

`nino` in --ink + `cod` in --gold, Barlow Condensed 800, lowercase, tracking .06em (0 in Arabic mode). No icon, no gradient, no glow. Minimum size 24px. On team-tinted pages the gold stays; on light cream it becomes --word-ink.

## Usage rules

- One accent: green means "the one action on this screen" (start, give clue). Gold is the brand mark and the active-seat outline only.
- Team color is information, not decoration: page tint = whose turn, card fill = card identity, score tile = team. No third use.
- Spacing on the 4px grid: 4, 8, 12, 16, 20, 24, 32, 40.
- Radius: inputs and buttons 10, cards 14, panels 16, chips (tags) full pill.
- Motion: one curve cubic-bezier(.22,1,.36,1); hover = lift 2px, press = scale .98, reveal = 400ms flip.
- No gradients except the single-hue team page tint. No glows, no emojis as UI icons, no striped overlays.

## Assets and licenses

- Avatars: avatars/*.png (badr, omar, rania, salma, captain-red, captain-blue), generated from DiceBear "personas", license MIT AND CC-BY-4.0 (credit: DiceBear by Draftbit). Keep the credit line in the repo README.
- SFX: sfx/*.mp3 from Mixkit, Mixkit Stock SFX Free License (free for commercial use, video games allowed, no attribution required, no resale as stock). Verified at mixkit.co/license/modal/sfxFree/ on 2026-12-02.
- Fonts: Barlow Condensed (OFL, Jeremy Tribby), Inter (OFL, Rasmus Andersson), Cairo (OFL, Khaled Hosny). All SIL Open Font License, local files in fonts/.
- Everything else (code, word lists, SVG marks) is original to this project.
