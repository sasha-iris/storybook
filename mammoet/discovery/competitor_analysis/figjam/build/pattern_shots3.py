"""Full-page clip around a text match.  python3 build/pattern_shots3.py"""
import os
from playwright.sync_api import sync_playwright
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'shots', 'patterns')
HIDE = "#CybotCookiebotDialog,#CybotCookiebotDialogBodyUnderlay{display:none!important}"
JOBS = [('sar_2','https://www.sarens.com/services/equipment-rental-transport.htm', r'Do you know|Equipment for rent|Send Request'),
        ('san_5','https://sanghvicranes.com/safety/', r'TRIR')]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':1440,'height':900}).new_page()
    for key,url,rx in JOBS:
        try: pg.goto(url,wait_until='networkidle',timeout=60000)
        except Exception: pass
        pg.wait_for_timeout(4000); pg.add_style_tag(content=HIDE)
        for _ in range(8): pg.mouse.wheel(0,1500); pg.wait_for_timeout(400)
        pg.evaluate("()=>document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})")
        y=pg.evaluate("""rx=>{const r=new RegExp(rx,'i');const e=[...document.querySelectorAll('label,h1,h2,h3,h4,p,span,div,legend')].find(e=>e.children.length<3&&r.test(e.innerText||'')&&(e.innerText||'').length<150);if(!e)return -1;const b=e.getBoundingClientRect();return b.top+window.scrollY}""",rx)
        H=pg.evaluate("()=>document.documentElement.scrollHeight")
        top=max(0,min(y-200,H-900)) if y>=0 else 0
        pg.screenshot(path=os.path.join(OUT,key+'.jpg'),type='jpeg',quality=80,full_page=True,clip={'x':0,'y':top,'width':1440,'height':900})
        print(key,y,H)
    b.close()
