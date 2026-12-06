# word card = the BACK face of the same physical card as the symbol card.
# Same frame/edge/material as symbolFace() in game.js; only the word typography and a small ornament change.
import os
from playwright.sync_api import sync_playwright
HTML = r"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Cairo:wght@800&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<style>
 *{box-sizing:border-box}
 body{margin:0;background:#15171c;font-family:'Barlow Condensed',sans-serif;padding:20px 22px 26px}
 .pair{display:flex;gap:22px;align-items:flex-start;margin-bottom:18px}
 .grid{display:flex;gap:24px;align-items:flex-start}
 .col{width:212px}
 .lab{color:#e8dcc0;font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;margin:0 0 7px}
 .sub{color:#8f97a8;font-size:11.5px;letter-spacing:.06em;margin:-4px 0 8px}
 .c{position:relative;width:212px;height:136px;margin-bottom:11px;filter:drop-shadow(0 3px 4px rgba(0,0,0,.4))}
 .c svg.fx{position:absolute;inset:0;width:100%;height:100%}
 .cw{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;
     padding:0 12px;color:#332a20;line-height:1.0;z-index:2}
 .v1 .cw{font-weight:800;font-size:23px;letter-spacing:.10em;text-transform:uppercase}
 .v2 .cw{font-family:'Playfair Display',serif;font-weight:700;font-size:20px;letter-spacing:.06em;text-transform:uppercase}
 .v3 .cw{font-family:'Playfair Display',serif;font-weight:600;font-size:19px;letter-spacing:.05em;text-transform:uppercase}
 .c.ar .cw{font-family:'Cairo',sans-serif;font-weight:800;font-size:19px;letter-spacing:0;text-transform:none}
 .c.spy .cw{color:#f4eddb}
 .c.sym .cw{display:none}
 .c.sym img{position:absolute;left:50%;top:50%;translate:-50% -50%;width:58%;height:58%;object-fit:contain;z-index:2;
            filter:sepia(.18) saturate(1.05) drop-shadow(1.6px 2.4px 2px rgba(0,0,0,.55))}
 .tiny{display:flex;gap:8px;align-items:flex-end;margin-top:1px}
 .t{position:relative;width:61px;height:38px;flex:0 0 auto;filter:drop-shadow(0 1px 1px rgba(0,0,0,.35))}
 .t .cw{font-size:7.5px;padding:0 2px;letter-spacing:.02em}
 .t.v2 .cw,.t.v3 .cw{font-size:6.5px;letter-spacing:.01em}
 .t2{width:122px;height:76px}
 .t2 .cw{font-size:12px}
</style></head><body>
<div class="pair" id="pair"></div>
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
function specks(seed,light){ let st=(seed*2654435761)>>>0; const rnd=()=>{st=(st*1664525+1013904223)>>>0;return st/4294967296;};
  const dot=light?"#7a6642":"#ffffff"; let o="";
  for(let k=0;k<9;k++){const x=6+rnd()*88,y=6+rnd()*52,r=(.22+rnd()*.34).toFixed(2),a=(.16+rnd()*.26).toFixed(2);
    o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${dot}" opacity="${a}"/>`;}
  for(let k=0;k<2;k++){const x=10+rnd()*58,y=10+rnd()*38,dx=(5+rnd()*9).toFixed(1),dy=(3+rnd()*5).toFixed(1);
    o+=`<path d="M${x.toFixed(1)} ${y.toFixed(1)} q ${dx} ${dy} 13 2" fill="none" stroke="${dot}" stroke-width=".32" opacity=".14"/>`;}
  return o; }
/* frame copied from symbolFace() in game.js so both faces are the same card */
const FRAME="#f0e6cf";
function card(i,field,paper,id,orn){
  const outer=wavyRect(1.8,1.8,96.4,60.4,7.5,.85,i*13+5);
  const inner=wavyRect(4.4,4.3,91.2,55.4,4.2,.45,i*13+31);
  return `<svg class="fx" viewBox="0 0 100 64">
   <defs><clipPath id="k${id}"><path d="${inner}"/></clipPath>
     <filter id="s${id}" x="-25%" y="-30%" width="150%" height="170%"><feDropShadow dx="0" dy="1.6" stdDeviation="1.5" flood-color="#000" flood-opacity=".55"/></filter></defs>
   <path d="${outer}" fill="${FRAME}" filter="url(#s${id})"/>
   <path d="${inner}" fill="${field}"/>
   <g clip-path="url(#k${id})"><image href="paper/${paper}.png" x="0" y="0" width="100" height="64" preserveAspectRatio="xMidYMid slice" opacity="${field==="#f2e2c4"?".92":".16"}"/></g>
   <g>${specks(i*17+3,field==="#f2e2c4")}</g>
   ${orn(i, field==="#f2e2c4"?"#8a7048":"#f0e6cf")}
  </svg>`;
}
const HAIR=(i,k)=>`<path d="M26 24.5 h48" stroke="${k}" stroke-width=".45" opacity=".55"/><path d="M26 43 h48" stroke="${k}" stroke-width=".45" opacity=".55"/>
  <circle cx="23.2" cy="24.5" r=".55" fill="${k}" opacity=".6"/><circle cx="76.8" cy="24.5" r=".55" fill="${k}" opacity=".6"/>
  <circle cx="23.2" cy="43" r=".55" fill="${k}" opacity=".6"/><circle cx="76.8" cy="43" r=".55" fill="${k}" opacity=".6"/>`;
const DIA=(i,k)=>`<path d="M27 45 h46" stroke="${k}" stroke-width=".45" opacity=".5"/>
  <path d="M50 43.7 l1.5 1.3 -1.5 1.3 -1.5 -1.3 z" fill="${k}" opacity=".55"/>`;
const BOX=(i,k)=>`<path d="${wavyRect(13.5,20.5,73,23,2.6,.3,i*9+7)}" fill="none" stroke="${k}" stroke-width=".45" opacity=".5"/>
  <path d="${wavyRect(15.8,22.8,68.4,18.4,1.8,.24,i*9+31)}" fill="none" stroke="${k}" stroke-width=".35" opacity=".3"/>`;
const vars=[
 {id:"V1",cls:"v1",lab:"V1 · engraved caps",sub:"condensed caps, double hairline",orn:HAIR},
 {id:"V2",cls:"v2",lab:"V2 · antique serif",sub:"old-print serif, rule + diamond",orn:DIA},
 {id:"V3",cls:"v3",lab:"V3 · nested rule",sub:"serif in a thin double rule",orn:BOX}
];
const CREAM="#f2e2c4", RED="#8b1f28";
const words=["BAKER","SAXOPHONE","TORCH"], arw="أسطرلاب";
/* proof row: symbol face and word face are the same card */
const pair=document.getElementById("pair");
pair.innerHTML=`<div><p class="lab">symbol face (revealed)</p>
  <div class="c sym">${card(2,RED,"parchment","p0",()=>"")}<img src="../ink/raven.webp"></div></div>
 <div><p class="lab">word face (this card's back)</p><p class="sub">same frame, edge and paper</p>
  <div class="c v1">${card(2,CREAM,"parchment","p1",HAIR)}<div class="cw">TORCH</div></div></div>`;
const g=document.getElementById("g");
vars.forEach((v,vi)=>{
  const col=document.createElement("div"); col.className="col";
  col.innerHTML=`<p class="lab">${v.lab}</p><p class="sub">${v.sub}</p>`;
  words.forEach((wd,i)=>{
    const c=document.createElement("div"); c.className="c "+v.cls;
    c.innerHTML=card(i,CREAM,"parchment",v.id+"_"+i,v.orn)+`<div class="cw">${wd}</div>`; col.appendChild(c);
  });
  const ar=document.createElement("div"); ar.className="c ar "+v.cls;
  ar.innerHTML=card(1,CREAM,"parchment",v.id+"ar",v.orn)+`<div class="cw">${arw}</div>`; col.appendChild(ar);
  const sp=document.createElement("div"); sp.className="c spy "+v.cls;
  sp.innerHTML=card(2,RED,"parchment",v.id+"sp",v.orn)+`<div class="cw">TORCH</div>`; col.appendChild(sp);
  const tiny=document.createElement("div"); tiny.className="tiny";
  ["BAKER","SAXOPHONE"].forEach((wd,i)=>{
    const t=document.createElement("div"); t.className="t "+v.cls;
    t.innerHTML=card(i,CREAM,"parchment",v.id+"t"+i,v.orn)+`<div class="cw">${wd}</div>`; tiny.appendChild(t);
  });
  const t2=document.createElement("div"); t2.className="t t2 "+v.cls;
  t2.innerHTML=card(2,CREAM,"parchment",v.id+"u",v.orn)+`<div class="cw">SAXOPHONE</div>`; tiny.appendChild(t2);
  col.appendChild(tiny); g.appendChild(col);
});
</script></body></html>"""
open("wordCards3.html","w").write(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1000,"height":1000},device_scale_factor=2)
    pg.goto("file://"+os.path.abspath("wordCards3.html")); pg.wait_for_timeout(1600)
    pg.screenshot(path="/downloads/word-cards-4.png",full_page=True); b.close()
print("sheet ok")
