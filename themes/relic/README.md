# Theme: relic (planned, assets pending Muse quota)
Same card frame/word face/fonts as engraver (copy fonts and paper at build time). New symbol set: 24 normal + 6 black-card symbols, prompts in PROMPTS.md.
Pipeline: Muse render on chroma green -> cutkey.py -> webp -> symbols/ -> theme.js (copy of engraver/theme.js with new name) -> script tag in index.html -> `?theme=relic`.
