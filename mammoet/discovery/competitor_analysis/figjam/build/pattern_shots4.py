"""Sarens rental form: open it from the RENT button.  python3 build/pattern_shots4.py"""
import os
from playwright.sync_api import sync_playwright
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'shots', 'patterns')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':1440,'height':900}).new_page()
    try: pg.goto('https://www.sarens.com/services/equipment-rental-transport.htm',wait_until='networkidle',timeout=60000)
    except Exception: pass
    pg.wait_for_timeout(4000)
    pg.add_style_tag(content="#CybotCookiebotDialog,#CybotCookiebotDialogBodyUnderlay{display:none!important}")
    q=pg.locator("text=Do you know what type of equipment")
    print('visible before', q.first.is_visible() if q.count() else None)
    for sel in ["img[alt*='rent' i]","a:has(img[src*='rent' i])","a[href*='#rent' i]","[data-toggle='modal']","a:has-text('RENT')"]:
        el=pg.locator(sel)
        if el.count():
            try: el.first.click(timeout=3000); pg.wait_for_timeout(2500); print('clicked',sel); break
            except Exception as e: print('fail',sel)
    vis=q.first.is_visible() if q.count() else None; print('visible after',vis)
    if vis:
        q.first.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
        bb=q.first.bounding_box(); 
    pg.screenshot(path=os.path.join(OUT,'sar_2.jpg'),type='jpeg',quality=80)
    b.close()
