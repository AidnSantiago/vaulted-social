#!/usr/bin/env python3
"""Graphic for Census/HUD new residential construction, November 2026. Run from repo root: python3 tools/weeks/2026-12-21-census-new-residential-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    lo, hi = round(-7.1 - 12.6, 1), round(-7.1 + 12.6, 1)
    assert (lo, hi) == (-19.7, 5.5)
    body = ""
    def card(x, big, cap, small):
        return (f'<div class="card" style="left:{x}px;top:290px;width:296px;height:150px">'
                f'<div class="abs mono gold" style="left:22px;top:20px;font-size:38px">{big}</div>'
                f'<div class="abs" style="left:22px;top:76px;font-size:19px;font-weight:700;width:260px">{cap}</div>'
                f'<div class="abs steel" style="left:22px;top:106px;font-size:16px;width:260px">{small}</div></div>')
    body += card(68, "1,191,000", "Total starts, Nov 2026", "down 7.1% from October")
    body += card(392, "786,000", "Single-family starts", "down 6.5% from October")
    body += card(716, "1,191,000", "Total permits, Nov 2026", "down 15.8% from Nov 2025")
    body += '<div class="abs lbl" style="left:68px;top:476px">Starts, change from October, with 90% range</div>'
    # axis -25 .. +10 over 944px
    a0, a1, W = -25.0, 10.0, 944
    X = lambda v: 68 + W * (v - a0) / (a1 - a0)
    body += f'<div class="abs" style="left:68px;top:560px;width:{W}px;height:44px;border-radius:8px;background:rgba(11,31,58,.10)"></div>'
    body += f'<div class="abs" style="left:{X(lo):.0f}px;top:560px;width:{X(hi)-X(lo):.0f}px;height:44px;border-radius:8px;background:rgba(201,168,76,.45);border:2px solid #9A7B22"></div>'
    body += f'<div class="abs" style="left:{X(0):.0f}px;top:540px;width:3px;height:84px;background:#0B1F3A"></div>'
    body += f'<div class="abs" style="left:{X(-7.1)-9:.0f}px;top:569px;width:26px;height:26px;border-radius:50%;background:#0B1F3A"></div>'
    body += f'<div class="abs mono" style="left:{X(0)-40:.0f}px;top:634px;font-size:20px;width:80px;text-align:center">0%</div>'
    body += f'<div class="abs mono gold" style="left:{X(lo)-50:.0f}px;top:634px;font-size:20px;width:100px;text-align:center">-19.7%</div>'
    body += f'<div class="abs mono gold" style="left:{X(hi)-50:.0f}px;top:634px;font-size:20px;width:100px;text-align:center">+5.5%</div>'
    body += f'<div class="abs mono" style="left:{X(-7.1)-45:.0f}px;top:518px;font-size:20px;width:90px;text-align:center">-7.1%</div>'
    body += '<div class="abs steel" style="left:68px;top:682px;font-size:18px;width:944px">The range spans zero, so the true change could be zero.</div>'
    body += ('<div class="panel" style="top:742px;height:100px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">ONE MONTH</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">A single month is a data point, not a trend. Lenders can read it alongside local permit activity.</div></div>')
    return page("light", "DATA POINT", "PRIVATE LENDING, EXPLAINED", "Housing starts fell 7.1% in", "November, within the margin",
                "Census Bureau and HUD, seasonally adjusted annual rates, released December 17, 2026", body,
                "Source: U.S. Census Bureau and HUD, New Residential Construction, November 2026 (released Dec 17, 2026); NAHB press release (Dec 17, 2026). "
                "Arithmetic: range = -7.1% -/+ 12.6% = -19.7% to +5.5%.", 900)

PAGES = {"census-new-residential-nov-2026": ("images/2026-12-22/0915-fb-census-new-residential-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
