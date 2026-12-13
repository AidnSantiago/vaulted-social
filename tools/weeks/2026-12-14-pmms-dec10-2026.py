#!/usr/bin/env python3
"""Graphic for Freddie Mac PMMS as of Dec 10 2026. Run from repo root: python3 tools/weeks/2026-12-14-pmms-dec10-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = 350000

def pm(p, r, n=360):
    i = r / 1200
    return p * i / (1 - (1 + i) ** -n)

def supported(pay, r, n=360):
    i = r / 1200
    return pay * (1 - (1 + i) ** -n) / i

def gfx():
    pay = pm(P, 6.22)
    sup = supported(pay, 7.23)
    gap = P - sup
    assert f"{pay:,.0f}" == "2,148" and round(sup, -2) == 315500 and round(gap, -2) == 34500
    body = ""
    def rc(x, when, rate, big):
        bd = "border:2px solid #9A7B22;" if big else ""
        c = "gold" if big else ""
        return (f'<div class="card" style="left:{x}px;top:286px;width:296px;height:116px;{bd}">'
                f'<div class="abs steel" style="left:22px;top:16px;font-size:17px">{when}</div>'
                f'<div class="abs mono {c}" style="left:22px;top:46px;font-size:44px">{rate}</div></div>')
    body += rc(68, "A year ago", "6.22%", False) + rc(392, "Last week", "7.21%", False) + rc(716, "As of Dec 10, 2026", "7.23%", True)
    body += '<div class="abs lbl" style="left:68px;top:436px">Illustrative refinance, 30 years, principal and interest</div>'
    track = 944
    w2 = track * sup / P
    body += '<div class="abs steel" style="left:68px;top:474px;font-size:18px">Refinance needed</div>'
    body += f'<div class="abs" style="left:68px;top:502px;width:{track}px;height:48px;border-radius:8px;background:#5B7DAE"></div>'
    body += '<div class="abs mono" style="left:86px;top:513px;font-size:22px;color:#FFFFFF">$350,000</div>'
    body += '<div class="abs steel" style="left:68px;top:574px;font-size:18px">What a $2,148 payment supports at 7.23%</div>'
    body += f'<div class="abs" style="left:68px;top:602px;width:{w2:.0f}px;height:48px;border-radius:8px 0 0 8px;background:#C9A84C"></div>'
    body += '<div class="abs mono" style="left:86px;top:613px;font-size:22px;color:#0B1F3A">$315,500</div>'
    body += (f'<div class="abs" style="left:{68 + w2:.0f}px;top:602px;width:{track - w2:.0f}px;height:48px;border-radius:0 8px 8px 0;'
             'border:2px dashed #9A7B22;border-left:none"></div>')
    body += '<div class="abs mono gold" style="right:68px;top:662px;white-space:nowrap;font-size:22px">gap $34,500</div>'
    body += '<div class="abs steel" style="left:68px;top:700px;font-size:18px;width:700px">$2,148 a month is the payment on $350,000 at 6.22%.</div>'
    body += ('<div class="panel" style="top:752px;height:96px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">RE-RUN THE EXIT</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can re-run the exit at the current rate.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "A higher 30-year rate shrinks", "the refinance a payment covers",
                "Freddie Mac weekly average, as of December 10, 2026", body,
                "Source: Freddie Mac Primary Mortgage Market Survey, as of Dec 10, 2026 (page undated, accessed 2026-12-13); release dated Dec 10, 2026 (GlobeNewswire). "
                "Arithmetic: payment on $350,000 over 360 months at 6.22% = $2,148.19; that payment supports $315,529 at 7.23%; gap $34,471. Loan and borrower illustrative.", 890)

PAGES = {"pmms-dec10-2026": ("images/2026-12-14/0842-fb-pmms-dec10-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
