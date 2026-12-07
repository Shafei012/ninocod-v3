/* ninocod, original local implementation. No code or assets from any existing game. */
(function(){
"use strict";

const STR = {
  en: {
    tagline:"a word-guessing team game",
    nickname:"nickname", create:"create room", join:"join", code_ph:"room code",
    lang:"language", lobby:"lobby", pick_seat:"pick your seat", red:"red", blue:"blue",
    spy:"spymaster", ops:"operative", seat_empty:"empty seat", start:"start game", waiting_host:"waiting for the host to start…",
    your_turn_spy:"your spymaster turn, give a clue", your_turn_ops:"your turn, guess up to",
    waiting_spy:"waiting for {team} spymaster…", waiting_ops:"{team} operatives are guessing…",
    clue_word:"clue word", give_clue:"give clue", clue_live:"clue", guesses_left:"guesses left",
    end_guessing:"end guessing", remaining:"remaining", leave:"leave",
    wins:"wins!", assassin_loss:"hit the assassin", finished:"found all their words",
    new_game:"new game", log_start:"game started, {team} starts",
    log_clue:"{team} clue: {word} × {count}", log_own:"{word}, {team} word, keep going",
    log_opp:"{word}, opponent's word, turn passes", log_neutral:"{word}, neutral, turn passes",
    log_assassin:"{word}, the assassin! game over", log_end:"{team} ended guessing",
    players:"players", host_badge:"host", err_clue:"enter a one-word clue and a number",
    err_seat:"pick a team and a role first", err_name:"enter a nickname", err_code:"enter the room code",
    need_players:"each team needs a spymaster and an operative", room:"room", spectate:"spectator",
    pack_classic:"classic", pack_field:"field mix", pack_all:"all packs", sound:"sound",
    log_hostmig:"the host left, a new host took over",
    timer:"timer", timer_note:"spymaster / operative seconds", timer_off:"off",
    pack_night:"night mix", pack_custom:"custom words", custom_ph:"paste your own words, separated by commas",
    gamelog:"game log", copy:"copy", copied:"log copied",
    confirm_hint:"tap the card again to confirm", err_custom:"add at least 25 words for a custom pack",
    log_timeout:"time up for {team}, turn passes", log_rejoin:"{name} reconnected",
    reconnected:"back in the room",
    ready:"ready", not_ready:"not ready", offline:"offline", ready_btn:"i am ready", unready_btn:"cancel ready",
    log_dc:"{name} lost connection", host_left:"the host left, the room is closed",
    err_room_full:"the room is full (8 players)", err_code_taken:"that code is taken, try again",
    err_net:"network problem, try again", err_room_notfound:"no room with that code", invite:"invite link", copied_link:"invite link copied",
    wait_ready:"every seated player has to be ready", link_hint:"send this link to your players"
  },
  ar: {
    tagline:"لعبة فرق لتخمين الكلمات",
    nickname:"اسم اللاعب", create:"أنشئ غرفة", join:"ادخل", code_ph:"رمز الغرفة",
    lang:"اللغة", lobby:"غرفة الانتظار", pick_seat:"اختر مقعدك", red:"الأحمر", blue:"الأزرق",
    spy:"قائد الفريق", ops:"المخمِّن", seat_empty:"مقعد فاضي", start:"ابدأ اللعبة", waiting_host:"بانتظار بدء المضيف…",
    your_turn_spy:"دورك: أعطِ تلميحًا", your_turn_ops:"دورك، خمّن حتى",
    waiting_spy:"بانتظار قائد الفريق {team}…", waiting_ops:"مخمّنو الفريق {team} يلعبون…",
    clue_word:"كلمة التلميح", give_clue:"أعطِ تلميحًا", clue_live:"التلميح", guesses_left:"المحاولات المتبقية",
    end_guessing:"إنهاء التخمين", remaining:"المتبقي", leave:"خروج",
    wins:"فاز!", assassin_loss:"أصابوا القاتل", finished:"وجدوا كل كلماتهم",
    new_game:"لعبة جديدة", log_start:"بدأت اللعبة، الفريق {team} يبدأ",
    log_clue:"تلميح الفريق {team}: {word} × {count}", log_own:"{word}: كلمة {team}، واصلوا",
    log_opp:"{word}: كلمة الخصم، انتقل الدور", log_neutral:"{word}: محايدة، انتقل الدور",
    log_assassin:"{word}: القاتل! انتهت اللعبة", log_end:"أوقف الفريق {team} التخمين",
    players:"اللاعبون", host_badge:"المضيف", err_clue:"اكتب كلمة واحدة ورقمًا",
    err_seat:"اختر فريقًا ودورًا أولًا", err_name:"اكتب اسمًا للاعب", err_code:"اكتب رمز الغرفة",
    need_players:"يحتاج كل فريق إلى قائد ومخمِّن", room:"غرفة", spectate:"مشاهد",
    pack_classic:"كلاسيكي", pack_field:"ميدان", pack_all:"كل المجموعات", sound:"الصوت",
    log_hostmig:"خرج المضيف، وتولى مضيف جديد",
    timer:"المؤقّت", timer_note:"ثواني قائد الفريق / المخمِّن", timer_off:"بلا وقت",
    pack_night:"ليل", pack_custom:"كلمات مخصصة", custom_ph:"الصق كلمات مخصصة مفصولة بفواصل",
    gamelog:"سجل اللعب", copy:"نسخ", copied:"تم النسخ",
    confirm_hint:"اضغط البطاقة مرة أخرى للتأكيد", err_custom:"يلزم 25 كلمة على الأقل للميدان",
    log_timeout:"انتهى وقت الفريق {team}، وانتقل الدور", log_rejoin:"{name} عاد",
    reconnected:"عدتَ إلى الغرفة",
    ready:"جاهز", not_ready:"مش جاهز", offline:"غير متصل", ready_btn:"أنا جاهز", unready_btn:"إلغاء الجاهزية",
    log_dc:"{name} فقد الاتصال", host_left:"المضيف خرج، والغرفة اتقفلت",
    err_room_full:"الغرفة كاملة (8 لاعبين)", err_code_taken:"الكود محجوز، جرّب تاني",
    err_net:"مشكلة في الشبكة، جرّب تاني", err_room_notfound:"مفيش غرفة بالكود ده", invite:"لينك الدعوة", copied_link:"تم نسخ لينك الدعوة",
    wait_ready:"لازم كل لاعب على مقعد يكون جاهز", link_hint:"ابعت اللينك ده للاعبين"
  }
};

const $ = s => document.querySelector(s);
// per-tab persistent id: survives a refresh of this tab, unique per tab
let playerId = sessionStorage.getItem("ninocod-tab-id");
if(!playerId){ playerId = rndStr(8); sessionStorage.setItem("ninocod-tab-id", playerId); }
let chan = null, isHost = false, state = null, myName = "";
/* online rooms: netMode "local" is the original one-browser bus, "p2p" is PeerJS around the host */
let netMode = "local", hostTokens = {}, hostJoinTokens = {}, hostSkew = 0, skewSamples = [];
const MAX_PLAYERS = 8;
function tokenKey(code){ return "ninocod-token-"+code; }
function loadToken(code){ try{ return localStorage.getItem(tokenKey(code))||null; }catch(e){ return null; } }
function saveToken(code,tk){ try{ if(tk) localStorage.setItem(tokenKey(code),tk); }catch(e){} }

const UI_LANG = "ar"; // ui-v2: chrome is Arabic (RTL); the language chips pick the word list only
function t(key, vars){
  const lang = UI_LANG;
  let s = (STR[lang] && STR[lang][key]) || STR.en[key] || key;
  if (vars) for (const k in vars) s = s.replace("{"+k+"}", vars[k]);
  return s;
}
function teamName(team){ return t(team); }

/* a random id from the platform CSPRNG: player ids and reconnection tokens are not guessable */
function rndStr(n){
  const c="abcdefghijklmnopqrstuvwxyz0123456789", buf=new Uint8Array(n);
  if(window.crypto && crypto.getRandomValues) crypto.getRandomValues(buf);
  else for(let i=0;i<n;i++) buf[i]=Math.floor(Math.random()*256);
  let s=""; for(let i=0;i<n;i++) s+=c[buf[i]%36];
  return s;
}
function shuffle(a){ for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }

function makeGame(lang, pack, prevStyle, customWords){
  const pool = wordSetFor(lang, pack || "classic", customWords);
  const startTeam = Math.random()<0.5 ? "red" : "blue";
  const other = startTeam==="red" ? "blue" : "red";
  const colors = shuffle([
    ...Array(9).fill(startTeam), ...Array(8).fill(other),
    ...Array(7).fill("neutral"), "assassin"
  ]);
  const style = (prevStyle===undefined) ? Math.floor(Math.random()*STYLE_COUNT) : ((prevStyle + 1 + Math.floor(Math.random()*(STYLE_COUNT-1))) % STYLE_COUNT);
  /* every card's symbol is fixed for the whole round and chosen by the card's colour:
     the assassin card from the six black-card symbols, the neutral cards from the six quiet
     things, and the red/blue cards from the shared 24 tool/object symbols. Fresh shuffle
     each game, no repeat inside a colour while that colour's set lasts. */
  const icons=Array(25).fill(null);
  const aSet=shuffle(ASSASSIN_SYMS.slice()), nSet=shuffle(NEUTRAL_SYMS.slice()), tSet=shuffle(INK_ICONS.slice());
  let ai=0, ni=0, ti=0;
  colors.forEach((c,i)=>{
    if(c==="assassin") icons[i]=["r", aSet[ai++ % aSet.length]];
    else if(c==="neutral") icons[i]=["r", nSet[ni++ % nSet.length]];
    else icons[i]=["r", tSet[ti++ % tSet.length]];
  });
  return { style, pool:makePool(style), icons, words:pool, colors, revealed:Array(25).fill(false),
    startTeam, activeTeam:startTeam, activeRole:"spy",
    clue:null, guessesLeft:0, canEndGuessing:false, winner:null, winReason:null, deadline:null };
}

function newState(code, lang, pack){
  return { code, lang, pack:pack||"classic", phase:"lobby", players:{},
    timer:{on:false, spy:180, ops:90}, customWords:[],
    ...makeGame(lang, pack), log:[] };
}

function remaining(s, team){ return s.colors.filter((c,i)=>c===team && !s.revealed[i]).length; }

function pushLog(s, msg, who){ s.log.unshift({t:Date.now(), m:msg, w:who||null}); if(s.log.length>80) s.log.pop(); }

/* ---------- sound (Mixkit SFX, one mp3 per event) ---------- */
const SFX_EVENTS = ["deal","click","click2","select","notification","dealCard","nextRound","sendClue","revealCard","wrongGuess","assasin","win-red","win-blue","goodGuess","error","loss",
                    "lobby","timer","leave","copy","back"];
const sfx = {};
let soundOn = localStorage.getItem("ninocod-sound") !== "off";
function play(name){
  if(!soundOn || !SFX_EVENTS.includes(name)) return;
  try{
    let a = sfx[name];
    if(!a){ a = new Audio("sfx/"+name+".mp3"); a.preload = "auto"; sfx[name] = a; }
    a.currentTime = 0;
    a.play().catch(()=>{});
  }catch(e){}
}
const ICON_SOUND_ON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z" fill="currentColor" stroke="none"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.4 5.6a9 9 0 0 1 0 12.8"/></svg>';
const ICON_SOUND_OFF = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z" fill="currentColor" stroke="none"/><line x1="16" y1="9" x2="22" y2="15"/><line x1="22" y1="9" x2="16" y2="15"/></svg>';
function renderSoundBtn(){ $("#sound-btn").innerHTML = soundOn ? ICON_SOUND_ON : ICON_SOUND_OFF; }

/* Compare old and new state and play the matching event sounds. */
function sfxTransition(oldS, s){
  if(!s) return;
  if(!oldS){ play(s.phase==="game" ? "deal" : "lobby"); return; }
  if(oldS.phase==="lobby" && s.phase==="game"){ play("deal"); return; }
  if(oldS.phase==="gameover" && s.phase==="game"){ play("dealCard"); return; }
  if(oldS.phase!=="lobby" && s.phase==="lobby"){ play("lobby"); return; }
  if(s.phase==="lobby"){
    const n=Object.keys(s.players).length, o=Object.keys(oldS.players||{}).length;
    if(n>o) play("notification");
    else if(n<o) play("leave");
    return;
  }
  if(!oldS.clue && s.clue) play("sendClue");
  const guesser = oldS.activeTeam;
  for(let i=0;i<25;i++){
    if(!oldS.revealed[i] && s.revealed[i]){
      const c = s.colors[i];
      if(c==="assassin") play("assasin");
      else if(c==="neutral") play("revealCard");
      else if(c===guesser) play("goodGuess");
      else play("wrongGuess");
    }
  }
  if(oldS.phase==="game" && s.phase==="gameover"){
    /* the herald calls the winner; when the black card is hit the winner is the other side, so the
       same s.winner the overlay shows is the one the voice names */
    play(s.winner==="red" ? "win-red" : "win-blue");
    return;
  }
  if(oldS.activeTeam!==s.activeTeam && s.phase==="game") play("nextRound");
}

/* ---------- avatars: engraved symbol medallions (the cartoon avatars were removed 2026-12-06) ---------- */
/* engraved symbol medallions (avatar direction C): stable per player, ring tinted by team */
const MEDAL_SYMBOLS=["compass","key","book","hourglass","raven","locket","feather","candle","map","scroll","inkwell","pen","gem","coin","envelope","dividers","magnifier","spyglass","watch","satchel","bottle","box","glasses","lighter"];
/* 2026-12-06 (his decision): the medallion is the player's own choice, not their join order, and it stays
   with them after they leave and come back (kept in localStorage and carried on the join message). */
const SYM_KEY = "ninocod-sym";
function mySymChoice(){
  const v = parseInt(localStorage.getItem(SYM_KEY), 10);
  return (v >= 0 && v < MEDAL_SYMBOLS.length) ? v : null;
}
function symOf(id){
  const p = state && state.players && state.players[id];
  if(p && typeof p.sym === "number" && p.sym >= 0 && p.sym < MEDAL_SYMBOLS.length) return p.sym;
  const mine = mySymChoice();
  if(id === playerId && mine !== null) return mine;
  let h = 0; const n = (p && p.name) || id || "";
  for(let i=0;i<n.length;i++) h = (h*31 + n.charCodeAt(i)) >>> 0;
  return h % MEDAL_SYMBOLS.length;
}
function medalIndexFor(id){ return symOf(id); }
function medalHtml(id, team, cls){
  const sym = MEDAL_SYMBOLS[medalIndexFor(id)];
  return `<span class="medal ${team?("t-"+team):"t-none"} ${cls||""}"><img src="themes/engraver/symbols/${sym}.webp" alt=""></span>`;
}

/* ---------- reveal icons (own inline SVG artwork) ---------- */
/* original line-art icons: four hand-written SVG sets, one per match style */
const ART_SETS=[
 ['<circle cx="15" cy="16" r="7"/><circle cx="15" cy="16" r="2.6"/><path d="M20 21l18 18M31 32l4-4M36 37l4-4"/>',
  '<circle cx="24" cy="24" r="15"/><circle cx="24" cy="24" r="11" class="d"/><path d="M24 12l4 12-4 12-4-12z"/><circle cx="24" cy="24" r="1.6"/>',
  '<path d="M10 40C18 32 26 22 40 8c-1 12-8 22-18 26-3 1-6 3-8 6"/><path class="d" d="M14 36l14-14M20 31l8 2M24 26l8 1M28 21l7 0"/>',
  '<path d="M14 6h20M14 42h20M16 6c0 10 6 12 8 18-2 6-8 8-8 18M32 6c0 10-6 12-8 18 2 6 8 8 8 18"/><path class="d" d="M19 38h10M21 32h6"/>',
  '<path d="M17 42h14M20 42V22h8v20M24 22v-5"/><path d="M24 6c4 4 4 8 0 11-4-3-4-7 0-11z"/><path d="M16 22h16"/>',
  '<path d="M8 28l24-12 4 8L12 36z"/><path d="M32 16l8-4 4 8-8 4"/><path d="M8 28l-4 5 8 3"/><path class="d" d="M20 22l4 8M26 19l4 8"/><path d="M18 34l-3 8M24 31l5 11"/>',
  '<path d="M8 10h14c2 0 2 2 2 4v26c0-3-2-4-4-4H8z"/><path d="M40 10H26c-2 0-2 2-2 4v26c0-3 2-4 4-4h12z"/><path class="d" d="M12 16h8M12 21h8M30 16h6M30 21h6"/>',
  '<circle cx="24" cy="27" r="14"/><circle cx="24" cy="27" r="10" class="d"/><path d="M24 20v7l5 3"/><path d="M21 8h6v4h-6z"/>',
  '<path d="M20 8h8v6c4 3 8 7 8 14 0 8-5 12-12 12S12 36 12 28c0-7 4-11 8-14z"/><path d="M19 8h10M16 28h16"/><path class="d" d="M22 34l4-8"/>',
  '<circle cx="14" cy="28" r="8"/><circle cx="34" cy="28" r="8"/><path d="M22 27c1-2 3-2 4 0M6 28L4 20M42 28l2-8"/>',
  '<path d="M6 14h36v24H6z"/><path d="M6 14l18 14 18-14"/><circle cx="24" cy="32" r="3.5" class="d"/>',
  '<path d="M14 22h20v16c0 2-2 4-4 4H18c-2 0-4-2-4-4z"/><path d="M18 22v-4h12v4"/><path d="M30 18c4-4 8-8 12-12-6 0-10 4-12 12z"/><path class="d" d="M18 30h12"/>'],
 ['<circle cx="24" cy="9" r="3.5"/><path d="M24 12.5V40M16 20h16M10 30c1 7 7 11 14 11s13-4 14-11M10 30l-3 3M38 30l3 3"/>',
  '<circle cx="24" cy="24" r="8"/><circle cx="24" cy="24" r="14"/><path d="M24 6v10M24 32v10M6 24h10M32 24h10M11 11l7 7M30 30l7 7M37 11l-7 7M18 30l-7 7"/>',
  '<path d="M24 40C12 40 6 30 8 20c2-8 8-12 16-12s14 4 16 12c2 10-4 20-16 20z"/><path class="d" d="M24 40V10M24 40L14 12M24 40L34 12M24 40L9 22M24 40L39 22"/>',
  '<path d="M19 42l3-26h4l3 26z"/><path d="M20 16h8l-1-5h-6zM22 11V8h4v3"/><path class="d" d="M20 26h8M19.5 34h9M8 12l8 3M40 12l-8 3"/><path d="M12 42h24"/>',
  '<path d="M6 24c6-10 16-12 24-6l10-6v24l-10-6c-8 6-18 4-24-6z"/><circle cx="14" cy="22" r="1.5"/><path class="d" d="M22 18c2 4 2 8 0 12M27 18c2 4 2 8 0 12"/>',
  '<path d="M6 32h36l-6 8H12z"/><path d="M24 8v24M24 10l12 16H24M24 14L14 28h10"/><path class="d" d="M10 44c4-2 6 2 10 0s6 2 10 0 6 2 10 0"/>',
  '<path d="M4 30c4-8 10-8 14 0s10 8 14 0 8-6 12 0"/><path d="M4 38c4-6 10-6 14 0s10 6 14 0 8-4 12 0"/><path class="d" d="M8 20c4-6 10-6 14 0"/>',
  '<path d="M8 20c0-6 6-10 16-10s16 4 16 10z"/><path d="M8 20h32v18H8z"/><path d="M8 28h32"/><rect x="21" y="25" width="6" height="7"/><path class="d" d="M12 20v18M36 20v18"/>'],
 ['<path d="M24 6l5.5 12 13 1.5-9.5 9 2.5 13L24 35l-11.5 6.5 2.5-13-9.5-9 13-1.5z"/>',
  '<circle cx="24" cy="24" r="9"/><ellipse cx="24" cy="24" rx="20" ry="6" transform="rotate(-20 24 24)"/>',
  '<path d="M24 5c8 6 10 16 8 26H16c-2-10 0-20 8-26z"/><circle cx="24" cy="18" r="3.5"/><path d="M16 31l-6 8 8-3M32 31l6 8-8-3M21 36l3 6 3-6"/>',
  '<path d="M34 7C20 7 10 16 10 27s9 15 20 14c-8-3-12-9-12-16S25 10 34 7z"/><path class="d" d="M38 12l1.5 3 3 .5-2.3 2 .6 3-2.8-1.6-2.8 1.6.6-3-2.3-2 3-.5z"/><circle class="d" cx="40" cy="30" r="1"/>',
  '<circle cx="33" cy="15" r="6"/><path d="M28 20C20 26 14 34 6 42"/><path class="d" d="M31 22c-4 6-8 12-12 20M26 17c-8 2-14 8-20 14"/>',
  '<rect x="19" y="19" width="10" height="10"/><rect x="4" y="21" width="12" height="6"/><rect x="32" y="21" width="12" height="6"/><path d="M16 24h3M29 24h3M24 19v-6"/><circle cx="24" cy="11" r="2"/>',
  '<ellipse cx="24" cy="24" rx="18" ry="7"/><ellipse cx="24" cy="24" rx="18" ry="7" transform="rotate(60 24 24)"/><ellipse cx="24" cy="24" rx="18" ry="7" transform="rotate(120 24 24)"/><circle cx="24" cy="24" r="2.5"/>',
  '<ellipse cx="24" cy="28" rx="18" ry="6"/><path d="M14 26c0-8 4-12 10-12s10 4 10 12"/><path class="d" d="M12 36l-4 6M24 34v8M36 36l4 6"/>']
];
/* active theme: all card art lives in one folder, described by themes/<name>/theme.json */
const THEME=(typeof window==="undefined")?{name:"none",base:"",symbols:"",paper:"",cfg:{}}:(function(){
  const all=window.NINO_THEMES||{}; let n="engraver";
  try{ const q=new URLSearchParams(location.search).get("theme"); if(q&&all[q]){localStorage.setItem("nino.theme",q);} const st=localStorage.getItem("nino.theme"); if(st&&all[st]) n=st; }catch(e){}
  const c=all[n]; const base="themes/"+n+"/";
  const css=Object.entries(c.fonts).map(([f,u])=>`@font-face{font-family:'${f}';src:url('${base+u}') format('woff2');font-weight:700;font-display:block}`).join("");
  document.documentElement.setAttribute("data-theme",n); const st=document.createElement("style"); st.textContent=css; document.head.appendChild(st);
  /* the theme is the only palette: publish the card numbers as CSS vars so the SVG card, the
     word face and every UI surface paint from the same values (no second copy in the CSS). */
  const kc=c.card||{}, kf=kc.fields||c.fields||{}, rt=document.documentElement.style;
  const setv=(k,v)=>{ if(v!==undefined&&v!==null) rt.setProperty(k,String(v)); };
  setv("--rv-red",kf.red); setv("--rv-blue",kf.blue); setv("--rv-neutral",kf.neutral); setv("--rv-assassin",kf.assassin);
  setv("--rv-frame",kc.frame); setv("--rv-frame-edge",kc.frame_edge); setv("--rv-edge",kc.field_edge);
  setv("--rv-rule",kc.rule); setv("--rv-word-ink",kc.ink_word); setv("--rv-paper-field",kc.paper_field);
  setv("--rv-speck",kc.specks); setv("--rv-speck-neutral",kc.specks_neutral);
  return {name:n, base, symbols:c.symbols, paper:c.word_face.paper, cfg:c};
})();
const INK_ICONS=(THEME.cfg&&THEME.cfg.symbol_list)||["book", "bottle", "box", "candle", "coin", "compass", "dividers", "envelope", "feather", "gem", "glasses", "hourglass", "inkwell", "key", "lighter", "locket", "magnifier", "map", "pen", "raven", "satchel", "scroll", "spyglass", "watch"];
/* assassin (black card) symbol set: grim objects, one picked at random per game */
const ASSASSIN_SYMS=(THEME.cfg&&THEME.cfg.assassin_symbols)||["assassin-skull","assassin-dagger","assassin-vial","assassin-snake","assassin-scorpion","assassin-thorns"];
/* neutral (cream card) symbols: quiet things, seven of them so the seven neutral cards
   each get a different one and nothing repeats inside a game. */
const NEUTRAL_SYMS=(THEME.cfg&&THEME.cfg.neutral_symbols)||["teacup","oillamp","spool","seashell","bell","waxseal","thimble"];
const STYLE_COUNT=ART_SETS.length+1; /* last style = raster ink set */
function makePool(style){
  const svg=ART_SETS.map((A,s)=>A.map((_,k)=>[s,k]));
  if(style>=ART_SETS.length){
    const own=shuffle(INK_ICONS.map(n=>["r",n]));
    return own.concat(shuffle(svg.flat())).slice(0,24);
  }
  const own=shuffle(svg[style].slice());
  const rest=shuffle(svg.filter((_,s)=>s!==style).flat());
  return own.concat(rest).slice(0,24);
}
function faceIcon(color, ref){
  if(color==="assassin"){
    return '<svg class="face-icon art" viewBox="0 0 48 48"><path d="M24 6c-9 0-15 6-15 14 0 5 3 8 6 10v6c0 1 1 2 2 2h14c1 0 2-1 2-2v-6c3-2 6-5 6-10 0-8-6-14-15-14z"/><circle cx="17.5" cy="21" r="3.2"/><circle cx="30.5" cy="21" r="3.2"/><path d="M24 26l-2 4h4zM19 38v-4M24 38v-4M29 38v-4"/></svg>';
  }
  const r=ref||[0,0];
  if(r[0]==="r") return '<img class="face-icon ink" src="'+THEME.base+THEME.symbols+r[1]+'.webp" alt="" draggable="false" decoding="async">';
  const P=ART_SETS[r[0]][r[1]];
  return '<svg class="face-icon art" viewBox="0 0 48 48"><g class="tone" stroke="none">'+P+'</g><g class="ln">'+P+'</g></svg>';
}

/* ---------- revealed symbol card (elemSheetLight look, drawn at runtime) ---------- */
/* ONE palette, read from themes/<name>/theme.js -> card, which carries the numbers of the
   approved sheet cardfx/elemSheetLight.png. Symbol face, word face, spymaster tint and the
   end-of-match tint all paint from these values. */
const CARD_CFG=(THEME.cfg&&THEME.cfg.card)||{};
/* field colours are compensated for the grain/vignette/crease layers on top of them: the pixel that reaches the
   screen must be the approved art colour - red 154,62,63 / blue 52,81,112 / black 20,19,22 (measured off
   the retired face-*.webp composites). Measured on the rendered card 2026-12-07. */
/* K2: the card outline and the field outline are traced from his own zoom image-29e187e0.jpg - marching over a
   cream/dark threshold mask, angle-ordered contour, smoothed, Douglas-Peucker at 0.2% of the card width, mapped
   into the 100x64 card box. No generated wave, no frequency, no amplitude of ours: the shape is his picture. */
const K2_OUTER="M2.42 3.63 L3.58 2.17 L5.26 1.03 L12.34 0.49 L17.56 0.49 L21.99 0.99 L28.61 0.97 L40.49 1.68 L52.15 0.02 L55.23 -0.00 L61.66 0.73 L66.70 2.09 L69.53 2.16 L75.32 1.53 L80.87 0.32 L89.58 0.25 L92.14 0.53 L94.77 1.47 L96.86 3.22 L98.05 5.45 L98.32 10.28 L99.90 22.53 L99.92 30.20 L98.56 41.09 L99.48 49.62 L98.91 55.99 L98.02 58.44 L96.03 61.04 L94.59 62.33 L93.14 63.01 L91.52 63.22 L79.54 61.99 L73.83 62.20 L68.93 61.74 L56.53 63.40 L44.54 62.47 L36.60 61.29 L34.39 61.23 L31.98 61.55 L24.94 63.63 L22.40 63.93 L19.69 63.54 L15.52 62.35 L7.72 61.73 L4.14 60.55 L2.91 59.43 L1.85 57.34 L0.58 53.48 L0.02 50.50 L0.14 43.59 L0.72 38.35 L0.66 33.38 L1.44 26.85 L1.12 21.82 L0.25 16.55 L0.27 13.44 L0.97 7.14Z";
/* K2: the thin dark line on the field boundary. Colour is the darkest warm tone measured on his word-card mock
   image-d131cee0.jpg (the card edge reads 37,34,27); width 0.18% of the card width. */
const K2_FIELD_STROKE="#25221b";
const K2_INNER="M3.91 5.87 L4.91 4.66 L6.35 3.69 L8.94 3.07 L27.71 3.54 L34.74 4.24 L40.88 3.50 L54.08 3.78 L60.98 3.04 L71.15 3.19 L84.84 4.11 L92.08 3.69 L94.46 4.25 L95.83 5.51 L96.43 7.19 L97.20 19.00 L96.57 27.15 L96.78 36.04 L96.33 42.21 L96.33 55.50 L95.88 57.49 L94.73 58.84 L92.86 59.78 L86.03 60.58 L74.29 59.63 L67.55 60.04 L60.79 59.38 L54.27 59.80 L41.47 59.87 L35.52 60.39 L30.14 60.05 L16.95 59.92 L11.09 59.18 L6.89 59.13 L5.37 58.78 L4.38 58.08 L3.70 56.96 L3.14 52.52 L3.34 45.31 L2.89 39.00 L3.37 33.80 L3.20 25.08 L3.98 14.88 L3.45 7.64Z";
/* K1: the field colours are his own reference pixels, nothing of ours - answer-card mock image-61659a5e.jpg
   measured 122,31,38 / 51,80,110 / 20,20,22 / 231,220,192 */
/* ---------- per-card frame variation (Mohamed 2026-12-07 22:59 + 23:00) ----------------------------
   Every card on the board is cut a little differently from the one next to it: its own lean, its own place
   for the cut, its own band thickness and its own broken edge. The silhouette is still his traced K2
   outline - only the cut edge and the lean move, by fractions of a percent of the card width. All of it
   comes from ONE fixed seed, so the same board draws the same way on every render: VARIATION_SEED. */
const VARIATION_SEED=20261207;
function pathPoints(d){
  const out=[], re=/(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g; let m;
  while((m=re.exec(d))) out.push([parseFloat(m[1]),parseFloat(m[2])]);
  return out;
}
const K2_OUTER_PTS=pathPoints(K2_OUTER), K2_INNER_PTS=pathPoints(K2_INNER);
function cardRnd(key){
  let x=VARIATION_SEED>>>0;
  const s=String(key);
  for(let i=0;i<s.length;i++) x=Math.imul(x^s.charCodeAt(i),16777619)>>>0;
  return function(){
    x=(x+0x6D2B79F5)|0;
    let t=Math.imul(x^(x>>>15),1|x);
    t=(t+Math.imul(t^(t>>>7),61|t))^t;
    return ((t^(t>>>14))>>>0)/4294967296;
  };
}
/* the traced outline, nudged along its own normal by a smooth two-harmonic wave: his shape, broken in a
   different place on every card */
function brokenPath(pts, amp, rnd){
  const n=pts.length, p1=rnd()*6.2832, p2=rnd()*6.2832, p3=rnd()*6.2832;
  const f1=2+Math.floor(rnd()*2), f2=5+Math.floor(rnd()*4), f3=9+Math.floor(rnd()*4);
  let d="";
  for(let i=0;i<n;i++){
    const t=i/n;
    const w=amp*(0.50*Math.sin(6.2832*f1*t+p1)+0.32*Math.sin(6.2832*f2*t+p2)+0.18*Math.sin(6.2832*f3*t+p3));
    const a=pts[(i-1+n)%n], b=pts[(i+1)%n];
    let nx=-(b[1]-a[1]), ny=(b[0]-a[0]);
    const L=Math.hypot(nx,ny)||1; nx/=L; ny/=L;
    const x=Math.min(99.98,Math.max(0.02,pts[i][0]+nx*w));
    const y=Math.min(63.98,Math.max(0.02,pts[i][1]+ny*w));
    d+=(i?" L":"M")+x.toFixed(2)+" "+y.toFixed(2);
  }
  return d+"Z";
}
const __cardVarCache=new Map();
/* one set per card, keyed by the card's place on the board: the word face and the symbol face of the same
   card share it, so the card keeps one shape when it turns over */
function cardVars(key){
  const k=String(key);
  if(__cardVarCache.has(k)) return __cardVarCache.get(k);
  const rnd=cardRnd("card:"+k);
  const v={
    tilt:  rnd()*5.6-2.8,          /* the whole card leans: +-2.8 degrees */
    dx:    rnd()*1.7-0.85,         /* the cut sits well off-centre: +-0.85% of the card width */
    dy:    rnd()*1.3-0.65,
    /* k multiplies the field's 0.963 scale, so a SMALLER k means a WIDER cream band. The range sits on the
       approved width (2026-12-07 23:10: he wants the frame thinner than the first pass, around the approved
       4.11% or just under, and never as thin as the rim he rejected) */
    k:     0.984+rnd()*0.010,
    ampOut:0.35+rnd()*0.25,        /* how broken the outer silhouette is */
    ampIn: 0.60+rnd()*0.40,        /* and the cut edge, which is where the break shows */
    edge:  0.88+rnd()*0.24         /* the relief line heavier or lighter */
  };
  v.outer=brokenPath(K2_OUTER_PTS,v.ampOut,rnd);
  v.inner=brokenPath(K2_INNER_PTS,v.ampIn,rnd);
  v.tilt=+v.tilt.toFixed(2); v.dx=+v.dx.toFixed(2); v.dy=+v.dy.toFixed(2);
  v.k=+v.k.toFixed(4); v.edge=+v.edge.toFixed(3);
  __cardVarCache.set(k,v);
  return v;
}
/* this card's cut, placed on the card: band thickness (k) about the centre, then the card's own offset */
function innerXf(v, scale){
  return "translate("+v.dx+" "+v.dy+") translate(50 32) scale("+(scale*v.k).toFixed(4)+") translate(-50 -32)";
}
const SYM_FIELD=CARD_CFG.fields||{red:"#7a1f26", blue:"#33506e", neutral:"#e7dcc0", assassin:"#141416"};
const SYM_INK=CARD_CFG.ink||{red:"#f4eddb", blue:"#f4eddb", neutral:"#6a5a3a", assassin:"#f4eddb"};
const SYM_TINT=CARD_CFG.tint||{red:"#d6a046", blue:"#cd963c", neutral:"#e1aa50", assassin:"#5a78aa"};
const SYM_FRAME=CARD_CFG.frame||"#f0e6cf";            /* cream card frame */
const SYM_FRAME_EDGE=CARD_CFG.frame_edge||"#b9a984";  /* thin line around the frame */
const CARD_GRAIN=CARD_CFG.grain||{dark:.28, light:.135, light_neutral:.2, creases:3};

function symSpecks(seed, light){
  let st=(seed*2654435761)>>>0;
  const rnd=()=>{ st=(st*1664525+1013904223)>>>0; return st/4294967296; };
  const dot = light ? "#7a6642" : "#ffffff";
  let out="";
  /* his word-card reference: the specks are barely there, not spots - 6 dots at half the old opacity */
  /* his word-card mock has faint grain, not spots: the specks are gone */
  for(let k=0;k<1;k++){
    const x=10+rnd()*58, y=10+rnd()*38, dx=(5+rnd()*9).toFixed(1), dy=(3+rnd()*5).toFixed(1), dx2=(11+rnd()*13).toFixed(1), dy2=(-2+rnd()*5).toFixed(1);
    out+=`<path d="M${x.toFixed(1)} ${y.toFixed(1)} q ${dx} ${dy} ${dx2} ${dy2}" fill="none" stroke="${dot}" stroke-width=".28" opacity=".09"/>`;
  }
  return out;
}
/* revealed card = the approved cardfx card, not a redraw: the face is card_i() from
   cardfx/sat.py exactly as the paperSym_big sheet has it (cream frame, role-colour field,
   bottom strip, clean paper) rendered once per colour into themes/<name>/cards/face-*.webp.
   Nothing about the card geometry, the paper or the strip is computed here. Symbol alone. */
function grainDefs(pfx,i){
  return `<filter id="${pfx}r${i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".037 .062" numOctaves="2" seed="${i*7+3}" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="4"><feDistantLight azimuth="225" elevation="50"/></feDiffuseLighting><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -2.6 0 0 0 1.85"/></filter>`+
  `<filter id="${pfx}l${i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".037 .062" numOctaves="2" seed="${i*7+3}" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="4"><feDistantLight azimuth="45" elevation="50"/></feDiffuseLighting><feColorMatrix values="0 0 0 0 1  0 0 0 0 .96  0 0 0 0 .88  -2.2 0 0 0 1.5"/></filter>`;
}
function grainLayer(pfx,i,onLight,cls){
  return `<rect width="100" height="64" fill="#000" filter="url(#${pfx}r${i})" opacity="${CARD_GRAIN.dark}"/>`+
         `<rect class="${cls||""}" width="100" height="64" fill="#fff" filter="url(#${pfx}l${i})" opacity="${onLight?CARD_GRAIN.light_neutral:CARD_GRAIN.light}"/>`;
}
/* crease lines: same recipe as cardfx/sat.py crease_lines(), dark pass + light offset pass */
function creaseLines(seed,n,dark,light){
  let st=((seed*2654435761)^0x9e3779b9)>>>0;
  const rnd=()=>{ st=(st*1664525+1013904223)>>>0; return st/4294967296; };
  let s="";
  for(let k=0;k<n;k++){
    const band=k%2?6+rnd()*11:46+rnd()*11;
    const x=6+rnd()*88, y=band, L=6+rnd()*8, a=(rnd()<.5?0:Math.PI)+(rnd()-.5)*.5;
    let d="";
    for(let q=0;q<9;q++){
      const t=q/8, px=x+Math.cos(a)*L*t+(rnd()*2-1)*.45+1.15*Math.sin(t*5+seed), py=y+Math.sin(a)*L*t+(rnd()*2-1)*.45;
      d+=(q?"L":"M")+px.toFixed(1)+" "+py.toFixed(1);
    }
    s+=`<path d="${d}" stroke="${dark}" stroke-width=".32" fill="none" opacity=".28"/><path d="${d}" transform="translate(.32 .32)" stroke="${light}" stroke-width=".26" fill="none" opacity=".22"/>`;
  }
  return s;
}
/* PAPER-7 (2026-12-07 23:54): Mohamed "ضيف texture الكروت والخربشة وخلافه، ويكون عشوائي من كارت للتاني".
   Paper surface per card, generated from the card index so a card is identical on every render and its word face
   and answer face carry the same marks: fine grain (feTurbulence composited with the card's own alpha, so it can
   never paint a rectangle behind the torn edge), a few short scratches, specks and fibres, and a worn field edge.
   Strength stays low so nothing fights the word or the K2 colour: grain 10% (6% on black), scratches 5-10%,
   specks 5-11%. On the black field the marks are drawn light instead of dark, at half strength. */
function texRnd(seed){let s=(seed>>>0)||1;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function texLayers(i,color,uid,iT,outer,inner){
  const r=texRnd((Math.imul(i+1,0x9e3779b1)^0x7f4a7c15)>>>0);
  const onDark=color==="assassin";
  const dark="#4a3520", light="#fff6e0";
  const grain=onDark?".10":".20";
  const bf=(0.78+r()*0.34).toFixed(2), tseed=Math.floor(r()*997);
  let defs=`<defs><filter id="tg${uid}" x="-2%" y="-2%" width="104%" height="104%">`
    +`<feTurbulence type="fractalNoise" baseFrequency="${bf}" numOctaves="3" seed="${tseed}"/>`
    +`<feColorMatrix type="matrix" values="0 0 0 0 0.36  0 0 0 0 0.28  0 0 0 0 0.19  0 0 0 ${onDark?"0.5":"0.9"} 0"/>`
    +`<feComposite in2="SourceAlpha" operator="in"/></filter></defs>`;
  let body=`<g pointer-events="none">`;
  body+=`<path d="${outer}" fill="#000" filter="url(#tg${uid})" opacity="${grain}"/>`;
  for(let k=0;k<6;k++){
    const x=r()*92+4, y=r()*56+4, len=3+r()*7, a=(r()-.5)*1.0;
    const x2=x+len*Math.cos(a), y2=y+len*Math.sin(a);
    const op=((onDark?0.08:0.12)+r()*0.10).toFixed(3);
    const w=(0.14+r()*0.14).toFixed(2);
    body+=`<path d="M${x.toFixed(1)} ${y.toFixed(1)} L${x2.toFixed(1)} ${y2.toFixed(1)}" fill="none" stroke="${onDark?light:dark}" stroke-width="${w}" opacity="${op}" stroke-linecap="round"/>`;
  }
  for(let k=0;k<4;k++){
    const x=r()*90+5, y=r()*56+4, len=3+r()*5, a=r()*3.14;
    const x2=x+len*Math.cos(a), y2=y+len*Math.sin(a), mx=(x+x2)/2+(r()-.5)*1.6, my=(y+y2)/2+(r()-.5)*1.6;
    body+=`<path d="M${x.toFixed(1)} ${y.toFixed(1)} Q${mx.toFixed(1)} ${my.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}" fill="none" stroke="${onDark?light:dark}" stroke-width="0.09" opacity="${(0.04+r()*0.03).toFixed(3)}"/>`;
  }
  const n=14+Math.floor(r()*9);
  for(let k=0;k<n;k++){
    const x=(r()*94+3).toFixed(1), y=(r()*58+3).toFixed(1), rad=(0.08+r()*0.14).toFixed(2);
    body+=`<circle cx="${x}" cy="${y}" r="${rad}" fill="${onDark?light:dark}" opacity="${((onDark?0.06:0.10)+r()*(onDark?0.03:0.08)).toFixed(3)}"/>`;
  }
  const d1=(1.5+r()*2.5).toFixed(1), d2=(10+r()*24).toFixed(1), off=(r()*40).toFixed(1);
  body+=`<g transform="${iT}"><path d="${inner}" fill="none" stroke="${onDark?light:dark}" stroke-width="0.30" opacity="${onDark?".06":".09"}" stroke-dasharray="${d1} ${d2}" stroke-dashoffset="${off}"/></g>`;
  body+=`</g>`;
  return defs+body;
}
function symbolFace(color, ref, i){
  const us="s"+(++__faceUid);
  const face=(color==="assassin")?"black":(color==="neutral")?"cream":color;
  const k=(i*7+3)%6;
  let name=(ref && ref[0]==="r") ? ref[1] : null;
  const known=(nm)=>INK_ICONS.indexOf(nm)>=0||ASSASSIN_SYMS.indexOf(nm)>=0||NEUTRAL_SYMS.indexOf(nm)>=0;
  if(!name || !known(name)){
    name=(color==="assassin")?ASSASSIN_SYMS[i%ASSASSIN_SYMS.length]
        :(color==="neutral")?NEUTRAL_SYMS[i%NEUTRAL_SYMS.length]
        :INK_ICONS[i%INK_ICONS.length];
  }
  /* 2026-12-07: the answer card is built from elements, not one flat composite image: the torn paper outline, the
     cream frame and the team-colour paper are separate layers in the card's own DOM (same recipe as the word face),
     and the symbol is its own layer on top. The card therefore carries its edges and frame with it when it moves, and
     nothing has to be cloned or snapshotted to show the word card underneath. */
  /* 2026-12-07: his reference mock is a FLAT field - one colour, no grain, no vignette, no creases, no specks.
     What is left is only what the mock shows: torn paper outline, cream frame, the dark seam line, the flat field,
     and the symbol. Frame thickness and the seam were measured off the mock (3.38% of the card width, seam ~0.8%). */
  /* K2: traced, not generated - then this card's own lean, cut and broken edge (cardVars) */
  const v=cardVars("c"+i);
  const outer=v.outer, inner=v.inner, iT=innerXf(v,K2_WORD_INNER_SCALE);
  const field=SYM_FIELD[color]||SYM_FIELD.neutral;
  return `<div class="symwrap">
<svg class="symframe" viewBox="0 0 100 64" preserveAspectRatio="none" aria-hidden="true">
<defs><filter id="ssh${us}" x="-40%" y="-50%" width="180%" height="215%"><feDropShadow dx="0" dy="3.2" stdDeviation="2.2" flood-color="#5b4530" flood-opacity=".34"/></filter></defs>
<path d="${outer}" fill="${SYM_FRAME}" filter="url(#ssh${us})"/>
<g transform="${iT}">
<path d="${inner}" fill="${field}"/>
</g>
${texLayers(i,color,us,iT,outer,inner)}
</svg>
<img class="symink${color==="neutral"?" on-light":""}" src="${THEME.base}cards/sym-${name}.webp" alt="" draggable="false" decoding="async">
</div>`;
}

/* ---------- word face: the BACK of the same physical card (same wobble seeds as symbolFace) ---------- */
/* The word card's cream band is wider than the symbol card's: his mock image-d131cee0.jpg measures the light rim at
   ~4.5% of the card width against the 2.66% traced for K2, and it carries no dark line on the field boundary. The field
   is therefore the traced K2 inner path scaled 0.963 about the card centre. */
const K2_WORD_INNER_SCALE=0.963;
let __faceUid=0;
function wordFaceSvg(i,color){
  color=color||"neutral";   /* the word face is drawn before CSS paints the field; the texture needs the colour */
  /* unique ids per render: the board draws a face more than once, and a duplicate clipPath id made Chrome resolve a
     detached one, so the paper image was not clipped and the whole card became a cream rectangle. */
  const u="w"+(++__faceUid);
  /* K2: traced, not generated - then this card's own lean, cut and broken edge (cardVars) */
  const v=cardVars("c"+i);
  const outer=v.outer, inner=v.inner, iT=innerXf(v,K2_WORD_INNER_SCALE);
  const rw=(a)=>+(a*v.edge).toFixed(3);   /* the relief follows the card's own edge weight */
  /* placeholder rules: layoutRules() replaces them with the reference geometry (hairline + detached end dots)
     as soon as the card is laid out; these keep a card readable before the first fit. */
  const hl=(y)=>`<path d="M3.5 ${y} H96.5" class="wrule"/><circle cx="3.5" cy="${y}" r=".5" class="wdot"/><circle cx="96.5" cy="${y}" r=".5" class="wdot"/>`;
  return `<svg class="wordframe" viewBox="0 0 100 64" preserveAspectRatio="none" aria-hidden="true">
<defs><clipPath id="wk${u}"><path d="${inner}" transform="${iT}"/></clipPath>
<filter id="wsh${u}" x="-40%" y="-50%" width="180%" height="215%"><feDropShadow dx="0" dy="3.2" stdDeviation="2.2" flood-color="#5b4530" flood-opacity=".34"/></filter>
<clipPath id="co${u}"><path d="${outer}"/></clipPath>
<filter id="rb${u}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation=".32"/></filter>
</defs>
<path d="${outer}" fill="${SYM_FRAME}" filter="url(#wsh${u})"/>
<g clip-path="url(#co${u})" pointer-events="none"><path d="${outer}" fill="none" stroke="#fffdf4" stroke-width="${rw(1.15)}" stroke-opacity=".70" transform="translate(.30 .30)" filter="url(#rb${u})"/><path d="${outer}" fill="none" stroke="#8a6a42" stroke-width="${rw(1.25)}" stroke-opacity=".20" transform="translate(-.38 -.38)" filter="url(#rb${u})"/></g>
<g transform="${iT}">
<path class="wfield" d="${inner}"/>
</g>
${texLayers(i,color,u,iT,outer,inner)}
<g clip-path="url(#wk${u})" transform="${iT}"><image class="wp wp-cream" href="${THEME.base}cards/paper-cream.webp" x="0" y="0" width="100" height="64" preserveAspectRatio="none"/><image class="wp wp-red" href="${THEME.base}cards/paper-red.webp" x="0" y="0" width="100" height="64" preserveAspectRatio="none"/><image class="wp wp-blue" href="${THEME.base}cards/paper-blue.webp" x="0" y="0" width="100" height="64" preserveAspectRatio="none"/><image class="wp wp-black" href="${THEME.base}cards/paper-black.webp" x="0" y="0" width="100" height="64" preserveAspectRatio="none"/></g>
${hl(22)}${hl(42)}
</svg>`;
}

/* The two rules follow Mohamed's reference card (image-39802cb9.jpg, card 786px wide), measured off its pixels.
   FINAL, decided 2026-12-07 04:36: the line is ONE fixed length on every card, short word or long, never taken
   from the word's width; the end dot is detached from the line by a small gap; both lines sit at fixed heights.
   Measured as a fraction of the card width (his card is 787px wide): line 50.06% (394px), dot centre 2.86%
   outside the line end (22.5px), dot radius 0.57% (4.5px), stroke 0.26% (2px). Only the scale differs between
   the board card and the big card - the proportions are identical. */
function layoutRules(card){
  const face=card.querySelector(".face.front"); if(!face) return;
  const svg=face.querySelector("svg.wordframe"); if(!svg) return;
  const word=face.querySelector(".word"), wt=word&&word.querySelector(".wt");
  const fr=face.getBoundingClientRect(); if(!fr.width) return;
  const wr=(wt||word)&&(wt||word).getBoundingClientRect();
  const fw=fr.width, kx=100/fw;
  /* everything scales with the card and nothing else: the same shape on the board card and the big card */
  /* PAPER-14 (2026-12-08): the rule is a share of the card, but never thinner than one whole device pixel.
     0.30 CSS px on a 68px phone card is 0.9 device px at 3x: less than a pixel, so the rasteriser spread it over
     two half-lit rows and the same rule read #ebdac3 on the phone and #b4816d on the PC card - a different colour
     for the same line. The width is now max(the phone ratio, 1 device px), measured in device pixels via
     devicePixelRatio, so every device draws one solid line of the same colour. */
  const dpr=Math.max(1,window.devicePixelRatio||1);
  const wantCss=0.00441*fw;                /* the phone's look: 0.441% of the card's width */
  /* the floor is TWO device pixels, not one: a one-pixel line lands across two rows at a fractional position and
     the rasteriser lights each row partly, so the same rule read ~24% lighter on a 3x phone than on the PC. Two
     device pixels always leave one row fully covered, so the colour is the same on every screen. */
  const px=Math.max(wantCss,2/dpr)*kx;     /* kx turns CSS px on the card into viewBox units */
  const dotr=Math.max(0.0057*fw,2/dpr)*kx; /* same floor for the two end dots */
  const off=0.0286*fw*kx;
  const L=50.06;                           /* fixed: the reference's own line, 394 of its 787px card */
  const x1=50-L/2, x2=50+L/2, y1=21.57, y2=42.11;   /* 33.70% and 65.80% of the card height, re-measured off the mock */
  /* the stylesheet multiplies --wrule-w by 1.47 on coloured cards, so store the base that lands on px */
  svg.style.setProperty("--wrule-w",(px/1.47).toFixed(4)+"px");
  svg.querySelectorAll(".wrule,.wdot").forEach(n=>n.remove());
  const mk=(tag,attrs)=>{ const n=document.createElementNS("http://www.w3.org/2000/svg",tag);
    for(const k in attrs) n.setAttribute(k,attrs[k]); svg.appendChild(n); return n; };
  for(const y of [y1,y2]){
    mk("path",{d:"M"+x1.toFixed(2)+" "+y.toFixed(2)+" H"+x2.toFixed(2),"class":"wrule",
               "shape-rendering":"crispEdges",
               style:"stroke-width:"+px.toFixed(4)+";stroke-linecap:butt"});
    for(const x of [x1-off,x2+off]) mk("circle",{cx:x.toFixed(2),cy:y.toFixed(2),r:dotr.toFixed(3),"class":"wdot"});
  }
}

function setFrontWord(card, text){
  const wt=card.querySelector(".face.front .wt"); if(!wt) return;
  /* H1 = Cormorant Garamond (Latin) + Noto Naskh (Arabic). The page is RTL in Arabic UI, so the word
     element carries its own dir/lang; otherwise :dir(rtl) matched every word and Noto Naskh painted
     the Latin words too (Mohamed's H1 pick lost its Latin half). */
  const wEl=wt.closest(".word")||wt, isAr=/[\u0600-\u06FF]/.test(text), wantDir=isAr?"rtl":"ltr";
  if(wEl.getAttribute("dir")!==wantDir){ wEl.setAttribute("dir",wantDir); wEl.setAttribute("lang",isAr?"ar":"en"); }
  if(wt.__txt!==text){
    if(wt.__node) wt.__node.nodeValue=text; else { wt.__node=document.createTextNode(text); wt.insertBefore(wt.__node, wt.firstChild); }
    wt.__txt=text; wt.__fitW=0;
  }
  fitWord(card);
}
/* optical centring: shift the word so the centre of its real ink box (ascenders/descenders included) sits on
   the midpoint between the two rules; shrink it if it is wider than the rules area */
/* Real ink box, measured by the browser itself on the same font stack. The canvas version lied: measureText with
   the quoted family fell back to a different font (1.03em ink instead of 0.625em), so the size feedback shrank every
   Latin word to ~62% of the target. This measures the glyphs the card actually paints. */
let __inkSvg=null, __inkText=null;
function inkMetrics(word, text){
  if(!__inkSvg){
    const ns="http://www.w3.org/2000/svg";
    __inkSvg=document.createElementNS(ns,"svg");
    __inkSvg.setAttribute("aria-hidden","true");
    __inkSvg.style.cssText="position:absolute;left:-9999px;top:0;width:10px;height:10px;overflow:hidden;pointer-events:none";
    __inkText=document.createElementNS(ns,"text");
    __inkText.setAttribute("x","0"); __inkText.setAttribute("y","0");
    __inkSvg.appendChild(__inkText); document.body.appendChild(__inkSvg);
  }
  const cs=getComputedStyle(word);
  __inkText.style.fontFamily=cs.fontFamily;
  __inkText.style.fontWeight=cs.fontWeight;
  __inkText.style.fontStyle=cs.fontStyle;
  __inkText.style.fontSize=cs.fontSize;
  __inkText.style.letterSpacing=cs.letterSpacing;
  __inkText.textContent=text;
  let bb; try{ bb=__inkText.getBBox(); }catch(e){ return {h:0,asc:0,desc:0}; }
  return {h:bb.height, asc:-bb.y, desc:bb.y+bb.height};
}
/* Real ink above and below the baseline, in px. Canvas with the whole computed font stack (not just the first
   family) resolves the same font the card paints; if the numbers come back as an em box for a Latin word the cap
   height measured on the card is used instead. */
/* CAP: the cap ink height as a fraction of the font size, taken from the rendered card (0.624 / 0.643 / 0.653 over
   three words). The browser reports the em box from canvas measureText and from SVG getBBox here, not the ink, so
   the ratio comes from the paint instead of being asked for. Declared at module scope: inkBox() uses it and used to
   reference a CAP that only existed inside fitWord(), which threw on every Latin word when the canvas returned an em box. */
const CAP=0.624;
let __inkCtx=null;
function inkBox(word, txt, fs, ar){
  const cs=getComputedStyle(word);
  if(!__inkCtx) __inkCtx=document.createElement("canvas").getContext("2d");
  __inkCtx.font=(cs.fontStyle||"normal")+" "+(cs.fontWeight||"700")+" "+fs+"px "+cs.fontFamily;
  const m=__inkCtx.measureText(cs.textTransform==="uppercase"?txt.toUpperCase():txt);
  let asc=m.actualBoundingBoxAscent||0, desc=m.actualBoundingBoxDescent||0;
  if(!ar && (asc+desc)>fs*0.9){ asc=CAP*fs; desc=0; }   /* em box came back, not the ink of caps */
  return {asc:asc, desc:desc};
}
function fitWord(card){
  const word=card.querySelector(".face.front .word"), wt=word&&word.querySelector(".wt"); if(!wt||!wt.__node) return;
  const face=card.querySelector(".face.front"), fw=face.clientWidth; if(!fw) return;
  const ar=/[\u0600-\u06FF]/.test(wt.__txt);
  const small=fw<110; const minfs=ar?8:7.5;
  /* K2 word card, measured off his mock image-d131cee0.jpg at its own card size (490px wide): the Latin word ink is
     9.18 / 9.41 / 9.65% of the card width for BAKER / SAXOPHONE / TORCH, so the target is 9.4%. His Arabic word is
     bigger there (14.72%), so Arabic keeps a width-based size of its own. Tracking stays 0.11em (H1 spec,
     Mohamed 2026-12-06 06:55). */
  const targetH=fw*0.0978;
  let fs=ar?fw*(small?.125:.126):targetH/CAP;
  word.style.fontSize=fs+"px"; word.style.transform=""; word.style.webkitTextStroke=small?".35px currentColor":"";
  const maxW=fw*.86;   /* the word shrinks until it fits inside the card: his mock's longest word fills the field, it is
                          never clipped by the card edge */
  const w=wt.getBoundingClientRect().width;
  if(w>maxW){ fs=Math.max(minfs, fs*maxW/w); word.style.fontSize=fs+"px"; }
  /* Mohamed 2026-12-07: the word must sit symmetric between the two rules - the gap above the ink equals the gap
     below it, within 0.3% of the card height. The rules are at 33.70% and 65.80% of the card height, so their
     midpoint (49.75%) is where the centre of the real ink belongs; the em box is not used, because the Arabic ink has
     a descender the em box does not describe. */
  const fr2=face.getBoundingClientRect(), base=wt.querySelector(".bl").getBoundingClientRect().bottom;
  const ink=inkBox(word, wt.__txt, fs, ar);
  const inkC=base-ink.asc+(ink.asc+ink.desc)/2;
  /* the rules' midpoint is 49.75% of the card height; the ink measured 1.61% (Latin) and 0.79% (Arabic) above it, so
     each script carries the correction that puts its own ink exactly between the two rules */
  const targetC=fr2.top+(ar?0.4947:0.5055)*fr2.height;
  word.style.transform="translateY("+(targetC-inkC).toFixed(2)+"px)";
  try{ layoutRules(card); }catch(e){ console.warn("layoutRules failed", e && e.message); }
}
/* a word-fitting failure must never stop the board from drawing: keep the previous size and move on */
function fitAllWords(){
  document.querySelectorAll("#board .card").forEach(c=>{ try{ fitWord(c); }catch(e){ console.warn("fitWord failed", e && e.message); } });
}
(function(){
  const go=()=>{ document.documentElement.classList.add("wf-ready"); fitAllWords(); };
  if(document.fonts && document.fonts.load){
    Promise.all([document.fonts.load('700 20px "Cormorant Garamond"','BAKER'), document.fonts.load('700 20px "Noto Naskh Arabic"','أسطرلاب')]).then(go,go);
    setTimeout(go,2500);
  } else go();
  let rt=null; window.addEventListener("resize",()=>{ clearTimeout(rt); rt=setTimeout(fitAllWords,80); });
})();

/* ---------- host: apply actions ---------- */
function hostApply(msg){
  if(!isHost || !state) return;
  /* Shafei's rule: the host is the only authority, and every command is checked. Commands that change the room
     itself are accepted from the host's own tab only - a guest cannot start the game, change the timer or the word
     list, or open a new round. Everything else is scoped to the sender by its transport-stamped id. */
  const HOST_ONLY = {start:1, timer:1, custom:1, newGame:1};
  if(HOST_ONLY[msg.type] && msg.id !== playerId) return;
  const before = JSON.parse(JSON.stringify(state));
  const s = state;
  if(msg.type==="join"){
    const name=(msg.name||"").slice(0,20);
    const known = s.players[msg.id];
    const sym = (typeof msg.sym === "number" && msg.sym >= 0 && msg.sym < MEDAL_SYMBOLS.length) ? msg.sym : null;
    if(!known) s.players[msg.id] = { name, team:null, role:null, sym };
    else { known.name = name; if(s.phase==="game" && known.team) pushLog(s, t("log_rejoin",{name}), msg.id); }
    /* a returning client asks for its old seat back; it gets it when the seat is still free */
    const seat=msg.seat;
    if(seat && s.phase==="lobby"){
      const q=s.players[msg.id];
      const okTeam = seat.team==="red"||seat.team==="blue";
      const okRole = seat.role==="spy"||seat.role==="ops";
      if(q && !q.team && okTeam && okRole){
        const occ=seatTaken(seat.team, seat.role);
        if(!occ || occ.id===msg.id){ q.team=seat.team; q.role=seat.role; }
      }
    }
  } else if(msg.type==="timer"){
    if(s.phase!=="lobby") return;
    const on=!!msg.on;
    const spy=Math.max(15, Math.min(900, msg.spy|0)) || 180;
    const ops=Math.max(15, Math.min(900, msg.ops|0)) || 90;
    s.timer={on, spy, ops};
  } else if(msg.type==="custom"){
    if(s.phase!=="lobby") return;
    s.customWords=(msg.words||[]).slice(0,400);
  } else if(msg.type==="leave"){
    delete s.players[msg.id];
  } else if(msg.type==="sym"){
    const p=s.players[msg.id]; if(!p) return;
    const i=msg.sym|0; if(i<0||i>=MEDAL_SYMBOLS.length) return;
    p.sym=i;
  } else if(msg.type==="seat"){
    const p = s.players[msg.id]; if(!p || s.phase!=="lobby") return;
    for(const id in s.players){ const q=s.players[id]; if(id!==msg.id && q.team===msg.team && q.role===msg.role && msg.role!=="spec") return; }
    p.team = msg.team; p.role = msg.role;
  } else if(msg.type==="ready"){
    const p=s.players[msg.id]; if(!p) return;
    p.ready=!!msg.value;
  } else if(msg.type==="start"){
    if(s.phase!=="lobby") return;
    for(const team of ["red","blue"]){
      const rs = Object.values(s.players).some(p=>p.team===team&&p.role==="spy");
      const ro = Object.values(s.players).some(p=>p.team===team&&p.role==="ops");
      if(!rs||!ro){ sendError("need_players"); return; }
    }
    /* online rooms: nobody starts while a seated player is still not ready (the host is implicitly ready) */
    if(netMode==="p2p"){
      const notReady=Object.entries(s.players).some(([id,q])=>q.team&&q.role&&id!==playerId&&!q.ready);
      if(notReady){ sendError("wait_ready"); return; }
    }
    Object.assign(s, makeGame(s.lang, s.pack, s.style, s.customWords), {phase:"game"});
    s.deadline = s.timer.on ? Date.now()+s.timer.spy*1000 : null;
    pushLog(s, t("log_start",{team:teamName(s.startTeam)}));
  } else if(msg.type==="clue"){
    const p=s.players[msg.id];
    if(s.phase!=="game"||!p||p.team!==s.activeTeam||p.role!=="spy"||s.activeRole!=="spy") return;
    const word=(msg.word||"").trim(); const count=msg.count|0;
    if(!word||/\s/.test(word)||count<1||count>9){ sendError("err_clue"); return; }
    s.clue={word, count}; s.guessesLeft=count+1; s.canEndGuessing=false; s.activeRole="ops";
    s.deadline = s.timer.on ? Date.now()+s.timer.ops*1000 : null;
    pushLog(s, t("log_clue",{team:teamName(s.activeTeam), word, count}), msg.id);
  } else if(msg.type==="guess"){
    const p=s.players[msg.id];
    if(s.phase!=="game"||!p||p.team!==s.activeTeam||p.role!=="ops"||s.activeRole!=="ops") return;
    const i=msg.index|0;
    if(i<0||i>24||s.revealed[i]) return;
    s.revealed[i]=true; s.canEndGuessing=true;
    s.deadline = s.timer.on ? Date.now()+s.timer.ops*1000 : null;
    if(!s.icons) s.icons=Array(25).fill(null);
    const color=s.colors[i], word=s.words[i], me=s.activeTeam, opp=me==="red"?"blue":"red";
    if(color==="assassin"){
      s.phase="gameover"; s.winner=opp; s.winReason="assassin";
      pushLog(s, t("log_assassin",{word}), msg.id);
    } else if(color===me){
      pushLog(s, t("log_own",{word, team:teamName(me)}), msg.id);
      if(remaining(s,me)===0){ s.phase="gameover"; s.winner=me; s.winReason="finished"; }
      else { s.guessesLeft--; if(s.guessesLeft<=0) endTurn(s); }
    } else if(color===opp){
      pushLog(s, t("log_opp",{word}), msg.id);
      if(remaining(s,opp)===0){ s.phase="gameover"; s.winner=opp; s.winReason="finished"; }
      else endTurn(s);
    } else {
      pushLog(s, t("log_neutral",{word}), msg.id);
      endTurn(s);
    }
  } else if(msg.type==="endGuessing"){
    const p=s.players[msg.id];
    if(s.phase!=="game"||!p||p.team!==s.activeTeam||p.role!=="ops"||s.activeRole!=="ops"||!s.canEndGuessing) return;
    pushLog(s, t("log_end",{team:teamName(s.activeTeam)}), msg.id);
    endTurn(s);
  } else if(msg.type==="newGame"){
    if(s.phase!=="gameover") return;
    Object.assign(s, makeGame(s.lang, s.pack, s.style, s.customWords), {phase:"game"});
    s.deadline = s.timer.on ? Date.now()+s.timer.spy*1000 : null;
    pushLog(s, t("log_start",{team:teamName(s.startTeam)}));
  }
  s.v = (s.v|0)+1;
  broadcastState();
  sfxTransition(before, state);
  render();
}
function endTurn(s){
  s.activeTeam = s.activeTeam==="red" ? "blue" : "red";
  s.activeRole="spy"; s.clue=null; s.guessesLeft=0; s.canEndGuessing=false;
  s.deadline = (s.timer && s.timer.on) ? Date.now()+s.timer.spy*1000 : null;
}

/* the host is the clock: when the deadline passes, the turn moves on */
function hostTick(){
  if(!isHost || !state || state.phase!=="game" || !state.timer || !state.timer.on || !state.deadline) return;
  if(Date.now() < state.deadline) return;
  const s=state;
  pushLog(s, t("log_timeout",{team:teamName(s.activeTeam)}));
  play("timer");
  endTurn(s);
  s.v=(s.v|0)+1;
  broadcastState(); render();
}
setInterval(hostTick, 500);
/* What one player is allowed to see. The spymaster sees the whole board; an operative or a spectator only gets
   the colour of cards that are already revealed, and the symbol of a revealed card. The finished board is public
   again so the end-of-round colours read the same for everyone. */
function stateFor(id){
  const s=state, p=s.players&&s.players[id];
  const spyTeam=(p && p.role==="spy") ? p.team : null;
  const open=s.phase==="gameover";
  const out=Object.assign({}, s);
  /* Shafei 2026-12-07 05:16: a spymaster sees his own team's colours, the neutral cards and the assassin, and the
     other team's cards as plain word cards - nothing about the other team is sent to him at all. Operatives and
     spectators still only get the colours of revealed cards. The finished board is public for everyone. */
  out.colors=s.colors.map((c,i)=>{
    if(open || s.revealed[i]) return c;
    if(spyTeam) return (c===spyTeam || c==="neutral" || c==="assassin") ? c : null;
    return null;
  });
  out.icons=(s.icons||[]).map((ic,i)=> s.revealed[i] ? ic : null);
  out.players={};
  for(const k in s.players){ const q=s.players[k];
    out.players[k]={ name:q.name, team:q.team, role:q.role, sym:q.sym, ready:!!q.ready, connected:q.connected!==false };
  }
  return out;
}
function broadcastState(){
  if(chan && isHost && netMode==="p2p"){
    const now=Date.now();
    for(const id in state.players){
      if(state.players[id].connected===false) continue;
      chan.sendTo(id, {type:"state", hid:playerId, state:stateFor(id), hostNow:now});
    }
  } else if(chan) chan.broadcast({type:"state", hid:playerId, state});
  if(isHost && state){ try{
    localStorage.setItem("ninocod-state-"+state.code, JSON.stringify(state));
    localStorage.setItem("ninocod-host-"+state.code, "1");
  }catch(e){} }
}
function broadcast(m){ if(chan) chan.broadcast(m); }
function sendError(key){ toast(key); broadcast({type:"error", key}); // the host's own tab must see the toast too
}

/* host migration: when the host tab dies, the remaining tab with the smallest id takes over */
let lastStateAt = 0, pendingSince = 0, electing = false, electCands = null;
function send(m){
  if(isHost){ hostApply(m); return; }
  if(!chan) return;
  pendingSince = Date.now();
  chan.send(m);
  /* host election is a tabs-in-one-browser idea only: online the host leaving closes the room */
  if(netMode!=="local") return;
  setTimeout(()=>{
    if(!isHost && pendingSince && lastStateAt < pendingSince) startElection(null);
  }, 2500);
}
function startElection(theirId){
  if(electing || isHost || !chan || netMode!=="local") return; // state is NOT required to call the vote, only to win it
  electing = true; electCands = new Set([playerId]);
  if(theirId) electCands.add(theirId);
  chan.broadcast({type:"elect", id:playerId});
  const myElect = electCands;
  setTimeout(()=>{
    electing = false;
    if(!isHost && state && [...myElect].sort()[0]===playerId){
      isHost = true; pendingSince = 0;
      try{ localStorage.setItem("ninocod-host-"+state.code, "1"); }catch(e){}
      pushLog(state, t("log_hostmig"));
      broadcastState(); render();
    }
  }, 800);
}
// collect rival candidacies while an election is open
function noteCandidacy(id){ if(electing && electCands && id) electCands.add(id); }

/* ---------- rendering ---------- */
function me(){ return state && state.players[playerId]; }
function iAmSpy(){ const p=me(); return p && p.role==="spy"; }

/* the reveal motion is 900ms; in p2p the board re-renders on every host tick, which resets className, so the class
   is re-applied here until the motion is over instead of being cut short */
const POP_MS = 1000, popping = new Map();
function render(){
  if(!state) return;
  /* online the host draws the same redacted snapshot its players get, so the host's own screen never shows more
     than the player at the keyboard is allowed to know. The master state stays untouched in `state`. */
  if(isHost && netMode==="p2p"){
    const master=state;
    state=stateFor(playerId);
    try{ renderBody(); } finally { state=master; }
    return;
  }
  renderBody();
}
function renderBody(){
  document.documentElement.lang = UI_LANG;
  document.documentElement.dir = "rtl";
  document.body.classList.toggle("spy", iAmSpy() && state.phase==="game");
  $("#room-badge").classList.add("room");
  $("#room-badge").innerHTML = `<small>${t("room")}</small><b>${state.code}</b>`;
  const lt=$("#lobby-title"); if(lt) lt.textContent = t("lobby");
  const lh=$("#lobby-hint"); if(lh) lh.textContent = t("pick_seat");
  const lb=$("#lang-badge"); if(lb) lb.textContent = "العربية";
  $("#home").classList.remove("on");
  $("#lobby").classList.toggle("on", state.phase==="lobby");
  $("#game").classList.toggle("on", state.phase!=="lobby");
  renderStaticI18n();
  renderLobby(); renderGame(); renderOverlay();
}

function seatTaken(team, role){
  for(const id in state.players){ const p=state.players[id]; if(p.team===team&&p.role===role) return {id, ...p}; }
  return null;
}
function renderLobby(){
  $("#players-list").innerHTML = Object.entries(state.players).map(([id,p])=>{
    const seat = p.team ? `${teamName(p.team)} · ${p.role?t(p.role):t("spectate")}` : t("spectate");
    const host = (isHost && id===playerId) ? ` <span class="host">(${t("host_badge")})</span>` : "";
    const online = (netMode==="p2p" && p.connected===false) ? ` <span class="pstat off">${t("offline")}</span>` : "";
    const ready = (netMode==="p2p" && p.team) ? ` <span class="pstat ${p.ready?"ok":"wait"}">${p.ready?t("ready"):t("not_ready")}</span>` : "";
    return `<div class="prow">${medalHtml(id, p.team, "sm")}<span class="pname">${escapeHtml(p.name||"?")}</span>${host}${ready}${online}<span class="pseat">${seat}</span></div>`;
  }).join("");
  for(const team of ["red","blue"]){
    $(`#title-${team}`).textContent = teamName(team);
    for(const role of ["spy","ops"]){
      const btn=$(`#seat-${team}-${role}`);
      const occ=seatTaken(team,role);
      const mine = occ && occ.id===playerId;
      btn.classList.toggle("active", !!mine);
      btn.disabled = !!occ && !mine;
      const img = occ
        ? medalHtml(occ.id, team, "lg")
        : `<span class="medal lg empty t-${team}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6z"/></svg></span>`;
      btn.innerHTML = img
        + `<span class="seat-role">${t(role)}</span>`
        + `<span class="seat-name">${occ?escapeHtml(occ.name):t("seat_empty")}</span>`;
    }
  }
  const pick=$("#sympick"), grid=$("#symgrid");
  if(pick && grid){
    pick.style.display = "";
    if(grid.childElementCount !== MEDAL_SYMBOLS.length){
      grid.innerHTML = MEDAL_SYMBOLS.map((s,i)=>`<button type="button" class="symbtn" data-sym="${i}" aria-label="${s}"><img src="themes/engraver/symbols/${s}.webp" alt=""></button>`).join("");
      grid.addEventListener("click", ev=>{
        const b=ev.target.closest(".symbtn"); if(!b) return;
        const i=parseInt(b.dataset.sym,10);
        localStorage.setItem(SYM_KEY, String(i));
        if(state && state.players[playerId]) state.players[playerId].sym=i;
        send({type:"sym", id:playerId, sym:i});
        play("select"); render();
      });
    }
    const cur=symOf(playerId);
    [...grid.children].forEach((b,i)=>b.classList.toggle("on", i===cur));
  }
  $("#start-btn").style.display = isHost ? "" : "none";
  $("#waiting-host").style.display = isHost ? "none" : "";
  /* online rooms only: the host gets an invite link, everyone else a ready toggle once seated */
  const ib=$("#invite-btn"); if(ib) ib.style.display = (netMode==="p2p" && isHost) ? "" : "none";
  const rb=$("#ready-btn");
  if(rb){
    const p0=me();
    const show = netMode==="p2p" && !isHost && p0 && p0.team && state.phase==="lobby";
    rb.style.display = show ? "" : "none";
    rb.textContent = (p0 && p0.ready) ? t("unready_btn") : t("ready_btn");
  }
  const ts=$("#timer-select");
  if(ts){
    ts.value = (state.timer && state.timer.on) ? (state.timer.spy+"/"+state.timer.ops) : "off";
    ts.disabled = !isHost;
  }
}

function renderGame(){
  if(state.phase==="lobby") return;
  $("#score-red-num").textContent = remaining(state,"red");
  $("#score-blue-num").textContent = remaining(state,"blue");
  const banner=$("#turn-banner");
  banner.className = "turn-banner "+state.activeTeam;
  document.body.dataset.style = String(state.style||0);
  document.body.dataset.turn = state.phase==="gameover" ? state.winner : state.activeTeam;
  const p=me(); const myTurn = p && p.team===state.activeTeam;
  if(state.phase==="gameover"){
    banner.textContent = `${teamName(state.winner)} ${t("wins")}`;
    banner.className = "turn-banner "+state.winner;
  } else if(state.activeRole==="spy"){
    banner.textContent = (myTurn&&p.role==="spy") ? t("your_turn_spy") : t("waiting_spy",{team:teamName(state.activeTeam)});
  } else {
    banner.textContent = (myTurn&&p.role==="ops") ? `${t("your_turn_ops")} ${state.guessesLeft}` : t("waiting_ops",{team:teamName(state.activeTeam)});
  }
  const canClue = state.phase==="game" && myTurn && p.role==="spy" && state.activeRole==="spy";
  $("#clue-form").style.display = canClue ? "" : "none";
  const cl=$("#clue-live");
  if(state.clue){
    cl.innerHTML = `${t("clue_live")}: <b>${escapeHtml(state.clue.word)} × ${state.clue.count}</b>، ${t("guesses_left")}: ${state.guessesLeft}`;
    cl.style.display="";
  } else cl.style.display="none";
  const canEnd = state.phase==="game" && myTurn && p.role==="ops" && state.activeRole==="ops" && state.canEndGuessing;
  $("#end-guess-btn").style.display = canEnd ? "" : "none";
  const board=$("#board");
  if(board.childElementCount!==25){
    board.innerHTML="";
    for(let i=0;i<25;i++){
      const c=document.createElement("div");
      c.className="card"; c.dataset.index=i;
      /* the card's own lean from the same seed as its frame (Mohamed 2026-12-07: every card different) */
      c.style.rotate=cardVars("c"+i).tilt+"deg";
      c.innerHTML='<div class="card-inner"><div class="face front">'+wordFaceSvg(i,state.colors&&state.colors[i])+'<span class="word"><span class="wt"><i class="bl"></i></span></span></div><div class="face back"><span class="word"></span></div></div>';
      c.addEventListener("click",()=>pickCard(i));
      board.appendChild(c);
    }
  }
  const canGuess = state.phase==="game" && myTurn && p.role==="ops" && state.activeRole==="ops";
  const ch=$("#confirm-hint");
  if(ch){
    if(pendingPick!==null && canGuess){ ch.textContent=t("confirm_hint"); ch.style.display=""; }
    else ch.style.display="none";
  }
  renderTimer();
  [...board.children].forEach((c,i)=>{
    const over = state.phase==="gameover"; const rev = !!state.revealed[i];
    const wasRevealed = c.classList.contains("revealed");
    setFrontWord(c, state.words[i]);
    c.querySelectorAll(".face.back .word").forEach(w=>w.textContent = state.words[i]);
    c.dataset.color = state.colors[i] || "";   /* a hidden colour stays empty for operatives and spectators */
    /* rebuilding className drops the flight class, which restarted the reveal animation on every render (the card
       flipped, then snapped back into its cell before it could rise). Keep it while the pop window is open. */
    const wasPop = c.classList.contains("pop");
    c.className = "card"+(rev?" revealed "+state.colors[i]:"")+((over && !rev)?" endword":"");
    if(wasPop && popping.has(i) && Date.now() < popping.get(i)) c.classList.add("pop");
    c.classList.toggle("pending", pendingPick===i && !rev);
    if(rev && !wasRevealed) popping.set(i, Date.now()+POP_MS);
    if(popping.has(i)){
      if(Date.now() < popping.get(i)) c.classList.add("pop"); else popping.delete(i);
    }
    if(rev && !wasRevealed){
      /* drive the flight from an inline animation on the card's inner element: rebuilding className on every render
         used to drop the class-driven animation, so the card flipped and snapped back without rising. */
      const innerEl = c.querySelector(".face.back");
      if(innerEl){
        innerEl.style.animation = "none";
        void innerEl.offsetWidth;
        innerEl.style.animation = "card-reveal 1000ms cubic-bezier(.35,.08,.22,1)";
        setTimeout(()=>{ if(innerEl) innerEl.style.animation = ""; }, POP_MS + 60);
      }
      if(state.colors[i]==="assassin"){
        document.body.classList.remove("flash-assassin"); void document.body.offsetWidth;
        document.body.classList.add("flash-assassin");
        setTimeout(()=>document.body.classList.remove("flash-assassin"),780);
      }
    }
    const back = c.querySelector(".face.back");
    if(!rev){ const u=c.querySelector(".card-under"); if(u) u.remove(); c.removeAttribute("data-peek"); }
    if(rev){
      if(!back.querySelector(".symwrap")) back.insertAdjacentHTML("beforeend", symbolFace(state.colors[i], state.icons && state.icons[i], i));
      /* 08:38 he asked for the two rules, their tips and the tip dots to be gone from the revealed face in the
         code, not covered over: the front face's rule nodes are dropped here, so a revealed card has no rule
         call left in its subtree at all (the word face keeps them). */
      c.querySelectorAll(".face.front .wrule, .face.front .wdot").forEach(n=>n.remove());
    } else if(back.querySelector(".symwrap")){
      back.querySelector(".symwrap").remove();
    }
    c.style.pointerEvents = (rev || (canGuess && !over)) ? "" : "none";
  });
  $("#log").innerHTML = state.log.map(e=>{
    const msg=(e && typeof e==="object") ? e.m : e;
    const tm=(e && typeof e==="object" && e.t) ? new Date(e.t).toLocaleTimeString("en-GB", {hour:"2-digit", minute:"2-digit", hour12:false}) : "";
    const who = (e && typeof e==="object" && e.w && state.players && state.players[e.w]) ? medalHtml(e.w, state.players[e.w].team, "xs") : "";
    return `<div>${who}${tm?`<time>${tm}</time> `:""}${escapeHtml(msg)}</div>`;
  }).join("");
}

/* two taps per guess: the first selects, the second confirms */
let pendingPick = null;
/* tap a revealed card: the symbol card lifts off the word card underneath; drops back after 2.8s (or tap again) */
const __peekTimers={};
function ensureUnder(c){
  if(c.querySelector(".card-under")) return;
  const f=c.querySelector(".face.front"); if(!f) return;
  const u=document.createElement("div"); u.className="card-under"; u.setAttribute("aria-hidden","true");
  u.appendChild(f.cloneNode(true)); c.insertBefore(u,c.firstChild);
  const cl=u.querySelector(".face.front"); if(cl){ layoutRules(u); requestAnimationFrame(()=>layoutRules(u)); }
}
function peekCard(i){
  const c=document.querySelectorAll("#board .card")[i]; if(!c) return;
  clearTimeout(__peekTimers[i]);
  if(c.hasAttribute("data-peek")){ c.removeAttribute("data-peek"); return; }
  ensureUnder(c); void c.offsetWidth; c.setAttribute("data-peek","1"); play("select");
  __peekTimers[i]=setTimeout(()=>c.removeAttribute("data-peek"),2800);
}
function pickCard(i){
  if(state && state.revealed[i]){ peekCard(i); return; }
  const p=me();
  if(!state || state.phase!=="game" || !p || p.role!=="ops" || p.team!==state.activeTeam || state.activeRole!=="ops" || state.revealed[i]) return;
  if(pendingPick===i){ pendingPick=null; play("click2"); send({type:"guess",id:playerId,index:i}); render(); return; }
  pendingPick=i; play("select"); render();
}
function renderTimer(){
  const el=$("#timer-pill");
  if(!el || !state) return;
  const on = state.phase==="game" && state.timer && state.timer.on && state.deadline;
  if(!on){ el.style.display="none"; return; }
  /* the host owns the clock: remaining time is measured on the host's clock, never a local countdown */
  const left=Math.max(0, Math.ceil((state.deadline-(Date.now()+hostSkew))/1000));
  el.style.display="";
  el.textContent = Math.floor(left/60)+":"+String(left%60).padStart(2,"0");
  el.className = "timer-pill"+(left<=10?" danger":(left<=30?" warn":""));
}
setInterval(renderTimer, 250);

/* per-room seat memory, so a refresh comes back to the same seat */
function saveSeat(seat){
  if(!state) return;
  try{ localStorage.setItem("ninocod-seat-"+state.code, JSON.stringify({id:playerId, name:myName, team:seat.team, role:seat.role})); }catch(e){}
}
function readSeat(code){
  try{
    const raw=localStorage.getItem("ninocod-seat-"+code);
    if(!raw) return null;
    const o=JSON.parse(raw);
    if(o && o.id===playerId && o.team && o.role) return {team:o.team, role:o.role};
  }catch(e){}
  return null;
}
function parseCustomWords(raw){
  const seen=new Set(), out=[];
  String(raw||"").split(/[,،;\n]+/).forEach(w=>{
    w=w.trim().slice(0,24);
    if(!w) return;
    const k=w.toLowerCase();
    if(seen.has(k)) return;
    seen.add(k); out.push(w);
  });
  return out.slice(0,400);
}

function renderOverlay(){
  const ov=$("#winner-overlay");
  if(state.phase!=="gameover"){ ov.classList.remove("show"); return; }
  ov.classList.add("show");
  const h=$("#winner-title");
  h.textContent = `${teamName(state.winner)} ${t("wins")}`;
  h.className = state.winner;
  $("#winner-reason").textContent = t(state.winReason==="assassin"?"assassin_loss":"finished");
  $("#new-game-btn").style.display = isHost ? "" : "none";
}

function renderStaticI18n(){
  $("#nick").placeholder = t("nickname");
  $("#code-input").placeholder = t("code_ph");
  $("#create-btn").textContent = t("create");
  $("#join-btn").textContent = t("join");
  $("#start-btn").textContent = t("start");
  $("#waiting-host").textContent = t("waiting_host");
  $("#leave-btn").innerHTML = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4H5v16h4M15 8l4 4-4 4M19 12H9"/></svg> '+escapeHtml(t("leave"));
  $("#clue-word").placeholder = t("clue_word");
  $("#clue-btn").textContent = t("give_clue");
  $("#end-guess-btn").textContent = t("end_guessing");
  $("#new-game-btn").textContent = t("new_game");
  $("#pack-classic").textContent = t("pack_classic");
  $("#pack-field").textContent = t("pack_field");
  $("#pack-all").textContent = t("pack_all");
  const pn=$("#pack-night"); if(pn) pn.textContent = t("pack_night");
  const pc=$("#pack-custom"); if(pc) pc.textContent = t("pack_custom");
  const cw=$("#custom-words"); if(cw) cw.placeholder = t("custom_ph");
  const tl=$("#timer-label"); if(tl) tl.textContent = t("timer");
  const tn=$("#timer-note"); if(tn) tn.textContent = t("timer_note");
  const cl=$("#copy-log"); if(cl) cl.textContent = t("copy");
  const gh=document.querySelector(".log-head span"); if(gh) gh.textContent = t("gamelog");
  const to=document.querySelector('#timer-select option[value="off"]'); if(to) to.textContent = t("timer_off");
  $("#sound-btn").title = t("sound");
  document.querySelectorAll('[data-i18n="remaining"]').forEach(el=>el.textContent=t("remaining"));
}

function escapeHtml(s){ return String(s).replace(/[&<>"']/g, c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }
function toast(key){ play("error"); const el=$("#err"); el.textContent=t(key); el.style.display=""; clearTimeout(el._t); el._t=setTimeout(()=>el.style.display="none",3000); }

/* ---------- wire up ---------- */
function openChannel(code){
  if(chan) chan.close();
  netMode = (window.Net && window.Net.mode) ? window.Net.mode() : "local";
  if(!window.Net){ chan = null; return; }
  chan = Net.open({
    code: code,
    host: isHost,
    name: myName,
    token: loadToken(code),
    sym: mySymChoice(),
    seat: readSeat(code),
    onMessage: netMessage,
    onHello: hostHello,
    onJoined: hostJoined,
    onPeer: netPeer,
    onHostLost: netHostLost,
    onError: key=>toast(key)
  });
}

/* one incoming message, from either transport. In p2p the transport has already stamped msg.id with the
   authenticated player, so a client cannot act as somebody else. */
function netMessage(m, fromId){
  if(!m) return;
  if(m.type==="state"){
    if(isHost && netMode==="local" && m.hid && m.hid!==playerId){
      const myV = state ? state.v|0 : 0, theirV = m.state ? m.state.v|0 : 0;
      if(theirV > myV || (theirV===myV && m.hid < playerId)){
        isHost=false; try{localStorage.removeItem("ninocod-host-"+m.state.code);}catch(e){}
      } else return;
    }
    if(typeof m.hostNow==="number"){
      skewSamples.push(m.hostNow - Date.now());
      if(skewSamples.length>8) skewSamples.shift();
      hostSkew = Math.min(...skewSamples);
    }
    lastStateAt=Date.now(); pendingSince=0;
    if(!lastBeat) lastBeat=Date.now();
    const wasIn = state && state.players && state.players[playerId];
    const old=state; state=m.state;
    if(old && old.v!==state.v) pendingPick=null;
    sfxTransition(old,state); render();
    if(!wasIn && myName && !(state.players && state.players[playerId]) && netMode==="local")
      send({type:"join",id:playerId,name:myName});
  }
  else if(m.type==="welcome"){
    playerId=m.id;
    try{ sessionStorage.setItem("ninocod-tab-id", playerId); }catch(e){}
    saveToken(m.code||(state&&state.code), m.token);
  }
  else if(m.type==="elect" && !isHost && netMode==="local"){ if(electing) noteCandidacy(m.id); else startElection(m.id); }
  else if(m.type==="error"){ toast(m.key); }
  else if(m.type==="beat"){ lastBeat=Date.now(); }
  else if(isHost) hostApply(m);
  else if(m.type==="ping"){ send({type:"join",id:playerId,name:myName}); const p=me(); if(p&&p.team&&state&&state.phase==="lobby") send({type:"seat",id:playerId,team:p.team,role:p.role}); }
}

/* host side of a p2p hello: the token decides who you are, never the name. */
function hostHello(info){
  if(!state) return null;
  let id = info.token ? hostTokens[info.token] : null;
  if(!id || !state.players[id]){
    if(Object.keys(state.players).length >= MAX_PLAYERS) return null;
    id = rndStr(8);
  }
  let tk = info.token;
  if(!tk || hostTokens[tk]!==id){
    tk = rndStr(16);
  }
  hostTokens[tk]=id;
  hostApply({type:"join", id, name:info.name, seat:info.seat, sym:info.sym});
  const p=state.players[id]; if(p){ p.connected=true; }
  hostJoinTokens[id]=tk;
  return id;
}
/* runs once the connection is registered, so the welcome can actually reach the player */
function hostJoined(id){
  if(!state) return;
  const tk=hostJoinTokens[id]; delete hostJoinTokens[id];
  if(tk) chan.sendTo(id, {type:"welcome", id, code:state.code, token:tk});
  broadcastState(); render();
}

/* a player's connection came up or went down */
function netPeer(id, up){
  const p = state && state.players[id]; if(!p) return;
  if(up){ p.connected=true; p.ready=false; }
  else { p.connected=false; pushLog(state, t("log_dc",{name:p.name||"?"}), id); }
  broadcastState(); render();
}

/* a quiet beat from the host: if it stops, the room is gone (a closed tab can take a while to surface) */
let lastBeat = 0;
setInterval(()=>{
  if(netMode!=="p2p" || !state) return;
  if(isHost){ broadcast({type:"beat", t:Date.now()}); }
  else if(lastBeat && Date.now()-lastBeat > 9000){ lastBeat=0; netHostLost(); }
}, 2500);

/* online there is no migration: the host going away ends the room (Shafei, 04:49) */
function netHostLost(){
  if(netMode!=="p2p") return;
  toast("host_left");
  setTimeout(()=>{ try{ location.href=location.pathname; }catch(e){} }, 2600);
}
function genCode(){ const c="ABCDEFGHJKMNPQRSTUVWXYZ23456789"; let s=""; for(let i=0;i<4;i++) s+=c[Math.floor(Math.random()*c.length)]; return s; }

window.ninocod = { get state(){return state;}, get playerId(){return playerId;}, get isHost(){return isHost;},
  get netMode(){return netMode;}, get view(){ return (isHost && netMode==="p2p") ? stateFor(playerId) : state; },
  play, render, makePool, symbolFace, send };

/* browsers block audio until a user gesture: warm every sound on the first pointerdown */
let audioUnlocked = false;
function unlockAudio(){
  if(audioUnlocked) return; audioUnlocked = true;
  for(const name of SFX_EVENTS){
    try{
      let a = sfx[name];
      if(!a){ a = new Audio("sfx/"+name+".mp3"); a.preload="auto"; sfx[name]=a; }
      a.muted = true;
      a.play().then(()=>{ a.pause(); a.currentTime=0; a.muted=false; }).catch(()=>{ a.muted=false; });
    }catch(e){}
  }
}
document.addEventListener("pointerdown", unlockAudio);

document.addEventListener("DOMContentLoaded",()=>{
  document.body.insertAdjacentHTML("afterbegin",'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><pattern id="hatch" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="2.6" stroke="var(--rv-ink)" stroke-width="0.9"/></pattern><pattern id="hatchN" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="2.6" stroke="var(--rv-neutral-ink)" stroke-width="0.9"/></pattern></defs></svg>');
  const nick=$("#nick");
  nick.value = localStorage.getItem("ninocod-nick")||"";
  renderSoundBtn();

  $("#sound-btn").addEventListener("click",()=>{
    soundOn = !soundOn;
    localStorage.setItem("ninocod-sound", soundOn ? "on" : "off");
    renderSoundBtn();
    if(soundOn) play("click");
  });

  $("#create-btn").addEventListener("click",()=>{
    const name=nick.value.trim(); if(!name) return toast("err_name");
    myName=name; localStorage.setItem("ninocod-nick",name);
    const lang=$("#lang-select").value; localStorage.setItem("ninocod-lang",lang);
    const pack=$("#pack-select").value;
    const custom = pack==="custom" ? parseCustomWords($("#custom-words").value) : [];
    if(pack==="custom" && custom.length<25) return toast("err_custom");
    const code=genCode();
    isHost=true; state=newState(code,lang,pack); openChannel(code);
    if(custom.length) state.customWords=custom;
    state.players[playerId]={name,team:null,role:null,sym:mySymChoice()};
    history.replaceState(null,"","?room="+code);
    play("lobby");
    broadcastState(); render();
  });

  $("#join-btn").addEventListener("click",()=>{
    const name=nick.value.trim(); if(!name) return toast("err_name");
    const code=$("#code-input").value.trim().toUpperCase(); if(!code) return toast("err_code");
    myName=name; localStorage.setItem("ninocod-nick",name);
    isHost=false; openChannel(code);
    send({type:"join",id:playerId,name,seat:readSeat(code),sym:mySymChoice()});
    send({type:"ping"});
    history.replaceState(null,"","?room="+code);
    play("lobby");
    setTimeout(()=>{ if(!state) toast("err_code"); },1500);
  });

  for(const team of ["red","blue"]) for(const role of ["spy","ops"]){
    $(`#seat-${team}-${role}`).addEventListener("click",()=>{ play("select"); saveSeat({team,role}); send({type:"seat",id:playerId,team,role}); });
  }
  $("#start-btn").addEventListener("click",()=>send({type:"start",id:playerId}));
  const rb=$("#ready-btn");
  if(rb) rb.addEventListener("click",()=>{
    const p=me(); const v=!(p&&p.ready);
    play("select"); send({type:"ready",id:playerId,value:v});
  });
  const ib=$("#invite-btn");
  if(ib) ib.addEventListener("click",()=>{
    const code=(state&&state.code)||"";
    const link=location.origin+location.pathname+"?room="+code+(netMode==="p2p"?"&net=p2p":"");
    play("copy");
    const done=()=>toast("copied_link");
    if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(link).then(done,done);
    else done();
  });
  $("#pack-select").addEventListener("change",()=>{
    const custom=$("#pack-select").value==="custom";
    $("#custom-row").style.display = custom ? "" : "none";
    if(custom) $("#custom-words").focus();
  });
  $("#timer-select").addEventListener("change",()=>{
    const v=$("#timer-select").value;
    const on = v!=="off";
    const parts = on ? v.split("/").map(Number) : [180,90];
    play("select");
    send({type:"timer",id:playerId,on,spy:parts[0],ops:parts[1]});
  });
  $("#copy-log").addEventListener("click",()=>{
    const lines=((state&&state.log)||[]).map(e=>{
      const msg=(e && typeof e==="object") ? e.m : e;
      const tm=(e && typeof e==="object" && e.t) ? new Date(e.t).toLocaleTimeString("en-GB", {hour:"2-digit", minute:"2-digit", hour12:false}) : "";
      return (tm?tm+" ":"")+msg;
    }).join("\n");
    play("copy");
    const done=()=>toast("copied");
    if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(lines).then(done, done);
    else done();
  });
  $("#clue-btn").addEventListener("click",()=>{
    send({type:"clue",id:playerId,word:$("#clue-word").value,count:parseInt($("#clue-count").value,10)});
    $("#clue-word").value="";
  });
  $("#end-guess-btn").addEventListener("click",()=>{ play("click2"); send({type:"endGuessing",id:playerId}); });
  $("#new-game-btn").addEventListener("click",()=>send({type:"newGame",id:playerId}));
  // rejoin on refresh: a ?room=CODE in the URL brings you back
  const urlCode=(new URLSearchParams(location.search).get("room")||"").trim().toUpperCase();
  if(urlCode){
    const savedNick=(localStorage.getItem("ninocod-nick")||"").trim();
    const wasHost=localStorage.getItem("ninocod-host-"+urlCode)==="1";
    const savedState=localStorage.getItem("ninocod-state-"+urlCode);
    if(wasHost && savedState && savedNick){
      try{
        myName=savedNick; isHost=true; state=JSON.parse(savedState); openChannel(urlCode);
        if(!state.players[playerId]) state.players[playerId]={name:myName,team:null,role:null,sym:mySymChoice()};
        history.replaceState(null,"","?room="+urlCode);
        broadcastState(); render();
      }catch(e){ state=null; isHost=false; }
    } else if(savedNick){
      myName=savedNick; isHost=false; openChannel(urlCode);
      send({type:"join",id:playerId,name:myName,seat:readSeat(urlCode),sym:mySymChoice()});
      send({type:"ping"});
      setTimeout(()=>{ if(!state) toast("err_code"); },1500);
    }
  }

  $("#leave-btn").addEventListener("click",()=>{
    play("back");
    send({type:"leave",id:playerId});
    if(state) try{
      localStorage.removeItem("ninocod-state-"+state.code);
      localStorage.removeItem("ninocod-host-"+state.code);
      localStorage.removeItem(tokenKey(state.code));
    }catch(e){}
    if(chan) chan.close(); chan=null; state=null; isHost=false;
    history.replaceState(null,"","?");
    location.reload();
  });
});
/* Start-screen feature cards: replace the flat CSS gradient + webp icon with the same engraved
   tile the board cards use, so every card the user sees is the chosen card design.
   (Mohamed, Telegram 65664919 and 65655054.) */
(function engraveHeroCards(){
  const cards=[...document.querySelectorAll(".fcard")];
  cards.forEach((el,i)=>{
    const cls=[...el.classList].find(c=>["red","blue","neutral","black"].includes(c))||"neutral";
    const color=cls==="black"?"assassin":cls;
    const img=el.querySelector("img");
    const nm=img?((img.getAttribute("src")||"").split("/").pop()||"").replace(/\.webp$/,""):"";
    try{ el.innerHTML=symbolFace(color, nm?["r",nm]:null, i); el.classList.add("engraved"); }
    catch(e){ /* leave the old card in place rather than break the home screen */ }
  });
})();
})();
/* PAPER-14b: the rule's device-pixel snap uses the card's real size, so it has to be re-run when the board changes
   size or the webfonts land. Without this a card measured before the layout settled keeps a stale snap and its
   second rule draws across two rows, which is exactly the colour difference we were chasing. */
(function watchRuleLayout(){
  if(!window.ResizeObserver) return;
  let queued=false;
  const relayout=()=>{ if(queued) return; queued=true;
    requestAnimationFrame(()=>{ queued=false;
      document.querySelectorAll(".card").forEach(c=>{ try{ layoutRules(c); }catch(e){} }); }); };
  const ro=new ResizeObserver(relayout);
  const start=()=>{ const b=document.querySelector(".board"); if(b) ro.observe(b); relayout(); };
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",start); else start();
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(relayout).catch(()=>{});
})();
