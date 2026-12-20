#!/usr/bin/env python3
"""Graphic for construction-completion-guarantee-basics. Run from repo root: python3 tools/weeks/2026-12-21-construction-completion-guarantee-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BUDGET = 480000          # illustrative rehab budget
DONE = BUDGET * 60 // 100   # 288000
LEFT = BUDGET - DONE        # 192000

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
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.t{position:absolute;left:24px;width:416px;font-size:18px;line-height:25px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    w = 944
    w1 = int(w * DONE / BUDGET)
    b = ('<div class="abs lbl" style="left:68px;top:284px">Illustrative default: $480,000 rehab budget</div>'
         f'<div class="abs" style="left:68px;top:318px;width:{w1}px;height:60px;border-radius:8px 0 0 8px;background:#3F5470;color:#fff;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700">60 percent built</div>'
         f'<div class="abs" style="left:{68+w1}px;top:318px;width:{w-w1}px;height:60px;border-radius:0 8px 8px 0;background:#C9A84C;color:#0B1F3A;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700">${LEFT:,} remains</div>')
    cards = [(68, "Completion guarantee", "A guarantor promises the project gets finished", "Promises on-time and lien-free completion, even if the borrower defaults", "#9C7F2B"),
             (548, "Payment bond", "A bond that covers who gets paid", "Guarantees that covered subcontractors, suppliers, and laborers will be paid", "#3F5470")]
    for x, lab, big, desc, col in cards:
        b += (f'<div class="card" style="left:{x}px;top:416px;width:464px;height:230px">'
              f'<div class="abs lbl" style="left:24px;top:22px;color:{col}">{lab}</div>'
              f'<div class="t" style="top:56px;font-size:22px;line-height:28px;font-weight:700;color:{col}">{big}</div>'
              f'<div class="t" style="top:140px">{desc}</div></div>')
    b += ('<div class="panel" style="top:676px;height:112px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:20px;line-height:28px;color:#3F5470">'
          'A guaranty can let the lender require the guarantor to complete the project or reimburse the cost of completion. Who signs and what it covers depends on the guaranty document.</div></div>')
    foot = ("Sources: Scotsman Guide, Completion versus repayment guarantees (Oct 30, 2019, modified Jun 10, 2024); Sherin and Lodgen via New England Real Estate Journal (May 9, 2025); "
            "NASBP, Performance and payment bonds comparison (Nov 2015). Budget is illustrative. Arithmetic: 480,000 x 0.40 = 192,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">COMPLETION GUARANTEE</div></div>'
            f'<h1>Who finishes the build<br><em>if the borrower defaults?</em></h1>'
            f'<div class="sub">A completion guarantee is not a payment bond</div>{b}'
            f'<div class="foot" style="top:830px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"construction-completion-guarantee-basics": ("images/2026-12-25/1247-fb-construction-completion-guarantee-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
