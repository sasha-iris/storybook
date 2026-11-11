"""List green CHANGE NOW frames per tab:  python3 build/check_marks.py"""
import os
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900})
    pg.goto('file://'+os.path.join(ROOT,'Mammoet Discovery Boards.html')); pg.wait_for_timeout(800)
    tabs=pg.evaluate("()=>[...document.querySelectorAll('[role=tab],nav button,.tabs button')].map(e=>e.textContent.trim())")
    for t in tabs:
        pg.evaluate("t=>{const e=[...document.querySelectorAll('[role=tab],nav button,.tabs button')].find(e=>e.textContent.trim()===t); e&&e.click();}",t); pg.wait_for_timeout(300)
        g=[e.inner_text()[:50].replace('\n',' ') for e in pg.query_selector_all('.chg2')]
        if g: print(t,len(g),g)
    b.close()
