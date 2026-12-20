#!/usr/bin/env python3
"""Graphic for NAR existing-home sales, November 2026. Run from repo root: python3 tools/weeks/2026-12-21-nar-existing-home-sales-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    def card(x, y, big, cap, small):
        return (f'<div class="card" style="left:{x}px;top:{y}px;width:458px;height:176px">'
                f'<div class="abs mono gold" style="left:26px;top:20px;font-size:50px">{big}</div>'
                f'<div class="abs" style="left:26px;top:88px;font-size:21px;font-weight:700">{cap}</div>'
                f'<div class="abs steel" style="left:26px;top:124px;width:410px;font-size:17px;line-height:24px">{small}</div></div>')
    body = '<div class="abs lbl" style="left:68px;top:284px">NAR existing-home sales, November 2026</div>'
    body += card(68, 322, "39 days", "Median time on market", "The clock after a home is listed")
    body += card(554, 322, "5.2 months", "Supply of unsold homes", "1.50 million units of inventory")
    body += card(68, 522, "3.49 million", "Annual sales rate", "Seasonally adjusted, down 6.2% from October")
    body += card(554, 522, "$409,400", "Median existing-home price", "All housing types, national")
    body += ('<div class="panel" style="top:726px;height:112px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">LOCAL BEATS NATIONAL</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:560px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
             'Lenders can compare a flip exit plan with local days on market, not only the national figure.</div></div>')
    return page("light", "THE DATA", "PRIVATE LENDING, EXPLAINED", "Median time on market: 39 days", "in November 2026",
                "National Association of Realtors, released December 9, 2026", body,
                "Source: NAR, Existing-Home Sales Decreased 6.2% Month-Over-Month in November, December 9, 2026. Sales rate also reported by StockAnalysis, December 9, 2026. "
                "National figures; local markets vary.", 880)

PAGES = {"nar-existing-home-sales-nov-2026": ("images/2026-12-23/0856-fb-nar-existing-home-sales-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
