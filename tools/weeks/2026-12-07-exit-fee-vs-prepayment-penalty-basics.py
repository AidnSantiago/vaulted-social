#!/usr/bin/env python3
"""Graphic for exit fee vs prepayment penalty. Run from repo root: python3 tools/weeks/2026-12-07-exit-fee-vs-prepayment-penalty-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOAN = 700000

def gfx():
    a = LOAN * 0.01; b = LOAN * 0.02
    assert a == 7000 and b == 14000
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative: two $700,000 loans, fee owed at payoff</div>'
    def card(x, cap, rule, m4, m12, c12):
        return (f'<div class="card" style="left:{x}px;top:332px;width:458px;height:330px">'
                f'<div class="abs lbl" style="left:24px;top:20px">{cap}</div>'
                f'<div class="abs steel" style="left:24px;top:52px;font-size:18px">{rule}</div>'
                f'<div class="abs steel" style="left:24px;top:118px;font-size:18px">Payoff at month 4</div>'
                f'<div class="abs mono" style="left:24px;top:144px;font-size:38px">{m4}</div>'
                f'<div class="abs steel" style="left:24px;top:214px;font-size:18px">Payoff at month 12</div>'
                f'<div class="abs mono" style="left:24px;top:240px;font-size:38px;color:{c12}">{m12}</div></div>')
    body += card(68, "Loan A: exit fee", "1 percent of the loan, due at payoff", "$7,000", "$7,000", "#0B1F3A")
    body += card(554, "Loan B: prepayment penalty", "2 percent if paid off in first 6 months", "$14,000", "$0", "#9C7F2B")
    body += ('<div class="abs mono" style="left:68px;top:690px;width:944px;text-align:center;font-size:22px">700,000 x 1% = <span class="gold">$7,000</span>   |   700,000 x 2% = <span class="gold">$14,000</span></div>')
    body += ('<div class="panel" style="top:742px;height:104px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">READ THE TERM SHEET</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Some agreements blend the two fees, so the term sheet shows which applies. Terms vary by lender.</div></div>')
    return page("light", "TERM SHEET", "PRIVATE LENDING, EXPLAINED", "Exit fee or prepayment penalty?", "Timing is the difference.",
                "An exit fee is generally due regardless of timing", body,
                "Sources: Flow Capital, Exit Fee (page undated, accessed 2026-12-06); Chase, Prepayment penalty (edited Aug 22, 2025). "
                "Arithmetic: 700,000 x 0.01 = 7,000; 700,000 x 0.02 = 14,000. Loan size, fee rates and six-month window are illustrative.", 880)

PAGES = {"exit-fee-vs-prepayment-penalty-basics": ("images/2026-12-13/1015-fb-exit-fee-vs-prepayment-penalty.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
