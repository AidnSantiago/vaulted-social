#!/usr/bin/env python3
"""Graphic for assumption vs novation basics. Run from repo root: python3 tools/weeks/2026-11-30-assumption-vs-novation-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    body = ('<div class="card" style="left:68px;top:290px;width:944px;height:120px">'
            '<div class="abs lbl" style="left:24px;top:16px">Illustrative loan being handed off</div>'
            '<div class="abs mono gold" style="left:24px;top:48px;font-size:40px;white-space:nowrap">$270,000 &middot; 8 percent</div>'
            '<div class="abs steel" style="right:24px;top:40px;width:330px;text-align:right;font-size:18px;line-height:26px">$270,000 x 8% / 12<br>= $1,800 interest a month</div></div>')
    cols = [("ASSUMPTION", "A new person takes over the existing loan.",
             ["The lender may check the new person's credit and income.", "The original borrower is released in some assumptions, not all."]),
            ("NOVATION", "A new party is substituted for an existing one.",
             ["The original party is excused.", "Both original parties must agree."])]
    for i, (h, s, pts) in enumerate(cols):
        x = 68 + i * 490
        body += (f'<div class="card" style="left:{x}px;top:436px;width:454px;height:290px">'
                 f'<div class="abs lbl" style="left:24px;top:20px">{h}</div>'
                 f'<div class="abs" style="left:24px;top:54px;width:406px;font-size:21px;line-height:28px;font-weight:700">{s}</div>')
        y = 126
        for p in pts:
            body += (f'<div class="abs gold mono" style="left:24px;top:{y}px;font-size:20px">+</div>'
                     f'<div class="abs" style="left:52px;top:{y}px;width:378px;font-size:18px;line-height:25px">{p}</div>')
            y += 78
        body += '</div>'
    body += ('<div class="panel" style="top:756px;height:104px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">TWO QUESTIONS</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Does the new borrower qualify, and is the old one released? Varies by state and lender. Not legal advice.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Assumption or novation?", "What the lender approves",
                "Taking over a loan versus substituting a party", body,
                "Sources: Nolo, Can Someone Else Assume the Mortgage? (updated 2023-03-21); Justia, Assuming a Mortgage (page undated, accessed 2026-11-29); "
                "Cornell LII Wex, Novation (last reviewed Aug 2023). Loan figures are illustrative.", 905)

PAGES = {"assumption-vs-novation-basics": ("images/2026-12-06/1347-fb-assumption-vs-novation-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
