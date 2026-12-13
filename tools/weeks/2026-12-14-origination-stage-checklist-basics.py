#!/usr/bin/env python3
"""Graphic for origination stage checklist. Run from repo root: python3 tools/weeks/2026-12-14-origination-stage-checklist-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

STAGES = [("Inquiry", "Address, purchase price, rehab estimate, ARV estimate, exit strategy"),
          ("Documents", "Purchase contract, itemized rehab budget with contractor bids, photos"),
          ("Valuation", "An appraisal or a broker price opinion may be ordered"),
          ("Term sheet", "Rate, points, fees, draw schedule, loan term"),
          ("Closing", "Happens with title or an attorney")]

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">What can be confirmed at each stage</div>'
    y, h, gap = 320, 88, 12
    for i, (n, d) in enumerate(STAGES):
        t = y + i * (h + gap)
        b += (f'<div class="card" style="left:68px;top:{t}px;width:944px;height:{h}px">'
              f'<div class="abs mono" style="left:22px;top:{(h-44)//2}px;width:44px;height:44px;border-radius:50%;background:#C9A84C;color:#0B1F3A;display:flex;align-items:center;justify-content:center;font-size:22px">{i+1}</div>'
              f'<div class="abs" style="left:92px;top:0;height:100%;width:200px;display:flex;align-items:center;font-size:24px;font-weight:700">{n}</div>'
              f'<div class="abs steel" style="left:300px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:19px;line-height:26px">{d}</div></div>')
    b += ('<div class="panel" style="top:850px;height:70px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px">ONE CHECKLIST PER STAGE</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:540px;display:flex;align-items:center;font-size:18px;line-height:24px;color:#3F5470">Stages and requirements vary by lender and by state.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Five stages from inquiry", "to funded loan",
                "What a lender can confirm at each one", b,
                "Sources: Nav, How do hard money loans work (published 2025-05-28, updated 2026-11-30); Gap Funded via BiggerPockets, step-by-step hard money guide (page undated, accessed 2026-12-13). Stage list is a summary; actual stages vary.", 940)

PAGES = {"origination-stage-checklist-basics": ("images/2026-12-16/1247-fb-origination-stage-checklist-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
