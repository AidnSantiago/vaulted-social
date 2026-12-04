#!/usr/bin/env python3
"""Graphic for Census construction spending, October 2026. Run from repo root: python3 tools/weeks/2026-11-30-census-construction-spending-oct-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    after = 82 * 1.095
    assert f"{after:.1f}" == "89.8" and f"{100 - after:.1f}" == "10.2"
    body = '<div class="abs lbl" style="left:68px;top:290px">Private residential construction spending, October 2026</div>'
    body += ('<div class="card" style="left:68px;top:326px;width:458px;height:132px"><div class="abs steel" style="left:22px;top:16px;font-size:18px">Versus September</div>'
             '<div class="abs mono gold" style="left:22px;top:52px;font-size:52px">+3.1%</div></div>')
    body += ('<div class="card" style="left:554px;top:326px;width:458px;height:132px"><div class="abs steel" style="left:22px;top:16px;font-size:18px">Versus a year ago</div>'
             '<div class="abs mono" style="left:22px;top:52px;font-size:52px">-6.2%</div></div>')
    body += '<div class="abs lbl" style="left:68px;top:492px">Illustrative index: a rebound that stays below last year</div>'
    track = 944
    for y, name, v, col in [(526, "A year ago", 100, "#5B7DAE"), (606, "Last month", 82, "#9AA7B8"), (686, "After a 9.5% rise", after, "#C9A84C")]:
        wd = track * v / 100
        body += f'<div class="abs steel" style="left:68px;top:{y}px;font-size:18px">{name}</div>'
        body += f'<div class="abs" style="left:68px;top:{y+28}px;width:{wd:.0f}px;height:38px;border-radius:8px;background:{col}"></div>'
        body += f'<div class="abs mono" style="left:84px;top:{y+36}px;font-size:21px;color:#0B1F3A">{v:.1f}</div>'.replace("100.0", "100").replace("82.0", "82")
    body += ('<div class="panel" style="top:806px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">CHECK THE BASE</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can check which comparison a headline uses, last month or last year.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "Residential building is up 3.1%,", "yet 6.2% below a year ago",
                "Census construction spending, October 2026, released December 1",
                body,
                "Sources: U.S. Census Bureau, Monthly Construction Spending, October 2026 (Dec 1, 2026), residential $864.9 billion annual rate, +3.1% vs revised September $838.9 billion; "
                "NAHB Eye On Housing (Dec 2, 2026) for -6.2% vs a year ago and remodeling +9.5%, 10.3% below last year. Index is illustrative. Arithmetic: 82 x 1.095 = 89.8; 100 - 89.8 = 10.2.", 906)

PAGES = {"census-construction-spending-oct-2026": ("images/2026-12-06/1015-fb-census-construction-spending-oct-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
