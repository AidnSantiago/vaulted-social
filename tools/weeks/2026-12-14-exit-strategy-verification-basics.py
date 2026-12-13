#!/usr/bin/env python3
"""Graphic for exit strategy verification. Run from repo root: python3 tools/weeks/2026-12-14-exit-strategy-verification-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CARDS = [("Refinance", "Will the new loan, sized off the likely appraised value, cover the payoff plus closing costs?"),
         ("Sale", "Is the price built from closed sales, not asking prices or optimistic assumptions?"),
         ("Timeline", "Do rehab, marketing or lease&#8209;up, and closing all fit inside the loan term?")]

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Timeline test (illustrative, not to scale)</div>'
    b += ('<div class="abs steel" style="left:68px;top:318px;font-size:18px">Loan term</div>'
          '<div class="abs" style="left:68px;top:346px;width:944px;height:14px;border-radius:7px;background:#0B1F3A"></div>')
    segs = [("Rehab", 330, "#5B7DAE"), ("Sale or lease-up", 300, "#C9A84C"), ("Closing", 140, "#3F5470")]
    x = 68
    b += '<div class="abs steel" style="left:68px;top:380px;font-size:18px">What the exit needs</div>'
    for n, w, c in segs:
        b += (f'<div class="abs mono" style="left:{x}px;top:408px;width:{w-6}px;height:48px;border-radius:8px;background:{c};color:#F0EDE4;'
              f'display:flex;align-items:center;justify-content:center;font-size:17px">{n}</div>')
        x += w
    b += '<div class="abs mono" style="left:%dpx;top:408px;width:%dpx;height:48px;border-radius:8px;border:2px dashed #9C7F2B;color:#9C7F2B;display:flex;align-items:center;justify-content:center;font-size:17px">Cushion</div>' % (x, 68 + 944 - x)
    for i, (h, d) in enumerate(CARDS):
        cx = 68 + i * 321
        b += (f'<div class="card" style="left:{cx}px;top:500px;width:302px;height:196px"><div class="abs lbl" style="left:20px;top:18px">{h}</div>'
              f'<div class="abs" style="left:20px;top:52px;width:262px;font-size:19px;line-height:27px">{d}</div></div>')
    b += ('<div class="panel" style="top:732px;height:100px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px">STRESS IT</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'A lender can rerun the exit with slower timing, softer values and higher rates to see if it still works.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Three ways to test", "a borrower's exit plan",
                "Check it before the loan funds", b,
                "Sources: Funded Capital, Exit strategy underwriting: sale vs refinance (2026-10-26); BLC Lending, Bridge loan exit strategy (updated 2026-09-16). Timeline bar is illustrative; practices vary by lender.", 868)

PAGES = {"exit-strategy-verification-basics": ("images/2026-12-18/0800-fb-exit-strategy-verification-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
