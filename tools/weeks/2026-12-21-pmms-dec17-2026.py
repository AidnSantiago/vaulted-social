#!/usr/bin/env python3
"""Graphic for Freddie Mac PMMS as of Dec 17 2026. Run from repo root: python3 tools/weeks/2026-12-21-pmms-dec17-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = 250000

def pm(p, r, n=360):
    i = r / 1200
    return p * i / (1 - (1 + i) ** -n)

def gfx():
    a, b, c = pm(P, 6.21), pm(P, 7.15), pm(P, 7.23)
    assert f"{a:,.0f}" == "1,533" and f"{b:,.0f}" == "1,689" and round(b - a) == 156 and round(c - b) == 14
    def rc(x, when, rate, big):
        bd = "border:2px solid #9A7B22;" if big else ""
        cl = "gold" if big else ""
        return (f'<div class="card" style="left:{x}px;top:286px;width:296px;height:116px;{bd}">'
                f'<div class="abs steel" style="left:22px;top:16px;font-size:17px">{when}</div>'
                f'<div class="abs mono {cl}" style="left:22px;top:46px;font-size:44px">{rate}</div></div>')
    body = rc(68, "A year ago", "6.21%", False) + rc(392, "Last week", "7.23%", False) + rc(716, "As of Dec 17, 2026", "7.15%", True)
    body += '<div class="abs steel" style="left:68px;top:414px;font-size:17px">30-year fixed average. The 15-year averaged 6.55% as of Dec 17, 2026.</div>'
    body += '<div class="abs lbl" style="left:68px;top:468px">Illustrative $250,000 balance, 30 years, principal and interest</div>'
    track = 944
    w1 = track * a / b
    body += '<div class="abs steel" style="left:68px;top:506px;font-size:18px">Payment at 7.15%</div>'
    body += f'<div class="abs" style="left:68px;top:534px;width:{track}px;height:48px;border-radius:8px;background:#5B7DAE"></div>'
    body += '<div class="abs mono" style="left:86px;top:545px;font-size:22px;color:#FFFFFF">$1,689 a month</div>'
    body += '<div class="abs steel" style="left:68px;top:606px;font-size:18px">Payment at 6.21%</div>'
    body += f'<div class="abs" style="left:68px;top:634px;width:{w1:.0f}px;height:48px;border-radius:8px 0 0 8px;background:#C9A84C"></div>'
    body += '<div class="abs mono" style="left:86px;top:645px;font-size:22px;color:#0B1F3A">$1,533 a month</div>'
    body += (f'<div class="abs" style="left:{68 + w1:.0f}px;top:634px;width:{track - w1:.0f}px;height:48px;border-radius:0 8px 8px 0;'
             'border:2px dashed #9A7B22;border-left:none"></div>')
    body += '<div class="abs mono gold" style="right:68px;top:694px;white-space:nowrap;font-size:22px">about $156 more</div>'
    body += '<div class="abs steel" style="left:68px;top:700px;font-size:18px;width:600px">This week\'s drop from 7.23%: about $14 a month lower.</div>'
    body += ('<div class="panel" style="top:764px;height:96px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">RE-RUN THE EXIT</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can re-run the refinance at the current rate.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "Rates fell a bit, but a refinance", "still costs more than last year",
                "Freddie Mac weekly average, as of December 17, 2026", body,
                "Source: Freddie Mac Primary Mortgage Market Survey, as of Dec 17, 2026 (page undated, accessed 2026-12-20). "
                "Arithmetic: payment on $250,000 over 360 months = $1,532.80 at 6.21%, $1,688.52 at 7.15%, $1,702.05 at 7.23%. Balance illustrative.", 900)

PAGES = {"pmms-dec17-2026": ("images/2026-12-21/0842-fb-pmms-dec17-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
