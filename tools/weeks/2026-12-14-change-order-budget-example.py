#!/usr/bin/env python3
"""Graphic for change-order-budget-example. Run from repo root: python3 tools/weeks/2026-12-14-change-order-budget-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BUDGET, CONT, CO = 220000, 15000, 9000   # illustrative
LEFT = CONT - CO                          # 6,000
USED = CO / CONT * 100                    # 60.0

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
.foot{position:absolute;left:68px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ""
    cards = [(f"${BUDGET:,}", "rehab budget", "total, unchanged"),
             (f"${CONT:,}", "contingency line", "part of the budget"),
             (f"${CO:,}", "change order", "work outside the scope")]
    for i, (big, cap, sm) in enumerate(cards):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:284px;width:290px;height:128px">'
              f'<div class="abs mono" style="left:20px;top:14px;font-size:38px;line-height:46px;color:#9C7F2B;white-space:nowrap">{big}</div>'
              f'<div class="abs" style="left:20px;top:64px;width:250px;font-size:18px;line-height:22px;font-weight:700">{cap}</div>'
              f'<div class="abs" style="left:20px;top:94px;font-size:15px;color:#3F5470;white-space:nowrap">{sm}</div></div>')
    W = 880
    w1 = round(W * CO / CONT); w2 = W - w1
    b += '<div class="card" style="left:68px;top:436px;width:944px;height:250px">'
    b += '<div class="abs lbl" style="left:32px;top:22px">The $15,000 contingency line, before and after</div>'
    b += f'<div class="abs" style="left:32px;top:62px;width:{W}px;height:52px;border-radius:10px;background:#3F5470"></div>'
    b += f'<div class="abs mono" style="left:52px;top:62px;height:52px;display:flex;align-items:center;font-size:22px;color:#fff">${CONT:,} before</div>'
    b += f'<div class="abs" style="left:32px;top:142px;width:{w1}px;height:52px;border-radius:10px 0 0 10px;background:#C9A84C"></div>'
    b += f'<div class="abs" style="left:{32+w1}px;top:142px;width:{w2}px;height:52px;border-radius:0 10px 10px 0;background:#0B1F3A"></div>'
    b += f'<div class="abs mono" style="left:52px;top:142px;height:52px;display:flex;align-items:center;font-size:22px;color:#0B1F3A">${CO:,} moved</div>'
    b += f'<div class="abs mono" style="left:{32+w1+20}px;top:142px;height:52px;display:flex;align-items:center;font-size:22px;color:#fff">${LEFT:,} left</div>'
    b += f'<div class="abs" style="left:32px;top:206px;font-size:16px;color:#3F5470;width:880px">{USED:.0f} percent of the contingency line is used, with work still to do.</div>'
    b += '</div>'
    b += ('<div class="panel" style="top:714px;height:90px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">ASK</div>'
          '<div class="abs" style="left:110px;top:0;height:100%;width:810px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">What is left in contingency, and is it enough for the rest of the job? Lender approval for reallocations varies by loan.</div></div>')
    foot = ("Sources: Kiavi, Rehab Over Budget (Aug 10, 2026); Rabbet, The Basics of Reallocations and Change Orders (Jul 18, 2025); "
            "Pillsbury, Gravel2Gavel blog (Apr 13, 2017). Amounts are illustrative. "
            f"Arithmetic: 15,000 - 9,000 = 6,000; 9,000 / 15,000 = 60 percent.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">REHAB BUDGETS</div></div>'
            f'<h1>One $9,000 change order<br><em>and the contingency line</em></h1>'
            f'<div class="sub">An illustrative $220,000 rehab budget</div>{b}'
            f'<div class="foot" style="top:830px;width:944px;font-size:14px;line-height:20px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"change-order-budget-example": ("images/2026-12-15/1727-fb-change-order-budget-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
