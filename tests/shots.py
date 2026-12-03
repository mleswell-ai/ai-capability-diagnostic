import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
f=Path(sys.argv[1]).resolve().as_uri(); out=Path(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ("light","dark"):
        for w,h,tag in ((1280,900,"desk"),(390,844,"phone")):
            c=b.new_context(viewport={"width":w,"height":h},color_scheme=scheme); pg=c.new_page(); pg.goto(f)
            pg.screenshot(path=str(out/f"start-{tag}-{scheme}.png"),full_page=True)
            pg.evaluate("S.i=4;show('assess')"); pg.screenshot(path=str(out/f"b5-{tag}-{scheme}.png"),full_page=True)
            pg.evaluate("demoMode=true;show('results')"); pg.screenshot(path=str(out/f"results-{tag}-{scheme}.png"),full_page=True)
            pg.evaluate("show('team')"); pg.screenshot(path=str(out/f"team-{tag}-{scheme}.png"),full_page=True)
            c.close()
    c=b.new_context(viewport={"width":1280,"height":900}); pg=c.new_page(); pg.goto(f)
    pg.evaluate("S.i=3;show('assess')"); pg.click('#o0'); pg.click('#confs button[data-k="2"]'); pg.click('#submit')
    pg.screenshot(path=str(out/"b4-feedback-desk-light.png"),full_page=True)
    pg.evaluate("S.ans={};S.i=0;save();show('method')"); pg.screenshot(path=str(out/"method-desk-light.png"),full_page=True)
    b.close()
