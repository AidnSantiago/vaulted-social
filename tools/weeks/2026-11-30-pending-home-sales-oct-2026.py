#!/usr/bin/env python3
"""Graphic for NAR Pending Home Sales Index, October 2026. Run from repo root: python3 tools/weeks/2026-11-30-pending-home-sales-oct-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOAN, ARV, SALE = 160000, 250000, 230000

def gfx():
    a, b = LOAN / ARV * 100, LOAN / SALE * 100
    assert f"{a:.0f}" == "64" and f"{b:.1f}" == "69.6"
    body = '<div class="abs lbl" style="left:68px;top:290px">NAR Pending Home Sales Index, October 2026</div>'
    def sc(x, big, cap, sub, gold=False):
        col = "gold" if gold else ""
        return (f'<div class="card" style="left:{x}px;top:326px;width:300px;height:140px"><div class="abs mono {col}" style="left:22px;top:18px;font-size:50px">{big}</div>'
                f'<div class="abs" style="left:22px;top:84px;font-size:20px;font-weight:700">{cap}</div>'
                f'<div class="abs steel" style="left:22px;top:110px;font-size:15px">{sub}</div></div>')
    body += sc(68, "63.0", "Index level", "100 = 2001 average", True) + sc(394, "-4.7%", "From September", "month over month") + sc(720, "-16.7%", "From a year earlier", "year over year")
    body += '<div class="abs lbl" style="left:68px;top:500px">Illustrative: $160,000 loan, $250,000 ARV exit</div>'
    for y, name, v, col, txt in [(534, "Sale at ARV, $250,000", a, "#C9A84C", f"{a:.0f}%"), (614, "Sale at $230,000", b, "#5B7DAE", f"{b:.1f}%")]:
        wd = 944 * v / 100
        body += f'<div class="abs steel" style="left:68px;top:{y}px;font-size:18px">{name}: loan as a share of sale price</div>'
        body += f'<div class="abs" style="left:68px;top:{y+28}px;width:944px;height:38px;border-radius:8px;background:rgba(11,31,58,.10)"></div>'
        body += f'<div class="abs" style="left:68px;top:{y+28}px;width:{wd:.0f}px;height:38px;border-radius:8px;background:{col}"></div>'
        body += f'<div class="abs mono" style="left:84px;top:{y+36}px;font-size:21px;color:#0B1F3A">{txt}</div>'
    body += ('<div class="card" style="left:68px;top:714px;width:944px;height:96px"><div class="abs lbl" style="left:22px;top:16px">What a pending sale is</div>'
             '<div class="abs" style="left:22px;top:44px;width:900px;font-size:19px;line-height:27px">A signed contract that has not closed. NAR says closing usually follows within one or two months.</div></div>')
    body += ('<div class="panel" style="top:826px;height:70px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">STRESS THE EXIT</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can re-run the loan against a lower sale price.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "Pending sales fell 4.7%,", "to an index of 63.0",
                "NAR report released November 18, 2026", body,
                "Source: National Association of REALTORS, Pending Home Sales, October 2026 (Nov 18, 2026). Loan, ARV and $230,000 sale price are illustrative. "
                "Arithmetic: 160,000 / 250,000 = 64%; 160,000 / 230,000 = 69.6%.", 928)

PAGES = {"pending-home-sales-oct-2026": ("images/2026-12-02/0856-fb-pending-home-sales-oct-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
