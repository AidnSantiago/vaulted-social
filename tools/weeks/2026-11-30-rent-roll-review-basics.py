#!/usr/bin/env python3
"""Graphic for rent roll review basics. Run from repo root: python3 tools/weeks/2026-11-30-rent-roll-review-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

UNITS, OCC, AVG = 8, 7, 1150

def gfx():
    month = OCC * AVG; year = month * 12
    assert (month, year) == (8050, 96600)
    body = '<div class="abs lbl" style="left:68px;top:290px">What the rent roll says (illustrative)</div>'
    body += ('<div class="card" style="left:68px;top:326px;width:944px;height:130px">'
             '<div class="abs mono gold" style="left:30px;top:24px;font-size:36px;white-space:nowrap">7 x $1,150 = $8,050</div>'
             '<div class="abs mono gold" style="right:30px;top:24px;font-size:36px;white-space:nowrap">$96,600 a year</div>'
             '<div class="abs steel" style="left:30px;top:84px;font-size:19px">8 units, 7 occupied, $1,150 average rent: the roll claims $8,050 a month</div></div>')
    cards = [("1", "Lease audit", "Validate the lease terms against the rent roll, unit by unit."),
             ("2", "Bank statements", "At least 3 months of statements confirming the rent deposits."),
             ("3", "Compare", "If deposits run below $8,050 a month, ask why before relying on the roll.")]
    for i, (n, h, d) in enumerate(cards):
        x = 68 + i * 321
        body += (f'<div class="card" style="left:{x}px;top:490px;width:302px;height:200px">'
                 f'<div class="abs mono" style="left:20px;top:18px;width:36px;height:36px;border-radius:50%;background:#C9A84C;color:#0B1F3A;display:flex;align-items:center;justify-content:center;font-size:19px">{n}</div>'
                 f'<div class="abs" style="left:70px;top:24px;font-size:21px;font-weight:700">{h}</div>'
                 f'<div class="abs steel" style="left:20px;top:78px;width:262px;font-size:18px;line-height:26px">{d}</div></div>')
    body += ('<div class="panel" style="top:720px;height:100px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">TAKEAWAY</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:700px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
             'A rent roll is a claim. Leases and deposits are the proof. Verification steps vary by lender.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Reading a rent roll,", "before you lend on it",
                "Check each line against the leases and the bank deposits", body,
                "Sources: Fannie Mae, Multifamily Selling and Servicing Guide 401.03 (effective 2026-11-16); "
                "J.P. Morgan, What is a rent roll (2024-11-18). Illustrative figures. "
                "Arithmetic: 7 x 1,150 = 8,050; 8,050 x 12 = 96,600.", 850)

PAGES = {"rent-roll-review-basics": ("images/2026-12-05/1347-fb-rent-roll-review-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
