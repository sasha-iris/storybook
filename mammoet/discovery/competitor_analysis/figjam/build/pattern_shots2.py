"""Retake pattern shots with cookie dialogs hidden.  python3 build/pattern_shots2.py"""
import os
from playwright.sync_api import sync_playwright
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'shots', 'patterns')
HIDE = "#CybotCookiebotDialog,#CybotCookiebotDialogBodyUnderlay,#onetrust-banner-sdk,.onetrust-pc-dark-filter{display:none!important}"
JOBS = [
 ('sar_2', 'https://www.sarens.com/services/equipment-rental-transport.htm', 'form'),
 ('sar_5', 'https://www.sarens.com/investors/financial-information.htm', None),
 ('sar_6', 'https://www.sarens.com/contact/netherlands.htm', None),
 ('cev_4', 'https://www.cevalogistics.com/en/contact-us', 'office'),
 ('san_5', 'https://sanghvicranes.com/safety/', 'stats'),
 ('san_8', 'https://sanghvicranes.com/middle-east/', 'caption'),
 ('wag_4b', 'https://www.wagenborgnedlift.nl/verhuur/kraanverhuur', 'acc'),
]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_context(viewport={'width': 1440, 'height': 900}, locale='en-US').new_page()
    for key, url, mode in JOBS:
        try:
            pg.goto(url, wait_until='networkidle', timeout=60000)
        except Exception:
            pass
        try:
            pg.wait_for_timeout(5000)
            for t in ['Accept necessary cookies only', 'ACCEPT NECESSARY COOKIES ONLY', 'Weigeren', 'Deny']:
                el = pg.get_by_role('button', name=t)
                if el.count():
                    try: el.first.click(timeout=1500); pg.wait_for_timeout(1500); break
                    except Exception: pass
            pg.add_style_tag(content=HIDE)
            info = ''
            if mode == 'form':
                info = pg.evaluate("""()=>{const f=[...document.querySelectorAll('form')].find(f=>/know/i.test(f.innerText));if(!f)return 'noform';f.scrollIntoView();window.scrollBy(0,-120);return f.innerText.slice(0,200).replace(/\\n+/g,' | ')}""")
            elif mode == 'office':
                pg.wait_for_timeout(4000)
                info = pg.evaluate("""()=>{const e=[...document.querySelectorAll('h2,h3,span,div')].find(e=>/find your (local )?office/i.test(e.innerText)&&e.innerText.length<60);if(!e)return 'notfound '+document.title;e.scrollIntoView();window.scrollBy(0,-100);return e.innerText}""")
            elif mode == 'stats':
                info = pg.evaluate("""()=>{const e=[...document.querySelectorAll('*')].find(e=>e.children.length<4&&/TRIR|ISO 45001/i.test(e.innerText)&&e.innerText.length<200);if(!e)return 'notfound';e.scrollIntoView();window.scrollBy(0,-250);return e.innerText}""")
            elif mode == 'caption':
                info = pg.evaluate("""()=>{const t=document.body.innerText;const m=t.match(/Caption \\d/g);const e=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/Caption \\d/.test(e.textContent));if(e){e.scrollIntoView();window.scrollBy(0,-300)};return 'captions: '+(m?m.length:0)+' visible:'+(e?e.offsetParent!==null:false)}""")
            elif mode == 'acc':
                info = pg.evaluate("""()=>{const e=[...document.querySelectorAll('h2,h3,h4,p,span,div')].find(e=>/Accountmanager/i.test(e.innerText)&&e.innerText.length<80&&e.children.length<3);if(!e)return 'notfound';e.scrollIntoView();window.scrollBy(0,-150);return e.innerText}""")
            pg.wait_for_timeout(1500)
            pg.evaluate("()=>document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})")
            pg.screenshot(path=os.path.join(OUT, key + '.jpg'), type='jpeg', quality=80)
            print(key, info, flush=True)
        except Exception as e:
            print(key, 'ERR', str(e).splitlines()[0][:90], flush=True)
    b.close()
