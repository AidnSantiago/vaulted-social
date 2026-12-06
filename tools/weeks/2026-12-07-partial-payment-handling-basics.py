#!/usr/bin/env python3
"""Graphic for partial payment handling. Run from repo root: python3 tools/weeks/2026-12-07-partial-payment-handling-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

DUE, GOT = 4900, 3200   # illustrative

def gfx():
    short = DUE - GOT
    assert short == 1700
    track = 944; wg = track * GOT / DUE; ws = track - wg
    b = '<div class="abs lbl" style="left:68px;top:290px">Illustrative month, payment due $4,900</div>'
    b += f'<div class="abs" style="left:68px;top:326px;width:{wg:.0f}px;height:84px;border-radius:8px 0 0 8px;background:#5B7DAE"></div>'
    b += f'<div class="abs" style="left:{68+wg:.0f}px;top:326px;width:{ws:.0f}px;height:84px;border-radius:0 8px 8px 0;border:2.5px dashed #9A7B22;background:rgba(201,168,76,.14)"></div>'
    b += f'<div class="abs mono" style="left:90px;top:332px;font-size:30px;line-height:36px;color:#fff">$3,200</div><div class="abs" style="left:90px;top:372px;font-size:16px;font-weight:700;color:#fff">received</div>'
    b += f'<div class="abs mono gold" style="left:{68+wg+22:.0f}px;top:332px;font-size:30px;line-height:36px">$1,700</div><div class="abs" style="left:{68+wg+22:.0f}px;top:372px;font-size:16px;font-weight:700">still outstanding</div>'
    b += '<div class="abs lbl" style="left:68px;top:446px">What a written letter can say</div>'
    cells = [("1", "Not cured", "The payment does not cure the default."),
             ("2", "What remains", "Spell out the $1,700 still owed and what a full cure takes."),
             ("3", "Rights reserved", "All rights and remedies stay reserved. No waiver.")]
    for i, (n, h, d) in enumerate(cells):
        x = 68 + i * 321
        b += (f'<div class="card" style="left:{x}px;top:480px;width:302px;height:190px">'
              f'<div class="abs mono" style="left:20px;top:18px;width:36px;height:36px;border-radius:50%;background:#C9A84C;color:#0B1F3A;display:flex;align-items:center;justify-content:center;font-size:19px">{n}</div>'
              f'<div class="abs" style="left:68px;top:22px;font-size:22px;font-weight:700">{h}</div>'
              f'<div class="abs steel" style="left:20px;top:74px;width:262px;font-size:18px;line-height:26px">{d}</div></div>')
    b += ('<div class="panel" style="top:704px;height:100px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">TAKEAWAY</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:700px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Check the note first. What a lender does with a partial payment varies by lender and by state.</div></div>')
    foot = ("Sources: Starfield and Smith, Best Practices: A Lenders Response to a Partial Cure (Apr. 22, 2026); Seyfarth Shaw, Key Considerations for Default Notices/Reservation of Rights Letters "
            "(Mar. 19, 2020). Dollar figures illustrative. Arithmetic: 4,900 - 3,200 = 1,700.")
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "When only part arrives,", "put it in writing",
                "A partial payment can leave the rest of the default open", b, foot, 850)

PAGES = {"partial-payment-handling-basics": ("images/2026-12-11/0800-fb-partial-payment-handling-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
