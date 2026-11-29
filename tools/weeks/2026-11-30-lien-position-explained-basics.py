#!/usr/bin/env python3
"""Graphic for lien position explained (basics). Run from repo root: python3 tools/weeks/2026-11-30-lien-position-explained-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

SALE, L1, L2, L3 = 300000, 190000, 60000, 105000

def gfx():
    left1 = SALE - L1; left2 = left1 - L2; short3 = L3 - left2
    assert (left1, left2, short3) == (110000, 50000, 55000)
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative sale: $300,000, amount each lien is paid</div>'
    rows = [("1st lien", "Owed $190,000", L1, "$190,000", "#C9A84C", "#0B1F3A"),
            ("2nd lien", "Owed $60,000", L2, "$60,000", "#5B7DAE", "#fff"),
            ("3rd lien", "Owed $105,000", L3, "$50,000", "#8A9BB0", "#0B1F3A")]
    S = 700 / 300000
    y = 330; cum = 0
    for n, owed, amt, paid, col, ink in rows:
        paid_amt = {1: L1, 2: L2, 3: left2}[int(n[0])]
        body += (f'<div class="abs" style="left:68px;top:{y}px;width:150px;height:60px;display:flex;flex-direction:column;justify-content:center">'
                 f'<div style="font-size:22px;font-weight:700">{n}</div><div class="steel" style="font-size:15px">{owed}</div></div>')
        x = 230 + cum * S
        body += f'<div class="abs" style="left:230px;top:{y+8}px;width:700px;height:44px;border-radius:6px;background:rgba(11,31,58,.08)"></div>'
        body += (f'<div class="abs mono" style="left:{x:.0f}px;top:{y+8}px;width:{paid_amt*S:.0f}px;height:44px;border-radius:6px;background:{col};color:{ink};'
                 f'display:flex;align-items:center;justify-content:center;font-size:16px">{paid}</div>')
        cum += paid_amt; y += 76
    body += ('<div class="abs steel" style="left:230px;top:566px;font-size:15px;width:700px">Bars share one $300,000 scale. The 3rd lien is $55,000 short of its $105,000.</div>')
    cards = [("$110,000", "left after the 1st lien", "300,000 - 190,000"),
             ("$50,000", "left after the 2nd lien", "110,000 - 60,000"),
             ("$55,000", "unpaid on the 3rd lien", "105,000 - 50,000")]
    for i, (big, cap, sm) in enumerate(cards):
        x = 68 + i * 321
        body += (f'<div class="card" style="left:{x}px;top:612px;width:302px;height:140px"><div class="abs mono gold" style="left:20px;top:14px;font-size:34px">{big}</div>'
                 f'<div class="abs" style="left:20px;top:62px;width:262px;font-size:17px;line-height:22px;font-weight:700">{cap}</div>'
                 f'<div class="abs steel mono" style="left:20px;top:100px;width:262px;font-size:14px">{sm}</div></div>')
    body += ('<div class="panel" style="top:780px;height:90px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">CHECK THE ORDER</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Where a lien sits decides what it may collect. Priority rules vary by state. Not legal advice.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Who gets paid first", "when the house sells?",
                "First, second and third lien position, in one worked example", body,
                "Sources: Nolo, What Is Lien Priority? (page undated, accessed 2026-11-29); Lawyers.com, How Lien Priority Works (updated Feb 7, 2025). "
                "Illustrative figures, before sale costs. Arithmetic: 300,000-190,000=110,000; 110,000-60,000=50,000; 105,000-50,000=55,000.", 905)

PAGES = {"lien-position-explained-basics": ("images/2026-12-01/0915-fb-lien-position-explained-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
