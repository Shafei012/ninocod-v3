import fs from "fs";
import vm from "vm";
const D = "/downloads/ninocod-v3";
const html = fs.readFileSync(D + "/index.html", "utf8");
const js = fs.readFileSync(D + "/game.js", "utf8");
const css = fs.readFileSync(D + "/style.css", "utf8");
const words = fs.readFileSync(D + "/words.js", "utf8");
const need = [
  [html, 'id="board"'], [html, 'id="lobby"'], [html, 'id="winner-overlay"'], [html, 'id="clue-word"'],
  [html, 'id="seat-red-spy"'], [html, 'id="seat-blue-ops"'], [html, 'id="end-guess-btn"'], [html, 'id="new-game-btn"'],
  [html, 'id="pack-select"'], [html, 'id="sound-btn"'], [html, 'id="timer-select"'], [html, 'id="timer-pill"'],
  [html, 'id="custom-words"'], [html, 'id="copy-log"'], [html, 'id="confirm-hint"'], [html, 'id="log"'],
  [js, 'BroadcastChannel'], [js, 'clue'], [js, 'assassin'], [js, 'guessesLeft'],
  [js, 'count+1'], [js, 'activeRole'], [js, 'remaining'], [js, 'dir = state.lang'],
  [js, 'SFX_EVENTS'], [js, 'sfxTransition'], [js, 'avatarFor'], [js, 'symbolFace'], [js, 'wordSetFor'],
  [js, 'hostTick'], [js, 'pickCard'], [js, 'saveSeat'], [js, 'readSeat'], [js, 'parseCustomWords'],
  [css, '.board'], [css, 'grid-template-columns:repeat(5,1fr)'], [css, 'html[lang="ar"]'], [css, '.symframe'], [css, '.ava'],
  [css, '.timer-pill'], [css, '.card.pending'],
  [words, 'PACKS'], [words, 'classic'], [words, 'field'], [words, 'night'],
];
const missing = need.filter(([src, s]) => !src.includes(s));
if (missing.length) { console.log("missing:", missing.map(m => m[1]).join(", ")); process.exit(1); }

// load the packs for real and check sizes / duplicates
const ctx = {};
vm.createContext(ctx);
vm.runInContext(words + ";globalThis.__PACKS=PACKS;", ctx);
const P = ctx.__PACKS;
const langs = Object.keys(P);
if (langs.length < 4) { console.log("expected at least 4 languages, found", langs.length); process.exit(1); }
for (const lang of langs) {
  const packs = P[lang];
  const names = Object.keys(packs);
  if (!names.length) { console.log("no packs for", lang); process.exit(1); }
  const seen = new Set();
  for (const name of names) {
    const list = packs[name];
    if (list.length < 100) { console.log("pack too small:", lang, name, list.length); process.exit(1); }
    for (const w of list) {
      const k = String(w).toLowerCase().trim();
      if (seen.has(k)) { console.log("duplicate word across packs:", lang, k); process.exit(1); }
      seen.add(k);
    }
  }
  console.log(`packs ${lang}: ` + names.map(n => `${n}=${packs[n].length}`).join(" "));
}
for (const lang of ["en", "ar"]) {
  if (Object.keys(P[lang]).length < 2) { console.log("expected at least two packs for", lang); process.exit(1); }
}

// sfx + avatar assets on disk
const sfxNeed = ["deal", "click", "click2", "select", "notification", "dealCard", "nextRound", "sendClue", "revealCard", "wrongGuess", "assasin", "win", "goodGuess", "error", "loss"];
for (const f of sfxNeed) { if (!fs.existsSync(`${D}/sfx/${f}.mp3`)) { console.log("missing sfx:", f); process.exit(1); } }
for (const a of ["badr", "omar", "rania", "salma"]) { if (!fs.existsSync(`${D}/avatars/${a}.png`)) { console.log("missing avatar:", a); process.exit(1); } }

// no copied assets/names
const banned = ["codenames", "Codenames", "CODENAMES", "czechgames", "CGE"];
for (const [name, src] of [["html", html], ["js", js], ["css", css], ["words", words]]) {
  for (const b of banned) { if (src.includes(b)) { console.log(`banned term "${b}" in ${name}`); process.exit(1); } }
}
console.log("content verification passed");
