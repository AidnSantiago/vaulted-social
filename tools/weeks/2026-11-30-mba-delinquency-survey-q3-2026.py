#!/usr/bin/env python3
"""Graphic for MBA National Delinquency Survey Q3 2026. Run from repo root: python3 tools/weeks/2026-11-30-mba-delinquency-survey-q3-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# (label, now, change vs a year ago in bps)
ROWS = [("Conventional", 2.73, 11), ("VA", 5.00, 50), ("FHA", 11.74, 96)]

def gfx():
    ago = {n: round(v - b / 100, 2) for n, v, b in ROWS}
    assert ago == {"Conventional": 2.62, "VA": 4.5, "FHA": 10.78} and round(4.42 - 0.43, 2) == 3.99
    body = ('<div class="abs lbl" style="left:68px;top:290px">Delinquency rate by loan type, percent of loans</div>')
    X0, S, H = 250, 56, 30
    y = 326
    for n, v, b in ROWS:
        o = ago[n]
        body += (f'<div class="abs" style="left:68px;top:{y}px;height:{2*H+8}px;width:170px;display:flex;flex-direction:column;justify-content:center">'
                 f'<div style="font-size:22px;font-weight:700">{n}</div><div class="steel" style="font-size:15px">up {b} bps in a year</div></div>')
        body += (f'<div class="abs" style="left:{X0}px;top:{y}px;width:{o*S:.0f}px;height:{H}px;border-radius:0 6px 6px 0;background:#5B7DAE;'
                 f'display:flex;align-items:center;justify-content:flex-end;padding-right:10px;color:#fff;font-size:15px;font-weight:700;font-family:DejaVu Sans Mono,monospace;min-width:70px">{o:.2f}</div>')
        body += (f'<div class="abs" style="left:{X0}px;top:{y+H+8}px;width:{v*S:.0f}px;height:{H}px;border-radius:0 6px 6px 0;background:#C9A84C;'
                 f'display:flex;align-items:center;justify-content:flex-end;padding-right:10px;color:#0B1F3A;font-size:15px;font-weight:700;font-family:DejaVu Sans Mono,monospace;min-width:70px">{v:.2f}</div>')
        y += 2 * H + 8 + 22
    body += ('<div class="abs steel" style="left:250px;top:590px;font-size:15px">'
             '<span style="display:inline-block;width:14px;height:14px;background:#5B7DAE;border-radius:3px;margin-right:8px;vertical-align:-2px"></span>Q3 2025 (arithmetic) '
             '<span style="display:inline-block;width:14px;height:14px;background:#C9A84C;border-radius:3px;margin:0 8px 0 24px;vertical-align:-2px"></span>Q3 2026</div>')
    cards = [("4.42%", "all loans, past due", "up 43 bps in a year (3.99%)"),
             ("2.12%", "90+ days late or in foreclosure", "up 51 bps in a year, 5th straight rise"),
             ("0.71%", "loans in foreclosure", "up 21 bps in a year")]
    for i, (big, cap, sm) in enumerate(cards):
        x = 68 + i * 321
        body += (f'<div class="card" style="left:{x}px;top:634px;width:302px;height:140px"><div class="abs mono gold" style="left:20px;top:14px;font-size:34px">{big}</div>'
                 f'<div class="abs" style="left:20px;top:62px;width:262px;font-size:17px;line-height:22px;font-weight:700">{cap}</div>'
                 f'<div class="abs steel" style="left:20px;top:108px;width:262px;font-size:14px">{sm}</div></div>')
    body += ('<div class="panel" style="top:796px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">READ THE SPLIT</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">A national survey is context. Compare it with your own late-payment buckets.</div></div>')
    return page("light", "MARKET DATA", "PRIVATE LENDING, EXPLAINED", "Delinquencies rose in Q3,", "and FHA is at 11.74%",
                "MBA National Delinquency Survey, third quarter 2026", body,
                "Source: Mortgage Bankers Association, Mortgage Delinquencies Increase in the Third Quarter of 2026 (Nov 19, 2026); HousingWire (Nov 19, 2026). "
                "One-to-four-unit residential mortgages, seasonally adjusted (90+ days and foreclosure: not seasonally adjusted). Q3 2025 bars are arithmetic: 2.73-0.11=2.62; 5.00-0.50=4.50; 11.74-0.96=10.78; 4.42-0.43=3.99. bps = basis points.", 900)

PAGES = {"mba-delinquency-survey-q3-2026": ("images/2026-11-30/1134-li-mba-delinquency-survey-q3-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
