#!/usr/bin/env python3
"""Graphic for cmbs-delinquency-nov-2026 (LinkedIn, Tue Dec 8, 2026 10:21 am ET). Run from repo root: python3 tools/weeks/2026-12-07-cmbs-delinquency-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

OVERALL = 7.73
ROWS = [("Office", 11.87, "11.87%", ""), ("Multifamily", 8.25, "8.25%", "up 16 bps"), ("Retail", 7.39, "7.39%", "up 18 bps"),
        ("Lodging", 5.94, "5.94%", "unchanged"), ("Industrial", 1.07, "1.07%", "")]
X0, MAXW = 270, 520
SC = MAXW / 11.87

def gfx():
    body = '<div class="abs lbl" style="left:68px;top:290px">CMBS loans 30 or more days delinquent, by property type, November 2026</div>'
    y0, step = 336, 62
    for i, (n, v, lab, note) in enumerate(ROWS):
        y = y0 + i * step
        gold = n == "Multifamily"
        col = "#C9A84C" if gold else "#5B7DAE"
        body += f'<div class="abs steel" style="left:68px;top:{y+8}px;font-size:20px;white-space:nowrap">{n}</div>'
        body += f'<div class="abs" style="left:{X0}px;top:{y}px;width:{v*SC:.0f}px;height:42px;border-radius:6px;background:{col}"></div>'
    lx = X0 + OVERALL * SC
    body += f'<div class="abs" style="left:{lx:.0f}px;top:{y0-12}px;width:0;height:{len(ROWS)*step+2}px;border-left:3px dashed #0B1F3A"></div>'
    for i, (n, v, lab, note) in enumerate(ROWS):
        y = y0 + i * step
        x = 830
        body += f'<div class="abs mono gold" style="left:{x:.0f}px;top:{y+8}px;font-size:22px;white-space:nowrap">{lab}</div>'
        if note:
            body += f'<div class="abs steel" style="left:{x+100:.0f}px;top:{y+11}px;font-size:17px;white-space:nowrap">{note}</div>'
    body += (f'<div class="abs mono" style="left:{lx-150:.0f}px;top:{y0+len(ROWS)*step+4}px;width:300px;text-align:center;font-size:18px;color:#0B1F3A;white-space:nowrap">'
             f'All CMBS: 7.73%, down 14 bps</div>')
    body += ('<div class="panel" style="top:760px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">SPLIT BY SECTOR</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:520px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can compare late loans by property type, not just one total.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "CMBS delinquency eased to 7.73%,", "but sectors differ widely",
                "Trepp CMBS delinquency rates, November 2026, published December 1 and 2",
                body,
                "Sources: Connect CRE, Trepp data (Dec 2, 2026); CRE Daily via Yahoo Finance, Trepp data (Dec 2, 2026); Yield PRO, Trepp data (Dec 2, 2026). "
                "Rates are CMBS loans 30 or more days delinquent. bps = basis points. CMBS is a different market from private loans.", 880)

PAGES = {"cmbs-delinquency-nov-2026": ("images/2026-12-08/1021-li-cmbs-delinquency-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
