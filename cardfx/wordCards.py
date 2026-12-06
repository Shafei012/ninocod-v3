# word-card (unrevealed face) style directions - code/CSS only, word stays HTML text.
# renders wordCards.html with playwright -> /downloads/word-cards-1.png
import os
HTML = r"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Cairo:wght@800&display=swap" rel="stylesheet">
<style>
 :root{--cream:#f2e2c4;--cream-hi:#f8ecd6;--cream-lo:#ecdab6;--cream-line:#ddc9a3;--kraft:#e6d2ab;--word-ink:#2a2118}
 *{box-sizing:border-box}
 body{margin:0;background:#15171c;font-family:'Barlow Condensed',sans-serif;padding:22px}
 .grid{display:flex;gap:26px;align-items:flex-start}
 .col{width:208px}
 .lab{color:#e8dcc0;font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin:0 0 8px}
 .c{position:relative;width:208px;height:129px;margin-bottom:12px;filter:drop-shadow(0 3px 4px rgba(0,0,0,.35))}
 .c svg.fx{position:absolute;inset:0;width:100%;height:100%;display:block}
 .cw{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
     font-weight:800;font-size:21px;letter-spacing:.06em;text-transform:uppercase;color:var(--word-ink);
     padding:0 10px;text-align:center;line-height:1.02}
 .c.ar .cw{font-family:'Cairo',sans-serif;font-size:19px;letter-spacing:0;text-transform:none}
 .c.low .cw,.t.low .cw{align-items:flex-end;padding-bottom:12%}
 .c.plq .cw{font-size:19px}
 .t.plq .cw{font-size:6.5px}
 .c.band .cw{font-size:20px}
 .tiny{display:flex;gap:8px;align-items:flex-end;margin-top:2px}
 .t{width:61px;height:38px;position:relative;flex:0 0 auto;filter:drop-shadow(0 1px 1px rgba(0,0,0,.35))}
 .t .cw{font-size:7px;letter-spacing:.02em;padding:0 2px}
 .t .cwx{font-size:6.5px}
 .t2{width:122px;height:76px}
 .t2 .cw{font-size:12px}
</style></head><body>
<div class="grid" id="g"></div>
<script>
function wavyRect(x,y,w,h,r,amp,seed){
  let st=(seed*2654435761)>>>0; const rnd=()=>{ st=(st*1664525+1013904223)>>>0; return st/4294967296; };
  const fr=[rnd()*2+1,rnd()*4+2,rnd()*7+4,rnd()*9+7], ph=[rnd()*6.28,rnd()*6.28,rnd()*6.28,rnd()*6.28], wt=[1,.55,.3,.18];
  const noise=q=>{let v=0;for(let k=0;k<4;k++)v+=wt[k]*Math.sin(fr[k]*q+ph[k]);return v;};
  const steps=150, per=2*(w+h)-8*r+2*Math.PI*r, pts=[];
  for(let i=0;i<steps;i++){
    let d=per*i/steps,k="t",px=0,py=0,nx=0,ny=0;
    const segs=[[w-2*r,"t"],[Math.PI*r/2,"a1"],[h-2*r,"r"],[Math.PI*r/2,"a2"],[w-2*r,"b"],[Math.PI*r/2,"a3"],[h-2*r,"l"],[Math.PI*r/2,"a4"]];
    for(const seg of segs){ if(d<=seg[0]){k=seg[1];break;} d-=seg[0]; }
    if(k==="t"){px=x+r+d;py=y;nx=0;ny=-1;}
    else if(k==="r"){px=x+w;py=y+r+d;nx=1;ny=0;}
    else if(k==="b"){px=x+w-r-d;py=y+h;nx=0;ny=1;}
    else if(k==="l"){px=x;py=y+h-r-d;nx=-1;ny=0;}
    else{const c={a1:[x+w-r,y+r,-Math.PI/2],a2:[x+w-r,y+h-r,0],a3:[x+r,y+h-r,Math.PI/2],a4:[x+r,y+r,Math.PI]}[k];
      const th=c[2]+d/r; px=c[0]+r*Math.cos(th); py=c[1]+r*Math.sin(th); nx=Math.cos(th); ny=Math.sin(th);}
    const q=i/steps*6.283, off=amp*(noise(q*3)*.75+noise(q*5)*.25);
    pts.push((px+nx*off).toFixed(2)+" "+(py+ny*off).toFixed(2));
  }
  return "M"+pts.join("L")+"Z";
}
function specks(seed){ let st=(seed*2654435761)>>>0; const rnd=()=>{st=(st*1664525+1013904223)>>>0;return st/4294967296;};
  let o=""; for(let k=0;k<11;k++){const x=3+rnd()*94,y=3+rnd()*56,r=(.18+rnd()*.26).toFixed(2),a=(.14+rnd()*.22).toFixed(2);
    o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="#6b5636" opacity="${a}"/>`;}
  for(let k=0;k<2;k++){const x=8+rnd()*60,y=8+rnd()*40,dx=(5+rnd()*8).toFixed(1),dy=(2+rnd()*4).toFixed(1);
    o+=`<path d="M${x.toFixed(1)} ${y.toFixed(1)} q ${dx} ${dy} 13 2" fill="none" stroke="#6b5636" stroke-width=".28" opacity=".13"/>`;}
  return o; }
const ICONS=["book","key","raven","watch","compass","magnifier","hourglass","scroll"];
function emblem(name,x,y,w,op){ return `<image href="../ink/${name}.webp" x="${x}" y="${y}" width="${w}" height="${w}" preserveAspectRatio="xMidYMid meet" opacity="${op}"/>`; }
const CREAM={field:"#eedcb9",rule:"#8a7048",panel:"#f7ecd6",pstroke:"#8a7048",ink:"#2a2118",emblem:.5};
const RED={field:"#8b1f28",rule:"#f0e6cf",panel:"#9c2b33",pstroke:"#f0e6cf",ink:"#f4eddb",emblem:.75};
const FRAME=(i,C)=>`<path d="${wavyRect(1.6,1.6,96.8,58.8,7,.85,i*11+5)}" fill="#f2e2c4" stroke="#d9c39c" stroke-width=".5"/>
   <path d="${wavyRect(4.6,4.4,90.8,53.2,4.4,.45,i*11+37)}" fill="${C.field}" opacity=".92"/>`;
const RULE=(i,C)=>`<path d="${wavyRect(8,7.8,84,46.4,3.2,.32,i*7+3)}" fill="none" stroke="${C.rule}" stroke-width=".5" opacity=".5"/>`;
const PANEL=(x,y,w,h,i,C)=>`<path d="${wavyRect(x,y,w,h,2.2,.28,i*9+13)}" fill="${C.panel}" stroke="${C.pstroke}" stroke-width=".5" opacity=".95"/>`;
const TICK=(x,y,dx,dy)=>`<path d="M${x} ${y} l${dx} 0 M${x} ${y} l0 ${dy}" fill="none" stroke="#8a7048" stroke-width=".5" opacity=".45"/>`;
const dirs=[
 {id:"A",label:"A · clean rule",cls:"",mk:(i,C)=>`<svg class="fx" viewBox="0 0 100 62">${FRAME(i,C)}${RULE(i,C)}
   ${specks(i*13+5)}</svg>`},
 {id:"D",label:"D · kraft plaque",cls:"plq",mk:(i,C)=>`<svg class="fx" viewBox="0 0 100 62">${FRAME(i,C)}${RULE(i,C)}
   <path d="${wavyRect(14,21,72,23,4,.4,i*9+7)}" fill="${C.panel}" stroke="${C.pstroke}" stroke-width=".5" opacity=".92"/>
   ${specks(i*13+5)}</svg>`},
 {id:"E",label:"E · corner ticks",cls:"",mk:(i,C)=>`<svg class="fx" viewBox="0 0 100 62">${FRAME(i,C)}${RULE(i,C)}
   ${TICK(11,11,5,5)}${TICK(89,11,-5,5)}${TICK(11,51,5,-5)}${TICK(89,51,-5,-5)}
   ${specks(i*13+5)}</svg>`},
 {id:"G",label:"G · kraft band",cls:"band",mk:(i,C)=>`<svg class="fx" viewBox="0 0 100 62">${FRAME(i,C)}${RULE(i,C)}
   <path d="M5 21.5 h90 v19 h-90 z" fill="${C.panel}" opacity=".9"/>
   <path d="M5 21.5 h90 M5 40.5 h90" stroke="${C.pstroke}" stroke-width=".5" opacity=".8"/>
   ${specks(i*13+5)}</svg>`}
];
const words=["BAKER","SAXOPHONE","TORCH"]; const arw="أسطرلاب";
const g=document.getElementById("g");
dirs.forEach((d,di)=>{
  const col=document.createElement("div"); col.className="col";
  col.innerHTML=`<p class="lab">${d.label}</p>`;
  words.forEach((wd,i)=>{
    const c=document.createElement("div"); c.className="c "+d.cls;
    c.innerHTML=d.mk(i,CREAM)+`<div class="cw">${wd}</div>`;
    col.appendChild(c);
  });
  const ar=document.createElement("div"); ar.className="c ar "+d.cls;
  ar.innerHTML=d.mk(1,CREAM)+`<div class="cw">${arw}</div>`;
  col.appendChild(ar);
  const sp=document.createElement("div"); sp.className="c spy "+d.cls;
  sp.innerHTML=d.mk(2,RED)+`<div class="cw" style="color:#f4eddb">TORCH</div>`;
  col.appendChild(sp);
  const tiny=document.createElement("div"); tiny.className="tiny";
  ["BAKER","SAXOPHONE"].forEach((wd,i)=>{
    const t=document.createElement("div"); t.className="t "+d.cls;
    t.innerHTML=d.mk(i,CREAM)+`<div class="cw">${wd}</div>`; tiny.appendChild(t);
  });
  const t2=document.createElement("div"); t2.className="t t2 "+d.cls;
  t2.innerHTML=d.mk(2,CREAM)+`<div class="cw">SAXOPHONE</div>`; tiny.appendChild(t2);
  col.appendChild(tiny);
  g.appendChild(col);
});
</script></body></html>"""
open("wordCards.html","w").write(HTML)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={"width":1080,"height":760},device_scale_factor=2)
    pg.goto("file://"+os.path.abspath("wordCards.html"))
    pg.wait_for_timeout(1400)
    pg.screenshot(path="/downloads/word-cards-2.png",full_page=True)
    b.close()
print("sheet ok")
