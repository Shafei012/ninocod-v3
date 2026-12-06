import subprocess,sys,time,socket
from playwright.sync_api import sync_playwright
PORT=4871; BASE=f"http://localhost:{PORT}"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
tag=sys.argv[1] if len(sys.argv)>1 else "avatars"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True); c=b.new_context(viewport={"width":1180,"height":900},device_scale_factor=2); pg=c.new_page()
    pg.goto(f"{BASE}/avatar-lab/avatars.html"); time.sleep(1.2)
    pg.screenshot(path=f"/downloads/ninocod-v3/ui-v2/shots/{tag}.png",full_page=True); b.close()
finally: srv.terminate()
print("shot done")
