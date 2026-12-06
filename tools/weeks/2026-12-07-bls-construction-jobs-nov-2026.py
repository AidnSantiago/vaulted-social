#!/usr/bin/env python3
"""Graphic for bls-construction-jobs-nov-2026 (Facebook, Tue Dec 8, 2026 9:15 am ET). Run from repo root: python3 tools/weeks/2026-12-07-bls-construction-jobs-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

SPEC, BLDG = 3400, 300   # BLS Table B-1 seasonally adjusted change, thousands: -3.4 and -0.3
assert SPEC + BLDG == 3700

def gfx():
    body = '<div class="abs lbl" style="left:68px;top:290px">Change in jobs, November 2026</div>'
    body += ('<div class="card" style="left:68px;top:326px;width:458px;height:118px"><div class="abs steel" style="left:22px;top:14px;font-size:18px">Residential, November</div>'
             '<div class="abs mono" style="left:22px;top:46px;font-size:46px">-3,700</div></div>')
    body += ('<div class="card" style="left:554px;top:326px;width:458px;height:118px"><div class="abs steel" style="left:22px;top:14px;font-size:18px">Residential, last 12 months, net</div>'
             '<div class="abs mono" style="left:22px;top:46px;font-size:46px">-35,300</div></div>')
    zero, sc = 540, 380 / 8000
    rows = [("All construction", 8000, "+8,000", "#5B7DAE"), ("Residential", -3700, "-3,700", "#C9A84C"),
            ("Specialty trade contractors", -SPEC, "-3,400", "#C9A84C"), ("Builders and remodelers", -BLDG, "-300", "#C9A84C")]
    y = 480
    body += f'<div class="abs" style="left:{zero}px;top:{y-6}px;width:2px;height:{len(rows)*58+6}px;background:#0B1F3A"></div>'
    for name, v, lab, col in rows:
        w = max(abs(v) * sc, 6)
        left = zero + 2 if v > 0 else zero - w
        body += f'<div class="abs steel" style="left:68px;top:{y+9}px;font-size:18px;white-space:nowrap">{name}</div>'
        body += f'<div class="abs" style="left:{left:.0f}px;top:{y}px;width:{w:.0f}px;height:38px;border-radius:6px;background:{col}"></div>'
        lx = zero + 2 + w + 14 if v > 0 else zero + 14
        body += f'<div class="abs mono gold" style="left:{lx:.0f}px;top:{y+7}px;font-size:21px;white-space:nowrap">{lab}</div>'
        y += 58
    body += ('<div class="abs steel" style="left:68px;top:726px;width:944px;font-size:17px;line-height:24px">'
             'Residential construction employs about 3.3 million people. November figures are preliminary.</div>')
    body += ('<div class="panel" style="top:774px;height:96px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">CREWS = SCHEDULE</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:560px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can ask each contractor how many crews are free and when work can start.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "Residential construction", "lost 3,700 jobs in November",
                "BLS Employment Situation, November 2026, released December 4",
                body,
                "Sources: BLS Employment Situation, Nov 2026, Table B-1, preliminary (Dec 4, 2026); NAHB Eye On Housing, Jing Fu (Dec 4, 2026), -3,700 and -35,300; "
                "AGC (Dec 4, 2026), +8,000. Arithmetic: 3,400 + 300 = 3,700 (rounded BLS figures, in thousands).", 900)

PAGES = {"bls-construction-jobs-nov-2026": ("images/2026-12-08/0915-fb-bls-construction-jobs-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
