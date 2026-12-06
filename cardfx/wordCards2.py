# word-card directions, round 2: no symbols on the unrevealed face, real paper textures from Muse.
import os
from playwright.sync_api import sync_playwright
HTML = r"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Cairo:wght@800&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
<style>
 :root{--cream:#f2e2c4;--word-ink:#2a2118}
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
 .c.serif .cw{font-family:'Playfair Display',serif;font-weight:700;font-size:19px;letter-spacing:.05em}
 .c.deboss .cw{text-shadow:0 1px 0 rgba(255,255,255,.7),0 -1px 0 rgba(0,0,0,.22)}
 .c.stub .cw{padding-right:30%}
 .tiny{display:flex;gap:8px;align-items:flex-end;margin-top:2px}
 .t{width:61px;height:38px;position:relative;flex:0 0 auto;filter:drop-shadow(0 1px 1px rgba(0,0,0,.35))}
 .t .cw{font-size:7px;letter-spacing:.02em;padding:0 2px}
 .t.serif .cw{font-size:6.5px}
 .t2{width:122px;height:76px}
 .t2 .cw{font-size:12px}
</style></head><body><div class="grid" id="g"></div>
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
  let o=""; for(let k=0;k<9;k++){const x=3+rnd()*94,y=3+rnd()*56,r=(.16+rnd()*.22).toFixed(2),a=(.10+rnd()*.16).toFixed(2);
    o+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="#6b5636" opacity="${a}"/>`;} return o; }
const CREAM={paper:"laid",tone:"#f2e2c4",rule:"#8a7048",field:"#f0dfbe",ink:"#2a2118"};
const RED={paper:"laid",tone:"#8b1f28",rule:"#f0e6cf",field:"#8b1f28",ink:"#f4eddb"};
function base(i,C,id,amp){
  const out=wavyRect(1.6,1.6,96.8,58.8,7,amp||.85,i*11+5);
  return `<defs><clipPath id="cl${id}"><path d="${out}"/></clipPath></defs>
   <path d="${out}" fill="${C.tone}"/>
   <g clip-path="url(#cl${id})">
     <image href="paper/${C.paper}.png" x="0" y="0" width="100" height="62" preserveAspectRatio="xMidYMid slice" opacity="${C.tone==="#8b1f28"?.18:.85}"/>
     ${C.tone==="#8b1f28"?`<rect x="0" y="0" width="100" height="62" fill="${C.field}" opacity=".78"/>`:""}
   </g>
   <path d="${out}" fill="none" stroke="#d9c39c" stroke-width=".5" opacity=".9"/>`;
}
const dirs=[
 {id:"H",label:"H · deckled paper",cls:"",amp:2.0,mk:(i,C,id)=>`<svg class="fx" viewBox="0 0 100 62">${base(i,C,id,2.0)}
    <path d="M40 40.5 h20" stroke="${C.rule}" stroke-width=".55" opacity=".5"/>
    ${specks(i*13+5)}</svg>`},
 {id:"I",label:"I · letterpress",cls:"serif deboss",amp:.7,mk:(i,C,id)=>`<svg class="fx" viewBox="0 0 100 62">${base(i,C,id,.7)}
    ${specks(i*13+5)}</svg>`},
 {id:"J",label:"J · ticket stub",cls:"stub",amp:.9,mk:(i,C,id)=>`<svg class="fx" viewBox="0 0 100 62">${base(i,C,id,.9)}
    <path d="${wavyRect(5,5,90,52,3.4,.3,i*7+3)}" fill="none" stroke="${C.rule}" stroke-width=".45" opacity=".45"/>
    <path d="M74 8 v46" stroke="${C.rule}" stroke-width=".5" opacity=".55" stroke-dasharray="1.6 1.6"/>
    <path d="M78 8 v46" stroke="${C.rule}" stroke-width=".4" opacity=".22"/>
    ${specks(i*13+5)}</svg>`},
 {id:"K",label:"K · ledger",cls:"serif",amp:.8,mk:(i,C,id)=>`<svg class="fx" viewBox="0 0 100 62">${base(i,C,id,.8)}
    ${[12,20,36,44,52].map(y=>`<path d="M8 ${y} h84" stroke="${C.rule}" stroke-width=".32" opacity=".22"/>`).join("")}
    <path d="M12 6 v50" stroke="${C.rule}" stroke-width=".45" opacity=".4"/>
    <path d="M14.4 6 v50" stroke="${C.rule}" stroke-width=".35" opacity=".25"/>
    ${specks(i*13+5)}</svg>`}
];
const words=["BAKER","SAXOPHONE","TORCH"]; const arw="أسطرلاب";
const g=document.getElementById("g");
dirs.forEach((d,di)=>{
  const col=document.createElement("div"); col.className="col";
  col.innerHTML=`<p class="lab">${d.label}</p>`;
  words.forEach((wd,i)=>{
    const c=document.createElement("div"); c.className="c "+d.cls;
    c.innerHTML=d.mk(i,CREAM,"a"+di+"_"+i)+`<div class="cw">${wd}</div>`; col.appendChild(c);
  });
  const ar=document.createElement("div"); ar.className="c ar "+d.cls;
  ar.innerHTML=d.mk(1,CREAM,"b"+di)+`<div class="cw">${arw}</div>`; col.appendChild(ar);
  const sp=document.createElement("div"); sp.className="c spy "+d.cls;
  sp.innerHTML=d.mk(2,RED,"c"+di)+`<div class="cw" style="color:#f4eddb">TORCH</div>`; col.appendChild(sp);
  const tiny=document.createElement("div"); tiny.className="tiny";
  ["BAKER","SAXOPHONE"].forEach((wd,i)=>{
    const t=document.createElement("div"); t.className="t "+d.cls;
    t.innerHTML=d.mk(i,CREAM,"t"+di+"_"+i)+`<div class="cw">${wd}</div>`; tiny.appendChild(t);
  });
  const t2=document.createElement("div"); t2.className="t t2 "+d.cls;
  t2.innerHTML=d.mk(2,CREAM,"u"+di)+`<div class="cw">SAXOPHONE</div>`; tiny.appendChild(t2);
  col.appendChild(tiny); g.appendChild(col);
});
</script></body></html>"""
open("wordCards2.html","w").write(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":900},device_scale_factor=2)
    pg.goto("file://"+os.path.abspath("wordCards2.html")); pg.wait_for_timeout(1600)
    pg.screenshot(path="/downloads/word-cards-3.png",full_page=True); b.close()
print("sheet ok")
