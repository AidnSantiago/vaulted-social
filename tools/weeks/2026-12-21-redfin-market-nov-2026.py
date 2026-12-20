#!/usr/bin/env python3
"""Graphic for Redfin November 2026 market data. Run from repo root: python3 tools/weeks/2026-12-21-redfin-market-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def bar(y, label, pct, color):
    track = 492
    w = track * pct / 100
    return (f'<div class="abs" style="left:520px;top:{y}px;font-size:19px;font-weight:700">{label}</div>'
            f'<div class="abs" style="left:520px;top:{y+34}px;width:{track}px;height:44px;border-radius:8px;background:rgba(11,31,58,.10)"></div>'
            f'<div class="abs" style="left:520px;top:{y+34}px;width:{w:.0f}px;height:44px;border-radius:8px;background:{color}"></div>'
            f'<div class="abs mono" style="left:{536 if pct > 30 else 520 + w + 14:.0f}px;top:{y+43}px;font-size:22px;color:#0B1F3A">{pct}%</div>')

def gfx():
    body = '<div class="abs lbl" style="left:68px;top:284px">Redfin, national, November 2026</div>'
    body += ('<div class="card" style="left:68px;top:322px;width:420px;height:300px">'
             '<div class="abs mono gold" style="left:30px;top:40px;font-size:96px;line-height:100px">52</div>'
             '<div class="abs" style="left:30px;top:150px;font-size:26px;font-weight:700">days</div>'
             '<div class="abs steel" style="left:30px;top:196px;width:360px;font-size:19px;line-height:26px">'
             'The typical home that went under contract in November. The longest span in six years.</div></div>')
    body += bar(322, "Sold below original asking price", 61.7, "#C9A84C")
    body += bar(442, "Agreements that fell through", 14.4, "#5B7DAE")
    body += ('<div class="abs steel" style="left:520px;top:548px;width:492px;font-size:17px;line-height:24px">'
             'Share of homes sold in November, and share of agreements signed in November.</div>')
    body += ('<div class="panel" style="top:664px;height:130px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">LOCAL BEATS NATIONAL</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:540px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
             'Lenders can compare a loan\'s planned sale timeline with local days on market. Local markets vary.</div></div>')
    return page("light", "THE DATA", "PRIVATE LENDING, EXPLAINED", "Typical time to contract: 52 days", "in November 2026",
                "Redfin national housing data, released December 8, 2026", body,
                "Source: Redfin, Home Prices Slip as Sales Fall to Lowest Level in Over a Decade, December 8, 2026 (national, November 2026 data). "
                "52 days is the typical home that went under contract in November. Local markets vary.", 840)

PAGES = {"redfin-market-nov-2026": ("images/2026-12-27/1015-fb-redfin-market-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
