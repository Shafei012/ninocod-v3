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
const INK_ICONS=["book", "bottle", "box", "candle", "coin", "compass", "dividers", "envelope", "feather", "gem", "glasses", "hourglass", "inkwell", "key", "lighter", "locket", "magnifier", "map", "pen", "raven", "satchel", "scroll", "spyglass", "watch"];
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
  if(r[0]==="r") return '<img class="face-icon ink" src="ink/'+r[1]+'.webp" alt="" draggable="false" decoding="async">';
  const P=ART_SETS[r[0]][r[1]];
  return '<svg class="face-icon art" viewBox="0 0 48 48"><g class="tone" stroke="none">'+P+'</g><g class="ln">'+P+'</g></svg>';
}

/* ---------- revealed symbol card (elemSheetLight look, drawn at runtime) ---------- */
const SYM_FIELD={red:"#8b1f28", blue:"#31557b", neutral:"#e8dcc0", assassin:"#14161a"};
const SYM_INK={red:"#f4eddb", blue:"#f4eddb", neutral:"#6a5a3a", assassin:"#f4eddb"};
const SYM_TINT={red:"#e0a94a", blue:"#dfa845", neutral:"#c9a35a", assassin:"#9fb6d8"};
const SYM_FRAME="#f0e6cf"; /* cream card frame (reverted 2026-12-04 21:09 at the user request) */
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
function symSpecks(seed, light){
  let st=(seed*2654435761)>>>0;
  const rnd=()=>{ st=(st*1664525+1013904223)>>>0; return st/4294967296; };
  const dot = light ? "#7a6642" : "#ffffff";
  let out="";
  for(let k=0;k<9;k++){
    const x=6+rnd()*88, y=6+rnd()*52, r=(.22+rnd()*.34).toFixed(2), o=(.16+rnd()*.26).toFixed(2);
    out+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${dot}" opacity="${o}"/>`;
  }
  for(let k=0;k<2;k++){
    const x=10+rnd()*58, y=10+rnd()*38, dx=(5+rnd()*9).toFixed(1), dy=(3+rnd()*5).toFixed(1), dx2=(11+rnd()*13).toFixed(1), dy2=(-2+rnd()*5).toFixed(1);
    out+=`<path d="M${x.toFixed(1)} ${y.toFixed(1)} q ${dx} ${dy} ${dx2} ${dy2}" fill="none" stroke="${dot}" stroke-width=".32" opacity=".14"/>`;
  }
  return out;
}
/* revealed card = the locked elemSheetLight design: black wavy frame, flat field in the role
   colour, faint specks + scratches, and one of the Muse ink objects tinted as metal with a
   soft cast shadow. Symbol alone, no word. */
function symbolFace(color, ref, i){
  const field=SYM_FIELD[color]||SYM_FIELD.neutral;
  const outer=wavyRect(1.8,1.8,96.4,60.4,7.5,.85,i*13+5);
  const inner=wavyRect(4.4,4.3,91.2,55.4,4.2,.45,i*13+31);
  let name=(ref && ref[0]==="r") ? ref[1] : null;
  if(color==="assassin") name="raven";
  if(!name || INK_ICONS.indexOf(name)<0) name=INK_ICONS[i%INK_ICONS.length];
  return `<div class="symwrap">
<svg class="symframe" viewBox="0 0 100 64" preserveAspectRatio="none" aria-hidden="true">
<defs>
<filter id="symsh${i}" x="-25%" y="-30%" width="150%" height="170%"><feDropShadow dx="0" dy="1.6" stdDeviation="1.5" flood-color="#000" flood-opacity=".55"/></filter>
<radialGradient id="vig${i}" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></radialGradient>
</defs>
<path d="${outer}" fill="${SYM_FRAME}" filter="url(#symsh${i})"/>
<path d="${inner}" fill="${field}"/>
<path d="${inner}" fill="url(#vig${i})"/>
<g>${symSpecks(i*17+3, color==="neutral")}</g>
</svg>
<img class="symink${color==="neutral"?" on-light":""}" src="ink/${name}.webp" alt="" draggable="false" decoding="async">
</div>`;
}

