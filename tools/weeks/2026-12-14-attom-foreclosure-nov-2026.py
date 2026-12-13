#!/usr/bin/env python3
"""Graphic for ATTOM foreclosure timelines (mid-year 2026 report). Run from repo root: python3 tools/weeks/2026-12-14-attom-foreclosure-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    ratio = 3491 / 155
    assert round(ratio, 1) == 22.5
    track = 944
    rows = [("Texas, shortest", 155, "#5B7DAE"), ("U.S. average", 563, "#C9A84C"), ("Louisiana, longest", 3491, "#0B1F3A")]
    b = '<div class="abs lbl" style="left:68px;top:290px">Average days in foreclosure, homes foreclosed in Q2 2026</div>'
    y = 326
    for name, v, col in rows:
        w = track * v / 3491
        b += f'<div class="abs steel" style="left:68px;top:{y}px;font-size:19px">{name}</div>'
        b += f'<div class="abs" style="left:68px;top:{y+30}px;width:{track}px;height:44px;border-radius:8px;background:rgba(11,31,58,.08)"></div>'
        b += f'<div class="abs" style="left:68px;top:{y+30}px;width:{w:.0f}px;height:44px;border-radius:8px;background:{col}"></div>'
        if v == 3491:
            b += f'<div class="abs mono" style="right:88px;top:{y+41}px;font-size:23px;color:#F0EDE4">{v:,} days</div>'
        else:
            b += f'<div class="abs mono" style="left:{68+w+14:.0f}px;top:{y+41}px;font-size:23px;color:#0B1F3A">{v:,} days</div>'
        y += 102
    b += ('<div class="card" style="left:68px;top:640px;width:458px;height:130px"><div class="abs lbl" style="left:22px;top:18px">Spread</div>'
          '<div class="abs mono gold" style="left:22px;top:46px;font-size:40px">22.5x</div>'
          '<div class="abs steel" style="left:150px;top:46px;width:290px;font-size:17px;line-height:24px">Louisiana days divided by Texas days</div></div>')
    b += ('<div class="card" style="left:554px;top:640px;width:458px;height:130px"><div class="abs lbl" style="left:22px;top:18px">National level</div>'
          '<div class="abs" style="left:22px;top:48px;width:414px;font-size:19px;line-height:27px">563 days is the lowest level since 2013.</div></div>')
    b += ('<div class="panel" style="top:794px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">CHECK THE STATE</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:620px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can check the timeline for the collateral state, not the national average.</div></div>')
    return page("light", "DATA", "PRIVATE LENDING, EXPLAINED", "Foreclosure averages 563 days,", "but states range 155 to 3,491",
                "ATTOM mid-year 2026 foreclosure report, Q2 2026 completed foreclosures", b,
                "Source: ATTOM, Foreclosure Activity Posts Annual Increase in First Half of 2026 (published 2026-07-16). Arithmetic: 3,491 / 155 = 22.5. "
                "Bars scaled to 3,491 days.", 906)

PAGES = {"attom-foreclosure-nov-2026": ("images/2026-12-15/0915-fb-attom-foreclosure-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
