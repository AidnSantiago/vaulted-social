#!/usr/bin/env python3
"""Graphic for pre-funding property inspection basics. Run from repo root: python3 tools/weeks/2026-11-30-property-inspection-pre-funding-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

PRICE, REPAIRS, LTV = 130000, 13500, 0.70

def gfx():
    p2 = PRICE - REPAIRS; l1 = round(PRICE * LTV); l2 = round(p2 * LTV)
    assert (p2, l1, l2) == (116500, 91000, 81550)
    body = '<div class="abs lbl" style="left:68px;top:290px">Worked example (illustrative)</div>'
    cols = [("Before the inspection", f"${PRICE:,} price", f"70% loan = ${l1:,}", 68),
            ("Inspection finds $13,500 of repairs", f"${p2:,} price", f"70% loan = ${l2:,}", 546)]
    for h, a, b, x in cols:
        body += (f'<div class="card" style="left:{x}px;top:326px;width:466px;height:158px">'
                 f'<div class="abs steel" style="left:24px;top:18px;font-size:18px;font-weight:700">{h}</div>'
                 f'<div class="abs mono gold" style="left:24px;top:56px;font-size:30px;white-space:nowrap">{a}</div>'
                 f'<div class="abs mono" style="left:24px;top:104px;font-size:24px;white-space:nowrap">{b}</div></div>')
    body += '<svg class="abs" style="left:524px;top:392px" width="29" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9A7B22" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    body += '<div class="abs lbl" style="left:68px;top:514px">What eyes on the property can show</div>'
    cards = [("Condition", "Structural, electrical or plumbing problems, mold or pests."),
             ("Unit status", "Occupied or vacant, checked against a current rent roll."),
             ("Cost to fix", "Findings can lead to renegotiating the terms of the deal.")]
    for i, (h, d) in enumerate(cards):
        x = 68 + i * 321
        body += (f'<div class="card" style="left:{x}px;top:548px;width:302px;height:170px"><div class="abs lbl" style="left:20px;top:18px">{h}</div>'
                 f'<div class="abs" style="left:20px;top:52px;width:262px;font-size:18px;line-height:26px">{d}</div></div>')
    body += ('<div class="panel" style="top:746px;height:92px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">TAKEAWAY</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:700px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
             'Eyes on the property can change the file before the money moves. Requirements vary by lender.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Look at the property,", "before the money moves",
                "What an inspection can add to the file before funding", body,
                "Sources: HardMoneyHome.com, Certified Home Inspections (2023-10-26); Fannie Mae Multifamily Guide 402.01 (page undated, accessed 2026-11-29). "
                "Illustrative figures. Arithmetic: 130,000 - 13,500 = 116,500; 70% x 130,000 = 91,000; 70% x 116,500 = 81,550.", 866)

PAGES = {"property-inspection-pre-funding-basics": ("images/2026-12-05/1727-fb-property-inspection-pre-funding-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
