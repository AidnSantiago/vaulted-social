#!/usr/bin/env python3
"""Graphic for Freddie Mac PMMS as of Nov 25 2026. Run from repo root: python3 tools/weeks/2026-11-30-pmms-nov25-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = 300000

def pm(p, r, n=360):
    i = r / 1200
    return p * i / (1 - (1 + i) ** -n)

def gfx():
    a, b, c, w = pm(P, 6.23), pm(P, 7.21), pm(P, 7.28), 0
    assert f"{a:,.0f}" == "1,843" and f"{b:,.0f}" == "2,038" and round(b - a) == 195 and round(c - b) == 14
    body = '<div class="abs lbl" style="left:68px;top:290px">Freddie Mac 30-year fixed, weekly average</div>'
    def rc(x, name, val, big=False):
        col = "gold" if big else ""
        return (f'<div class="card" style="left:{x}px;top:326px;width:300px;height:132px"><div class="abs steel" style="left:22px;top:16px;font-size:18px">{name}</div>'
                f'<div class="abs mono {col}" style="left:22px;top:52px;font-size:52px">{val}</div></div>')
    body += rc(68, "Year ago", "6.23%") + rc(394, "Last week", "7.28%") + rc(720, "As of Nov 25, 2026", "7.21%", True)
    body += '<div class="abs lbl" style="left:68px;top:492px">Illustrative $300,000 loan, 30 years, monthly principal and interest</div>'
    track = 944; mx = 2200
    for y, name, v, col in [(526, "At 6.23%", a, "#5B7DAE"), (606, "At 7.21%", b, "#C9A84C")]:
        wd = track * v / mx
        body += f'<div class="abs steel" style="left:68px;top:{y}px;font-size:18px">{name}</div>'
        body += f'<div class="abs" style="left:68px;top:{y+28}px;width:{wd:.0f}px;height:38px;border-radius:8px;background:{col}"></div>'
        body += f'<div class="abs mono" style="left:84px;top:{y+36}px;font-size:21px;color:#0B1F3A">${v:,.0f}</div>'
    body += ('<div class="card" style="left:68px;top:692px;width:458px;height:100px"><div class="abs lbl" style="left:22px;top:16px">Versus a year ago</div>'
             '<div class="abs mono gold" style="left:22px;top:44px;font-size:34px">+$195 a month</div></div>')
    body += ('<div class="card" style="left:554px;top:692px;width:458px;height:100px"><div class="abs lbl" style="left:22px;top:16px">Versus last week</div>'
             '<div class="abs mono" style="left:22px;top:44px;font-size:34px">-$14 a month</div></div>')
    body += ('<div class="panel" style="top:806px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">NOT A FORECAST</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can re-run the exit refinance payment at a current rate. Actual rates vary.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "The 30-year rate is 7.21%,", "down from 7.28% last week",
                "Freddie Mac weekly average, as of November 25, 2026", body,
                "Source: Freddie Mac Primary Mortgage Market Survey, as of Nov 25, 2026 (page undated, accessed 2026-11-29). Last week and a year ago as printed on the page. "
                "Arithmetic: payment on $300,000 over 360 months: $1,843.25 at 6.23% vs $2,038.40 at 7.21%, difference $195.14; $2,052.64 at 7.28%, difference $14.24. Loan illustrative.", 906)

PAGES = {"pmms-nov25-2026": ("images/2026-11-30/0842-fb-pmms-nov25-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
