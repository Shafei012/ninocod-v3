# ninocod — what is missing vs a full product (honest list)

1. The host tab is the server. If the host closes their tab, the room freezes (guests keep the last state but actions go nowhere). No reconnection; a refresh is a new player.
2. Rooms sync across tabs of the SAME browser only (BroadcastChannel). Real cross-device play needs a server; not built (local-only scope).
3. No duet/co-op mode, no timers, no sudden death (the original has all three in "cnduet").
4. Clue rules enforced: single word + number 1-9. Not enforced: clue must not be a board word or a derivative (original enforces server-side).
5. No spectators UI, no chat, no avatars, no kick, no team balancing.
6. Word lists: 150 words per language, written by us. No other languages, no custom lists, no duplicate-guard across games (a new game may repeat words from the last).
7. No sounds or animations; minimal transitions only.
8. No accessibility pass (keyboard-only play not wired, no ARIA roles on cards).
9. Mobile works (responsive grid, overflow verified) but no dedicated compact layout.
10. Room codes are 4 chars, no password; anyone with the code in the same browser joins.

Verified working (playwright, real clicks): room create/join across 4 tabs, seat claiming with one-player-per-seat, start validation (each team needs spy+ops), full EN game to a completion win, assassin loss in AR, voluntary end-guessing, turn rotation, score counts, sync of every state change to all tabs, EN+AR UI strings, RTL + Cairo font + Arabic words, zero console errors, no horizontal overflow desktop/mobile.

## v3 additions (2026-12-02)
- Reveal artwork is simple inline SVG marks (agent/skull/dot), not full painted agent artwork like the original site. No licensed artwork source found for that style.
- No background music track; only the 15 event SFX (Mixkit).
- Clue count is 1-9 only; the original also offers infinity.
- No timer, no custom word-pack editor, no spectator chat.
- Sounds need one user gesture first (browser autoplay policy); first click unlocks.
