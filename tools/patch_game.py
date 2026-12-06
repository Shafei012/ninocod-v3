# LEGACY REFERENCE (2026-12-06 review, not executable as is): one-off patch for the old root game.js, already applied in history. Target file removed.
# Evidence and status: ROADMAP.md, "Needs review after the 2026-12-06 cleanup". Kept on purpose; nothing deleted.
import io, sys
P = "/downloads/ninocod-v3/game.js"
s = open(P, encoding="utf-8").read()
orig = s

def rep(old, new, label):
    global s
    if old not in s:
        print("MISS:", label); sys.exit(1)
    if s.count(old) != 1:
        print("AMBIGUOUS:", label, s.count(old)); sys.exit(1)
    s = s.replace(old, new)
    print("ok:", label)

# 1. strings (en)
rep('''    log_hostmig:"the host left, a new host took over"
  },''',
'''    log_hostmig:"the host left, a new host took over",
    timer:"timer", timer_note:"spymaster / operative seconds", timer_off:"off",
    pack_night:"night mix", pack_custom:"custom words", custom_ph:"paste your own words, separated by commas",
    gamelog:"game log", copy:"copy", copied:"log copied",
    confirm_hint:"tap the card again to confirm", err_custom:"add at least 25 words for a custom pack",
    log_timeout:"time up for {team}, turn passes", log_rejoin:"{name} reconnected",
    reconnected:"back in the room"
  },''', "str-en")

# 2. strings (ar)
rep('''    log_hostmig:"المضيف خرج، مضيف جديد استلم"
  }
};''',
'''    log_hostmig:"المضيف خرج، مضيف جديد استلم",
    timer:"الوقت", timer_note:"ثواني الملمّح / المخمّن", timer_off:"مقفول",
    pack_night:"خلطة ليل", pack_custom:"كلماتك", custom_ph:"الصق كلماتك مفصولة بفواصل",
    gamelog:"سجل اللعب", copy:"نسخ", copied:"اتنسخ",
    confirm_hint:"اضغط الكارت تاني للتأكيد", err_custom:"محتاج 25 كلمة على الأقل للخلطة",
    log_timeout:"الوقت خلص على {team}، الدور انتقل", log_rejoin:"{name} رجع تاني",
    reconnected:"رجعت للأوضة"
  }
};''', "str-ar")

# 3. makeGame signature + deadline
rep('''function makeGame(lang, pack, prevStyle){
  const pool = wordSetFor(lang, pack || "classic");''',
'''function makeGame(lang, pack, prevStyle, customWords){
  const pool = wordSetFor(lang, pack || "classic", customWords);''', "makeGame-sig")
rep('''    clue:null, guessesLeft:0, canEndGuessing:false, winner:null, winReason:null };''',
'''    clue:null, guessesLeft:0, canEndGuessing:false, winner:null, winReason:null, deadline:null };''', "makeGame-deadline")

# 4. newState defaults
rep('''  return { code, lang, pack:pack||"classic", phase:"lobby", players:{}, ...makeGame(lang, pack), log:[] };''',
'''  return { code, lang, pack:pack||"classic", phase:"lobby", players:{},
    timer:{on:false, spy:180, ops:90}, customWords:[],
    ...makeGame(lang, pack), log:[] };''', "newState")

# 5. timestamped log
rep('''function pushLog(s, msg){ s.log.unshift(msg); if(s.log.length>60) s.log.pop(); }''',
'''function pushLog(s, msg){ s.log.unshift({t:Date.now(), m:msg}); if(s.log.length>80) s.log.pop(); }''', "pushLog")

# 6. join with seat + timer/custom messages
rep('''  if(msg.type==="join"){
    const name=(msg.name||"").slice(0,20);
    if(!s.players[msg.id]) s.players[msg.id] = { name, team:null, role:null };
    else s.players[msg.id].name = name;
  } else if(msg.type==="leave"){''',
'''  if(msg.type==="join"){
    const name=(msg.name||"").slice(0,20);
    const known = s.players[msg.id];
    if(!known) s.players[msg.id] = { name, team:null, role:null };
    else { known.name = name; if(s.phase==="game" && known.team) pushLog(s, t("log_rejoin",{name})); }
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
  } else if(msg.type==="leave"){''', "join+timer")

# 7. start: custom words + deadline
rep('''      if(!rs||!ro){ sendError("need_players"); return; }
    }
    Object.assign(s, makeGame(s.lang, s.pack, s.style), {phase:"game"});
    pushLog(s, t("log_start",{team:teamName(s.startTeam)}));''',
'''      if(!rs||!ro){ sendError("need_players"); return; }
    }
    Object.assign(s, makeGame(s.lang, s.pack, s.style, s.customWords), {phase:"game"});
    s.deadline = s.timer.on ? Date.now()+s.timer.spy*1000 : null;
    pushLog(s, t("log_start",{team:teamName(s.startTeam)}));''', "start")

# 8. clue deadline
rep('''    s.clue={word, count}; s.guessesLeft=count+1; s.canEndGuessing=false; s.activeRole="ops";''',
'''    s.clue={word, count}; s.guessesLeft=count+1; s.canEndGuessing=false; s.activeRole="ops";
    s.deadline = s.timer.on ? Date.now()+s.timer.ops*1000 : null;''', "clue-deadline")

# 9. guess deadline reset
rep('''    s.revealed[i]=true; s.canEndGuessing=true;''',
'''    s.revealed[i]=true; s.canEndGuessing=true;
    s.deadline = s.timer.on ? Date.now()+s.timer.ops*1000 : null;''', "guess-deadline")

# 10. endTurn deadline + host clock
rep('''function endTurn(s){
  s.activeTeam = s.activeTeam==="red" ? "blue" : "red";
  s.activeRole="spy"; s.clue=null; s.guessesLeft=0; s.canEndGuessing=false;
}''',
'''function endTurn(s){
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
  endTurn(s);
  s.v=(s.v|0)+1;
  broadcastState(); render();
}
setInterval(hostTick, 500);''', "endTurn+tick")

# 11. newGame deadline
rep('''  } else if(msg.type==="newGame"){
    if(s.phase!=="gameover") return;
    Object.assign(s, makeGame(s.lang, s.pack, s.style), {phase:"game"});''',
'''  } else if(msg.type==="newGame"){
    if(s.phase!=="gameover") return;
    Object.assign(s, makeGame(s.lang, s.pack, s.style, s.customWords), {phase:"game"});
    s.deadline = s.timer.on ? Date.now()+s.timer.spy*1000 : null;''', "newGame")

# 12. card click -> two-step confirm
rep('''      c.addEventListener("click",()=>send({type:"guess",id:playerId,index:i}));''',
'''      c.addEventListener("click",()=>pickCard(i));''', "card-click")

# 13. pending class + symbol face + log rendering
rep('''    c.className = "card"+(state.revealed[i]?" revealed "+state.colors[i]:"");''',
'''    c.className = "card"+(state.revealed[i]?" revealed "+state.colors[i]:"");
    c.classList.toggle("pending", pendingPick===i && !state.revealed[i]);''', "pending-class")

rep('''    const back = c.querySelector(".face.back");
    if(state.revealed[i]){
      if(!back.querySelector(".face-icon")) back.insertAdjacentHTML("beforeend", faceIcon(state.colors[i], state.icons && state.icons[i]));
    } else if(back.querySelector(".face-icon")){
      back.querySelector(".face-icon").remove();
    }''',
'''    const back = c.querySelector(".face.back");
    if(state.revealed[i]){
      if(!back.querySelector(".symwrap")) back.insertAdjacentHTML("beforeend", symbolFace(state.colors[i], state.icons && state.icons[i], i));
    } else if(back.querySelector(".symwrap")){
      back.querySelector(".symwrap").remove();
    }''', "symbol-face")

rep('''  $("#log").innerHTML = state.log.map(m=>`<div>${escapeHtml(m)}</div>`).join("");''',
'''  $("#log").innerHTML = state.log.map(e=>{
    const msg=(e && typeof e==="object") ? e.m : e;
    const tm=(e && typeof e==="object" && e.t) ? new Date(e.t).toLocaleTimeString([], {hour:"2-digit", minute:"2-digit"}) : "";
    return `<div>${tm?`<time>${tm}</time> `:""}${escapeHtml(msg)}</div>`;
  }).join("");''', "log-render")

# 14. confirm hint + timer in renderGame
rep('''  const canGuess = state.phase==="game" && myTurn && p.role==="ops" && state.activeRole==="ops";''',
'''  const canGuess = state.phase==="game" && myTurn && p.role==="ops" && state.activeRole==="ops";
  const ch=$("#confirm-hint");
  if(ch){
    if(pendingPick!==null && canGuess){ ch.textContent=t("confirm_hint"); ch.style.display=""; }
    else ch.style.display="none";
  }
  renderTimer();''', "confirm-hint")

# 15. lobby: timer control state
rep('''  $("#start-btn").style.display = isHost ? "" : "none";
  $("#waiting-host").style.display = isHost ? "none" : "";''',
'''  $("#start-btn").style.display = isHost ? "" : "none";
  $("#waiting-host").style.display = isHost ? "none" : "";
  const ts=$("#timer-select");
  if(ts){
    ts.value = (state.timer && state.timer.on) ? (state.timer.spy+"/"+state.timer.ops) : "off";
    ts.disabled = !isHost;
  }''', "lobby-timer")

# 16. static i18n for new labels
rep('''  $("#pack-all").textContent = t("pack_all");''',
'''  $("#pack-all").textContent = t("pack_all");
  const pn=$("#pack-night"); if(pn) pn.textContent = t("pack_night");
  const pc=$("#pack-custom"); if(pc) pc.textContent = t("pack_custom");
  const cw=$("#custom-words"); if(cw) cw.placeholder = t("custom_ph");
  const tl=$("#timer-label"); if(tl) tl.textContent = t("timer");
  const tn=$("#timer-note"); if(tn) tn.textContent = t("timer_note");
  const cl=$("#copy-log"); if(cl) cl.textContent = t("copy");
  const gh=document.querySelector(".log-head span"); if(gh) gh.textContent = t("gamelog");
  const to=document.querySelector('#timer-select option[value="off"]'); if(to) to.textContent = t("timer_off");''', "static-i18n")

# 17. pickCard + timer renderer + seat helpers + custom parser, placed before renderOverlay
rep('''function renderOverlay(){''',
'''/* two taps per guess: the first selects, the second confirms */
let pendingPick = null;
function pickCard(i){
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
  const left=Math.max(0, Math.ceil((state.deadline-Date.now())/1000));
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
  String(raw||"").split(/[,،;\\n]+/).forEach(w=>{
    w=w.trim().slice(0,24);
    if(!w) return;
    const k=w.toLowerCase();
    if(seen.has(k)) return;
    seen.add(k); out.push(w);
  });
  return out.slice(0,400);
}

function renderOverlay(){''', "helpers")

# 18. create: custom words
rep('''    const pack=$("#pack-select").value;
    const code=genCode();
    isHost=true; state=newState(code,lang,pack); openChannel(code);
    state.players[playerId]={name,team:null,role:null};''',
'''    const pack=$("#pack-select").value;
    const custom = pack==="custom" ? parseCustomWords($("#custom-words").value) : [];
    if(pack==="custom" && custom.length<25) return toast("err_custom");
    const code=genCode();
    isHost=true; state=newState(code,lang,pack); openChannel(code);
    if(custom.length) state.customWords=custom;
    state.players[playerId]={name,team:null,role:null};''', "create-custom")

# 19. join carries the saved seat
rep('''    isHost=false; openChannel(code);
    send({type:"join",id:playerId,name});
    chan.postMessage({type:"ping"});
    history.replaceState(null,"","?room="+code);''',
'''    isHost=false; openChannel(code);
    send({type:"join",id:playerId,name,seat:readSeat(code)});
    chan.postMessage({type:"ping"});
    history.replaceState(null,"","?room="+code);''', "join-seat")

# 20. seat click persists
rep('''    $(`#seat-${team}-${role}`).addEventListener("click",()=>{ play("select"); send({type:"seat",id:playerId,team,role}); });''',
'''    $(`#seat-${team}-${role}`).addEventListener("click",()=>{ play("select"); saveSeat({team,role}); send({type:"seat",id:playerId,team,role}); });''', "seat-save")

# 21. refresh rejoin carries the seat too
rep('''      myName=savedNick; isHost=false; openChannel(urlCode);
      send({type:"join",id:playerId,name:myName});''',
'''      myName=savedNick; isHost=false; openChannel(urlCode);
      send({type:"join",id:playerId,name:myName,seat:readSeat(urlCode)});''', "rejoin-seat")

# 22. new controls: pack select, timer select, copy log
rep('''  $("#start-btn").addEventListener("click",()=>send({type:"start",id:playerId}));''',
'''  $("#start-btn").addEventListener("click",()=>send({type:"start",id:playerId}));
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
      const tm=(e && typeof e==="object" && e.t) ? new Date(e.t).toLocaleTimeString([], {hour:"2-digit", minute:"2-digit"}) : "";
      return (tm?tm+" ":"")+msg;
    }).join("\\n");
    const done=()=>toast("copied");
    if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(lines).then(done, done);
    else done();
  });''', "controls")

# 23. clear pending selection whenever a new state lands
rep('''      const old=state; state=m.state; sfxTransition(old,state); render();''',
'''      const old=state; state=m.state;
      if(old && old.v!==state.v) pendingPick=null;
      sfxTransition(old,state); render();''', "pending-reset")

# 24. symbol card renderer + wavy frame, after faceIcon definition
rep('''/* ---------- host: apply actions ---------- */''',
'''/* ---------- revealed symbol card (elemSheetLight look, drawn at runtime) ---------- */
const SYM_FIELD={red:"#7b1f27", blue:"#34506f", neutral:"#e8dcc0", assassin:"#14161a"};
const SYM_INK={red:"#f4eddb", blue:"#f4eddb", neutral:"#6a5a3a", assassin:"#f4eddb"};
function wavyRect(x,y,w,h,r,amp,seed){
  let st=(seed*2654435761)>>>0;
  const rnd=()=>{ st=(st*1664525+1013904223)>>>0; return st/4294967296; };
  const fr=[rnd()*2+1, rnd()*4+2, rnd()*7+4, rnd()*9+7];
  const ph=[rnd()*6.28, rnd()*6.28, rnd()*6.28, rnd()*6.28];
  const wt=[1,.55,.3,.18];
  const noise=q=>{ let v=0; for(let k=0;k<4;k++) v+=wt[k]*Math.sin(fr[k]*q+ph[k]); return v; };
  const steps=140, per=2*(w+h)-8*r+2*Math.PI*r, pts=[];
  for(let i=0;i<steps;i++){
    let d=per*i/steps, k="t", px=0, py=0, nx=0, ny=0;
    const segs=[[w-2*r,"t"],[Math.PI*r/2,"a1"],[h-2*r,"r"],[Math.PI*r/2,"a2"],[w-2*r,"b"],[Math.PI*r/2,"a3"],[h-2*r,"l"],[Math.PI*r/2,"a4"]];
    for(const seg of segs){ if(d<=seg[0]){ k=seg[1]; break; } d-=seg[0]; }
    if(k==="t"){ px=x+r+d; py=y; nx=0; ny=-1; }
    else if(k==="r"){ px=x+w; py=y+r+d; nx=1; ny=0; }
    else if(k==="b"){ px=x+w-r-d; py=y+h; nx=0; ny=1; }
    else if(k==="l"){ px=x; py=y+h-r-d; nx=-1; ny=0; }
    else {
      const c={a1:[x+w-r,y+r,-Math.PI/2], a2:[x+w-r,y+h-r,0], a3:[x+r,y+h-r,Math.PI/2], a4:[x+r,y+r,Math.PI]}[k];
      const th=c[2]+d/r;
      px=c[0]+r*Math.cos(th); py=c[1]+r*Math.sin(th); nx=Math.cos(th); ny=Math.sin(th);
    }
    const q=i/steps*6.283, off=amp*(noise(q*3)*.75+noise(q*5)*.25);
    pts.push((px+nx*off).toFixed(1)+" "+(py+ny*off).toFixed(1));
  }
  return "M"+pts.join("L")+"Z";
}
function symbolFace(color, ref, i){
  const ink=SYM_INK[color]||SYM_INK.neutral, field=SYM_FIELD[color]||SYM_FIELD.neutral;
  const outer=wavyRect(1.8,1.8,96.4,60.4,7.5,.85,i*13+5);
  const inner=wavyRect(7.2,7.2,85.6,49.6,5,.5,i*13+31);
  let paths="";
  if(color==="assassin"){
    paths='<path d="M24 6c-9 0-15 6-15 14 0 5 3 8 6 10v6c0 1 1 2 2 2h14c1 0 2-1 2-2v-6c3-2 6-5 6-10 0-8-6-14-15-14z"/><circle cx="17.5" cy="21" r="2.6"/><circle cx="30.5" cy="21" r="2.6"/><path d="M24 26l-2 4h4zM19 38v-4M24 38v-4M29 38v-4"/>';
  } else {
    const r=ref||[0,0];
    paths = (r[0]==="r") ? ART_SETS[0][i%ART_SETS[0].length] : ART_SETS[r[0]][r[1]];
  }
  return `<div class="symwrap">
<svg class="symframe" viewBox="0 0 100 64" preserveAspectRatio="none" aria-hidden="true">
<defs><filter id="symsh${i}" x="-20%" y="-25%" width="140%" height="160%"><feDropShadow dx="0" dy="1.4" stdDeviation="1.3" flood-color="#000" flood-opacity=".42"/></filter></defs>
<path d="${outer}" fill="#efe6cf" filter="url(#symsh${i})"/>
<path d="${inner}" fill="${field}"/>
</svg>
<svg class="symart" viewBox="0 0 48 48" aria-hidden="true"><g fill="none" stroke="${ink}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" filter="url(#symsh${i})">${paths}</g></svg>
</div>`;
}

/* ---------- host: apply actions ---------- */''', "symbol-renderer")

open(P, "w", encoding="utf-8").write(s)
print("patched bytes:", len(orig), "->", len(s))
