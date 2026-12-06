#!/usr/bin/env python3
"""Graphic for federal tax lien and nonjudicial foreclosure timing. Run from repo root: python3 tools/weeks/2026-12-07-federal-tax-lien-foreclosure-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    lo, hi, x0, x1 = -40, 130, 68, 1012
    X = lambda d: x0 + (d - lo) * (x1 - x0) / (hi - lo)
    y = 400
    b = '<div class="abs lbl" style="left:68px;top:290px">Days around a nonjudicial sale (day 0 = sale)</div>'
    b += f'<div class="abs" style="left:68px;top:{y}px;width:944px;height:6px;border-radius:3px;background:rgba(128,140,160,.35)"></div>'
    b += f'<div class="abs" style="left:{X(0):.0f}px;top:{y}px;width:{X(120)-X(0):.0f}px;height:6px;border-radius:3px;background:#C9A84C"></div>'
    b += f'<div class="abs" style="left:{X(-30):.0f}px;top:{y}px;width:{X(-25)-X(-30):.0f}px;height:6px;background:#5B7DAE"></div>'
    ev = [(-30, "30+ days before", "Tax lien notice filed", 74), (-25, "25+ days before", "Notice of sale to IRS", 0), (0, "Day 0", "Sale", 0), (120, "Day 120", "Redemption ends*", 0)]
    for d, top, name, _ in ev:
        cx = X(d)
        b += f'<div class="abs" style="left:{cx-9:.0f}px;top:{y-6}px;width:18px;height:18px;border-radius:50%;background:#0B1F3A;border:3px solid #C9A84C"></div>'
    # labels placed manually to avoid collisions
    b += '<div class="abs mono" style="left:68px;top:330px;font-size:17px;color:#9C7F2B">30+ days before</div>'
    b += '<div class="abs" style="left:68px;top:356px;font-size:17px;font-weight:700">Tax lien filed</div>'
    b += f'<div class="abs mono" style="left:{X(-25)-30:.0f}px;top:432px;font-size:17px;color:#9C7F2B">25+ days before</div>'
    b += f'<div class="abs" style="left:{X(-25)-30:.0f}px;top:458px;font-size:17px;font-weight:700">Notice to IRS</div>'
    b += f'<div class="abs mono" style="left:{X(0)-20:.0f}px;top:330px;font-size:17px;color:#9C7F2B">Day 0</div>'
    b += f'<div class="abs" style="left:{X(0)-20:.0f}px;top:356px;font-size:17px;font-weight:700">Sale</div>'
    b += f'<div class="abs mono" style="right:68px;top:432px;font-size:17px;color:#9C7F2B;text-align:right">Day 120 or state period</div>'
    b += f'<div class="abs" style="right:68px;top:458px;font-size:17px;font-weight:700;text-align:right">IRS redemption ends*</div>'
    cells = [("If notice is skipped", "A tax lien filed more than 30 days before the sale is not discharged, so the buyer can take the property subject to it."),
             ("If notice is given", "Written notice at least 25 days before the sale is the step the IRS rules tie to a timely sale."),
             ("After the sale", "The redemption window is 120 days or the state period, whichever is longer.")]
    for i, (h, d) in enumerate(cells):
        x = 68 + i * 321
        b += (f'<div class="card" style="left:{x}px;top:520px;width:302px;height:218px"><div class="abs lbl" style="left:20px;top:18px">{h}</div>'
              f'<div class="abs" style="left:20px;top:50px;width:262px;font-size:18px;line-height:26px">{d}</div></div>')
    b += ('<div class="panel" style="top:764px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:20px;line-height:28px;color:#3F5470">'
          'Found a federal tax lien in the lien search? Count the days before setting a sale date.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "A tax lien can survive", "your foreclosure sale",
                "Timing rules for a federal tax lien. Rules vary by state.", b,
                "Sources: IRS Internal Revenue Manual 5.12.4 and 5.12.5 (page reviewed 30-Apr-2026); 26 U.S.C. 7425 (Cornell LII, page undated, accessed 2026-12-06); "
                "28 U.S.C. 2410(c) (Cornell LII, page undated, accessed 2026-12-06). *120 days or the longer state period.", 880)

PAGES = {"federal-tax-lien-foreclosure-basics": ("images/2026-12-10/1540-li-federal-tax-lien-foreclosure-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
