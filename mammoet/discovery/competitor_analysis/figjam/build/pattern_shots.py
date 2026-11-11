"""Capture screenshots for the Patterns for Mammoet rows.  python3 build/pattern_shots.py [key ...]"""
import os, sys
from playwright.sync_api import sync_playwright
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'shots', 'patterns')
os.makedirs(OUT, exist_ok=True)
JOBS = [
 ('wag_8', 'https://www.wagenborgnedlift.com/', None),
 ('sar_2', 'https://www.sarens.com/services/equipment-rental-transport.htm', 'Do you know'),
 ('sar_5', 'https://www.sarens.com/investors/financial-information.htm', None),
 ('sar_6', 'https://www.sarens.com/contact/netherlands.htm', None),
 ('cev_4', 'https://www.cevalogistics.com/en/contact-us', 'FIND YOUR LOCAL OFFICE'),
 ('bar_1', 'https://www.barnhartcrane.com/branch-quote-request/?Branch=012%20Houston,%20TX', None),
 ('bar_2', 'https://www.barnhartcrane.com/lift/', 'Get a Quote'),
 ('bar_3', 'https://www.barnhartcrane.com/locations/', None),
 ('bar_4', 'https://www.barnhartcrane.com/decatur-alabama/', '365'),
 ('bar_7', 'https://ncsg.com/location/edmonton/', None),
 ('san_1', 'https://sanghvicranes.com/middle-east/', 'MISA'),
 ('san_2', 'https://sanghvicranes.com/', None),
 ('san_5', 'https://sanghvicranes.com/safety/', 'TRIR'),
 ('san_8', 'https://sanghvicranes.com/middle-east/', 'Caption 1'),
]
DENY = ['Weigeren', 'Deny', 'Decline', 'Reject all', 'Reject All', 'Only necessary', 'Necessary only', 'Use necessary cookies only', 'Refuse']
only = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_context(viewport={'width': 1440, 'height': 900}, locale='en-US').new_page()
    for key, url, anchor in JOBS:
        if only and key not in only:
            continue
        try:
            pg.goto(url, wait_until='domcontentloaded', timeout=45000)
            pg.wait_for_timeout(4000)
            for t in DENY:
                el = pg.get_by_role('button', name=t)
                if el.count():
                    try:
                        el.first.click(timeout=1500); pg.wait_for_timeout(800); break
                    except Exception:
                        pass
            state = 'top'
            if anchor:
                loc = pg.get_by_text(anchor, exact=False); state = 'notfound'
                for i in range(loc.count()):
                    try:
                        if loc.nth(i).is_visible():
                            loc.nth(i).scroll_into_view_if_needed(timeout=3000)
                            pg.evaluate("()=>window.scrollBy(0,-160)"); state = 'found'; break
                    except Exception:
                        pass
                pg.wait_for_timeout(1500)
            pg.evaluate("()=>document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})")
            pg.screenshot(path=os.path.join(OUT, key + '.jpg'), type='jpeg', quality=80)
            print(key, state, flush=True)
        except Exception as e:
            print(key, 'ERR', str(e).splitlines()[0][:90], flush=True)
    b.close()
