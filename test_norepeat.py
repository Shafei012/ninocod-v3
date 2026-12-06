import re,subprocess,json
# static check: simulate makePool + reveal assignment in node
js=open('ui-v2/game.js',encoding='utf-8').read()
a=js.index('const ART_SETS'); b=js.index('function faceIcon')
code="function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}\n"+js[a:b]+"""
let bad=0;for(let n=0;n<400;n++){for(let s=0;s<STYLE_COUNT;s++){const p=makePool(s);const k=new Set(p.map(x=>x.join()));if(p.length!==24||k.size!==24)bad++;}}
console.log('sets',ART_SETS.map(x=>x.length).join(','),'bad',bad);process.exit(bad?1:0)"""
open('/tmp/nr.js','w').write(code)
print(subprocess.run(['node','/tmp/nr.js'],capture_output=True,text=True))
