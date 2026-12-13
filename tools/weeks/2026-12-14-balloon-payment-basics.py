#!/usr/bin/env python3
"""Graphic for balloon payment basics. Run from repo root: python3 tools/weeks/2026-12-14-balloon-payment-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOAN, RATE, MONTHS = 275000, 0.10, 12

def gfx():
    pay = LOAN * RATE / 12
    total = pay * MONTHS
    assert f"{pay:,.2f}" == "2,291.67" and round(total) == 27500
    base, H = 650, 300                      # baseline y, height of the balloon bar (to scale)
    ph = max(H * pay / LOAN, 3)             # payment bar height at true scale (about 2.5px, floored at 3px)
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative: $275,000, 12 months, 10 percent, interest-only</div>'
    body += (f'<div class="card" style="left:68px;top:326px;width:944px;height:360px"></div>')
    x0 = 96
    for i in range(MONTHS):
        x = x0 + i * 44
        body += f'<div class="abs" style="left:{x}px;top:{base - ph}px;width:32px;height:{ph}px;background:#3F5470;border-radius:2px"></div>'
    body += f'<div class="abs" style="left:{x0}px;top:{base}px;width:{MONTHS*44-12}px;border-top:2px solid rgba(11,31,58,.35)"></div>'
    body += f'<div class="abs steel" style="left:{x0}px;top:{base + 10}px;width:520px;font-size:17px;line-height:22px">Months 1 to 12: <b style="color:#0B1F3A">$2,291.67</b> each, interest only</div>'
    body += ('<div class="abs mono" style="left:96px;top:362px;font-size:46px;color:#3F5470">12 x $2,291.67</div>'
             '<div class="abs" style="left:96px;top:424px;width:520px;font-size:20px;line-height:28px;color:#3F5470">Each payment covers interest only, so the principal balance stays at $275,000 the whole term.</div>')
    bx = 700
    body += f'<div class="abs" style="left:{bx}px;top:{base - H}px;width:272px;height:{H}px;background:linear-gradient(180deg,#E2C264,#B8963F);border-radius:8px 8px 0 0"></div>'
    body += f'<div class="abs mono" style="left:{bx}px;top:{base - H + 30}px;width:272px;text-align:center;font-size:40px;color:#0B1F3A">$275,000</div>'
    body += f'<div class="abs" style="left:{bx}px;top:{base - H + 86}px;width:272px;text-align:center;font-size:18px;line-height:24px;font-weight:700;color:#0B1F3A">balloon payment<br>due at maturity</div>'
    body += f'<div class="abs steel" style="left:{bx}px;top:{base + 10}px;width:272px;text-align:center;font-size:17px">Maturity, month 12</div>'
    body += ('<div class="panel" style="top:722px;height:104px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:24px">$2,291.67 x 12 = $27,500</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:430px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Twelve interest-only payments leave the full $275,000 principal due at maturity.</div></div>')
    return page("light", "TERM EXPLAINED", "PRIVATE LENDING, EXPLAINED", "Interest-only for 12 months,", "then a balloon payment.",
                "Bars drawn to scale: the small ones are the monthly payments", body,
                "Sources: CFPB, What is a balloon payment? (reviewed Aug 28, 2026); SoFi, What Is a Balloon Payment? (Apr 28, 2026). "
                "Arithmetic: 275,000 x 0.10 / 12 = 2,291.67 a month; 2,291.67 x 12 = 27,500. Loan size, term and rate are illustrative.", 860)

PAGES = {"balloon-payment-basics": ("images/2026-12-19/1347-fb-balloon-payment-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
