#!/usr/bin/env python3
"""Graphic for ATTOM Q3 2026 flipping report. Run from repo root: python3 tools/weeks/2026-12-14-flip-report-attom-q3-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    rows = [("Gross profit", "$65,000", "$44,589", 65000, 44589),
            ("Gross return", "25%", "15.8%", 25, 15.8),
            ("Days to resale", "162", "151", 162, 151)]
    body = ('<div class="abs steel" style="left:340px;top:292px;font-size:18px;font-weight:700">Q3 2025</div>'
            '<div class="abs gold" style="left:690px;top:292px;font-size:18px;font-weight:700">Q3 2026</div>')
    y = 330
    for lab, a, b, va, vb in rows:
        body += f'<div class="card" style="left:68px;top:{y}px;width:944px;height:104px"></div>'
        body += f'<div class="abs" style="left:92px;top:{y+39}px;font-size:22px;font-weight:700;width:230px;line-height:26px">{lab}</div>'
        body += f'<div class="abs mono steel" style="left:340px;top:{y+30}px;font-size:36px">{a}</div>'
        body += f'<div class="abs mono gold" style="left:690px;top:{y+30}px;font-size:36px">{b}</div>'
        body += f'<div class="abs" style="left:600px;top:{y+34}px;font-size:28px;color:#9A7B22">&rarr;</div>'
        y += 120
    body += ('<div class="panel" style="top:712px;height:104px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">BEFORE RENOVATION</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:560px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
             'Rehab, interest and selling costs can come out of the gross figure. Lenders can compare each deal to it.</div></div>')
    return page("light", "THE DATA", "PRIVATE LENDING, EXPLAINED", "Typical flip profit fell", "to $44,589 in Q3 2026",
                "ATTOM quarterly home flipping report, released December 10, 2026", body,
                "Source: ATTOM Q3 2026 U.S. Home Flipping Report, Dec 10, 2026. Typical flip gross profit and gross return are before renovation and other costs; days is the average from purchase to resale. Year-ago figures are Q3 2025 as stated in the same report.", 856)

PAGES = {"flip-report-attom-q3-2026": ("images/2026-12-17/1540-li-flip-report-attom-q3-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
