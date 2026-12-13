#!/usr/bin/env python3
"""Graphic for Dec 2026 FOMC decision. Run from repo root: python3 tools/weeks/2026-12-14-fomc-dec-2026-decision.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    bal, move = 360000, 0.0025
    yr = bal * move
    assert yr == 900 and yr / 12 == 75
    b = ""
    def rc(x, when, rng, big):
        bd = "border:2px solid #9A7B22;" if big else ""
        c = "gold" if big else ""
        return (f'<div class="card" style="left:{x}px;top:290px;width:462px;height:136px;{bd}">'
                f'<div class="abs steel" style="left:24px;top:18px;font-size:18px">{when}</div>'
                f'<div class="abs mono {c}" style="left:24px;top:56px;font-size:40px;white-space:nowrap">{rng}</div></div>')
    b += rc(68, "Held at the Oct 28, 2026 meeting", "3.75 to 4.00%", False)
    b += rc(550, "Raised on Dec 9, 2026 by 0.25 point", "4.00 to 4.25%", True)
    b += '<div class="abs lbl" style="left:68px;top:462px">Federal funds target range, then your loan</div>'
    def step(x, n, t, d):
        return (f'<div class="card" style="left:{x}px;top:496px;width:296px;height:168px">'
                f'<div class="abs mono gold" style="left:22px;top:16px;font-size:22px">{n}</div>'
                f'<div class="abs" style="left:22px;top:52px;width:252px;font-size:21px;line-height:26px;font-weight:700">{t}</div>'
                f'<div class="abs steel" style="left:22px;top:112px;width:252px;font-size:16px;line-height:21px">{d}</div></div>')
    b += step(68, "1", "Fed sets a target", "The FOMC sets the federal funds target range.")
    b += step(392, "2", "Banks set prime", "Prime is determined by individual banks.")
    b += step(716, "3", "Your note reads", "Lenders can check its index and adjustment terms.")
    b += ('<div class="panel" style="top:704px;height:104px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;line-height:28px">0.25 pt on $360,000<br>= $900 a year</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:560px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">That is $75 a month interest only, if the loan rate moves by the same 0.25 point. Illustrative.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "The Fed raised its target range", "prime is still set by banks",
                "Federal Reserve FOMC statement, December 9, 2026", b,
                "Sources: Federal Reserve Board FOMC statements, Oct 28, 2026 and Dec 9, 2026; Federal Reserve FAQ on the prime rate (last update Aug 2, 2013); FRED Bank Prime Loan Rate series (page undated, accessed 2026-12-13). "
                "Arithmetic: $360,000 x 0.0025 = $900 a year, $75 a month. Balance and loan illustrative.", 880)

PAGES = {"fomc-dec-2026-decision": ("images/2026-12-15/1021-li-fomc-dec-2026-decision.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
