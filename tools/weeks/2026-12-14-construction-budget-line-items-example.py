#!/usr/bin/env python3
"""Graphic for construction-budget-line-items-example. Run from repo root: python3 tools/weeks/2026-12-14-construction-budget-line-items-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# illustrative line items: (name, budget, spent)
ITEMS = [("Roofing", 16000, 16000), ("Kitchen", 28000, 14000), ("Electrical and plumbing", 20000, 8000),
         ("Flooring", 16000, 0), ("Paint and trim", 16000, 0)]
BUD = sum(i[1] for i in ITEMS)      # 96,000
SPENT = sum(i[2] for i in ITEMS)    # 38,000
assert BUD == 96000 and SPENT == 38000
PCT = SPENT / BUD * 100             # 39.58
LEFT = BUD - SPENT                  # 58,000

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute}.mono{font-family:'DejaVu Sans Mono',Menlo,monospace;font-weight:700}
.hdr{position:absolute;left:68px;top:54px;display:flex;align-items:center;gap:16px}
.tag{padding:7px 16px;border-radius:999px;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:15px;letter-spacing:.18em}
.eyebrow{font-size:15px;font-weight:700;letter-spacing:.2em;color:#3F5470}
h1{position:absolute;left:68px;top:104px;font-family:Georgia,'Liberation Serif',serif;font-size:45px;line-height:54px;white-space:nowrap}
h1 em{font-style:normal;color:#9C7F2B}
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="card" style="left:68px;top:280px;width:944px;height:468px">'
    b += ('<div class="abs lbl" style="left:28px;top:16px">Line item</div>'
          '<div class="abs lbl" style="left:300px;top:16px">Spent of budget</div>'
          '<div class="abs lbl" style="left:812px;top:16px;width:104px;text-align:right">Percent</div>')
    y = 50
    for name, bud, sp in ITEMS:
        p = sp / bud * 100
        b += f'<div class="abs" style="left:28px;top:{y+10}px;font-size:19px;font-weight:700;white-space:nowrap">{name}</div>'
        b += f'<div class="abs" style="left:300px;top:{y+4}px;width:500px;height:22px;border-radius:6px;background:rgba(11,31,58,.10)"></div>'
        if sp:
            b += f'<div class="abs" style="left:300px;top:{y+4}px;width:{500*sp/bud:.0f}px;height:22px;border-radius:6px;background:#C9A84C"></div>'
        b += f'<div class="abs mono" style="left:300px;top:{y+34}px;font-size:16px;color:#3F5470;white-space:nowrap">${sp:,} of ${bud:,}</div>'
        b += f'<div class="abs mono" style="left:812px;top:{y+6}px;width:104px;text-align:right;font-size:26px;color:#9C7F2B">{p:.0f}%</div>'
        y += 68
    b += '<div class="abs" style="left:28px;top:396px;width:888px;height:1px;background:rgba(11,31,58,.18)"></div>'
    b += (f'<div class="abs" style="left:28px;top:410px;font-size:19px;font-weight:700">Total</div>'
          f'<div class="abs mono" style="left:300px;top:410px;font-size:19px;color:#0B1F3A;white-space:nowrap">${SPENT:,} of ${BUD:,}</div>'
          f'<div class="abs mono" style="left:812px;top:406px;width:104px;text-align:right;font-size:26px;color:#0B1F3A">{PCT:.1f}%</div>')
    b += '</div>'
    b += ('<div class="panel" style="top:764px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">$58,000 LEFT</div>'
          '<div class="abs" style="left:250px;top:0;height:100%;width:670px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'Dollars spent are not progress. Compare each line percent with the work verified in place.</div></div>')
    foot = ("Sources: Procore, Construction draw schedule (updated Aug 31, 2026): percent complete should be supported by verified work in place. "
            "AIA Contract Documents, G703 instructions (page undated, accessed 2026-12-13): percent complete is column G divided by column C. "
            "Budget, line items and spending are illustrative. Arithmetic: 38,000 / 96,000 = 39.6 percent; 96,000 - 38,000 = 58,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">REHAB BUDGETS</div></div>'
            f'<h1>A $96,000 rehab budget,<br><em>line by line</em></h1>'
            f'<div class="sub">Illustrative: $38,000 spent across 5 line items</div>{b}'
            f'<div class="foot" style="top:882px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"construction-budget-line-items-example": ("images/2026-12-18/1727-fb-construction-budget-line-items-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
