#!/usr/bin/env python3
"""Graphic for Realtor.com October 2026 inventory (Facebook, Sat Dec 5, 2026 9:32 am ET).
Run from repo root: python3 tools/weeks/2026-11-30-realtor-inventory-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def cards(top, items, h=150):
    b = ""
    for i, (hd, big, d) in enumerate(items):
        x = 68 + i * 321
        b += (f'<div class="card" style="left:{x}px;top:{top}px;width:302px;height:{h}px"><div class="abs lbl" style="left:20px;top:16px;font-size:12.5px;letter-spacing:.1em">{hd}</div>'
              f'<div class="abs mono gold" style="left:20px;top:50px;font-size:36px">{big}</div><div class="abs steel" style="left:20px;top:104px;font-size:18px">{d}</div></div>')
    return b

def gfx():
    m = 230000 * 0.12 / 12
    assert f"{m:,.0f}" == "2,300" and f"{3*m:,.0f}" == "6,900"
    body = '<div class="abs lbl" style="left:68px;top:290px">Realtor.com, October 2026, U.S.</div>'
    body += cards(326, [("Active listings", "1,183,500", "up 7.4% from a year earlier"),
                        ("Listings with a price cut", "20.5%", "share of active listings"),
                        ("Homes under contract", "-10.5%", "change from a year earlier")])
    body += '<div class="abs lbl" style="left:68px;top:502px">What a longer exit can cost in interest</div>'
    body += cards(538, [("One month, illustrative", "$2,300", "$230,000 at 12% interest-only"),
                        ("A 90 day hold", "$6,900", "3 months x $2,300"),
                        ("Each extra 30 days", "+$2,300", "added interest carry")])
    body += ('<div class="panel" style="top:722px;height:96px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">THE TAKEAWAY</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
             'National data is context. Lenders can stress test a longer hold.</div></div>')
    return page("light", "NEW DATA", "PRIVATE LENDING, EXPLAINED", "Active listings rose 7.4%", "A flip exit may face more rivals",
                "Realtor.com October 2026 report, published November 4, 2026", body,
                "Source: Realtor.com October 2026 Housing Report (PR Newswire, Nov 4, 2026); Mortgage Professional America (Nov 4, 2026). "
                "Interest: $230,000 x 12% / 12 = $2,300; x 3 = $6,900 (illustrative loan). National figures; local markets vary.", 846)

PAGES = {"realtor-inventory-nov-2026": ("images/2026-12-05/0932-fb-realtor-inventory-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
