import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1000,"height":1000},device_scale_factor=2)
    pg.goto("file://"+os.path.abspath("wordCards6.html")); pg.wait_for_selector('body[data-centered]',timeout=15000); pg.wait_for_timeout(500)
    pg.screenshot(path="/downloads/word-cards-7.png",full_page=True); b.close()
print("sheet ok")
