#!/usr/bin/env python3
"""Graphic for Freddie Mac PMMS as of Dec 3 2026. Run from repo root: python3 tools/weeks/2026-12-07-pmms-dec3-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = 375000

def pm(p, r, n=360):
    i = r / 1200
    return p * i / (1 - (1 + i) ** -n)

def gfx():
    a, b = pm(P, 6.19), pm(P, 7.21)
    assert f"{a:,.0f}" == "2,294" and f"{b:,.0f}" == "2,548" and round(b - a) == 254
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative $375,000 exit refinance, 30 years, principal and interest</div>'
    def col(x, when, rate, pay, big):
        c = "gold" if big else ""
        bd = "border:2px solid #9A7B22;" if big else ""
        return (f'<div class="card" style="left:{x}px;top:332px;width:420px;height:300px;{bd}">'
                f'<div class="abs steel" style="left:28px;top:24px;font-size:20px">{when}</div>'
                f'<div class="abs mono {c}" style="left:28px;top:60px;font-size:60px">{rate}</div>'
                f'<div class="abs steel" style="left:28px;top:150px;font-size:18px">Monthly payment</div>'
                f'<div class="abs mono {c}" style="left:28px;top:182px;font-size:56px">${pay:,.0f}</div>'
                f'<div class="abs steel" style="left:28px;top:256px;font-size:16px">Freddie Mac 30-year fixed average</div></div>')
    body += col(68, "A year ago", "6.19%", a, False) + col(592, "As of December 3, 2026", "7.21%", b, True)
    body += ('<svg class="abs" style="left:506px;top:464px" width="68" height="36" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9A7B22" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    body += ('<div class="card" style="left:68px;top:662px;width:944px;height:100px"><div class="abs lbl" style="left:28px;top:14px">Difference</div>'
             '<div class="abs mono gold" style="left:28px;top:40px;font-size:36px">+$254 a month</div>'
             '<div class="abs steel" style="right:28px;top:0;height:100%;display:flex;align-items:center;font-size:19px;width:430px;line-height:26px">Week over week the rate is unchanged at 7.21%.</div></div>')
    body += ('<div class="panel" style="top:786px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">RE-RUN THE EXIT</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can re-run the exit payment at a current rate.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "The 30-year rate is 7.21%,", "unchanged from last week",
                "Freddie Mac weekly average, as of December 3, 2026", body,
                "Source: Freddie Mac Primary Mortgage Market Survey, as of Dec 3, 2026 (page undated, accessed 2026-12-06). Year-ago rate as printed on the page. "
                "Arithmetic: payment on $375,000 over 360 months: $2,294.33 at 6.19% vs $2,547.99 at 7.21%, difference $253.67. Loan illustrative.", 906)

PAGES = {"pmms-dec3-2026": ("images/2026-12-09/0856-fb-pmms-dec3-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
