"""Screenshot the six assassin symbols on the real black card face (real CSS + real art)."""
import subprocess,sys,time,socket
from playwright.sync_api import sync_playwright
PORT=4879; BASE=f"http://localhost:{PORT}"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
NAMES=["skull","dagger","vial","snake","scorpion","thorns"]
JS="""(names)=>{
  const row=document.createElement('div');
  row.id='asstrip';
  row.style.cssText='direction:ltr;position:fixed;left:0;top:0;z-index:99999;background:#0b0b0c;display:flex;gap:16px;padding:16px;align-items:center;';
  names.forEach((n,i)=>{
    const c=document.createElement('div');
    c.className='card revealed assassin';
    c.dataset.color='assassin';
    c.style.width='300px';
    c.innerHTML='<div class="card-inner"><div class="face front"></div><div class="face back"></div></div>';
    c.querySelector('.face.back').innerHTML=window.ninocod.symbolFace('assassin',['r','assassin-'+n],i);
    row.appendChild(c);
  });
  document.body.appendChild(row);
  return row.querySelectorAll('.card').length;
}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={"width":1980,"height":620},device_scale_factor=2)
    pg.goto(BASE+"/index.html")
    pg.wait_for_function("window.ninocod&&window.ninocod.symbolFace",timeout=20000)
    n=pg.evaluate(JS,NAMES)
    print("cards",n)
    pg.wait_for_timeout(2500)
    pg.query_selector('#asstrip').screenshot(path="/downloads/muse-etch/black-card-assassins.png")
    print("saved")
    b.close()
srv.terminate()
