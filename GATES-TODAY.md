OWNS: ui-v2/**, DECISIONS.md, GATES.md

# Gates: 2026-12-06 card style + font (unlazy run)

- [x] G-CARD: the runtime card stays on the saved elemSheetLight style and on one palette
  CHECK: python3 ui-v2/check_card.py
  EXPECT: CARD STYLE OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=7773e112ed611665cf1d761dcf5e9535b8b8cfe544be8c6017c1044baf093e42; exit=0; EXPECT=matched; output-sha256=38c14a74aee9cbc7cde2f727e0d30cdf8fb36edbf227b05ae4d81416581f5c7b; output-bytes=83; shell=/bin/sh; cwd=/downloads/ninocod-v3; path=a531d4f0af40/11 entries

- [x] G-FONT: card word font is H1 (Cormorant Garamond + Noto Naskh Arabic) and follows the word's own script
  CHECK: python3 ui-v2/check_font.py
  EXPECT: FONT OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=184508ce6a84d459f4643433ffcef4b43b9d86eaf2796944735482e31bdc7951; exit=0; EXPECT=matched; output-sha256=0bf5e6973cbd3f2e6cd8454787b58abe107774aa0d4056a69f27a058e4e7a63b; output-bytes=71; shell=/bin/sh; cwd=/downloads/ninocod-v3; path=a531d4f0af40/11 entries

- [x] G-WIRE: the UI chips still drive the real selects/state and there are no JS errors
  CHECK: python3 ui-v2/check_ui.py
  EXPECT: PASS no js errors
  EVIDENCE: automatic-evidence=v1; definition-sha256=3b782921f616c1171840107656b10961bba8ee3d7727b1dd33a383a3887072b0; exit=0; EXPECT=matched; output-sha256=332ebe0f049704c8502dd579987b975ba0f9e8dd80bc879ef8c6caa0edabea09; output-bytes=210; shell=/bin/sh; cwd=/downloads/ninocod-v3; path=a531d4f0af40/11 entries
