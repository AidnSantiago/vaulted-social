#!/usr/bin/env python3
"""Graphic for personal-guarantee-basics. Run from repo root: python3 tools/weeks/2026-12-21-personal-guarantee-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

LOAN, SALE = 190000, 128000   # illustrative
GAP = LOAN - SALE             # 62000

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
    b = ""
    cards = [(68, "NO GUARANTEE", "Who owes the $190,000", "The LLC borrower only", "Limited liability normally insulates the owner", "#3F5470"),
             (548, "PERSONAL GUARANTEE", "Who owes the $190,000", "The LLC and the guarantor", "The guarantor can be held liable too", "#9C7F2B")]
    for x, lab, l1, big, l2, col in cards:
        b += (f'<div class="card" style="left:{x}px;top:284px;width:464px;height:176px">'
              f'<div class="abs lbl" style="left:24px;top:20px">{lab}</div>'
              f'<div class="abs" style="left:24px;top:52px;font-size:16px;color:#5A6B82">{l1}</div>'
              f'<div class="abs" style="left:24px;top:80px;font-size:26px;font-weight:700;color:{col};white-space:nowrap">{big}</div>'
              f'<div class="abs" style="left:24px;top:128px;font-size:16px;line-height:22px;color:#3F5470;width:420px">{l2}</div></div>')
    w = 944
    w1 = int(w * SALE / LOAN)
    b += ('<div class="abs lbl" style="left:68px;top:488px">Illustrative default: a $190,000 loan to an LLC</div>'
          f'<div class="abs" style="left:68px;top:522px;width:{w1}px;height:56px;border-radius:8px 0 0 8px;background:#3F5470;color:#fff;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700">Sale brings ${SALE:,}</div>'
          f'<div class="abs" style="left:{68+w1}px;top:522px;width:{w-w1}px;height:56px;border-radius:0 8px 8px 0;background:#C9A84C;color:#0B1F3A;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700">${GAP:,} unpaid</div>')
    b += ('<div class="card" style="left:68px;top:604px;width:464px;height:104px"><div class="abs lbl" style="left:24px;top:18px">Unlimited guaranty</div>'
          '<div class="abs" style="left:24px;top:48px;width:420px;font-size:17px;line-height:24px;color:#3F5470">Does not limit the guarantor to a time period or amount</div></div>'
          '<div class="card" style="left:548px;top:604px;width:464px;height:104px"><div class="abs lbl" style="left:24px;top:18px">Limited guaranty</div>'
          '<div class="abs" style="left:24px;top:48px;width:420px;font-size:17px;line-height:24px;color:#3F5470">Liable only up to a specified amount</div></div>')
    b += ('<div class="panel" style="top:732px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:20px;line-height:27px;color:#3F5470">'
          'Lenders can confirm who signed a guaranty in the loan documents. Terms vary by guaranty.</div></div>')
    foot = ("Sources: Ward and Smith, Look Before You Sign (Apr 13, 2018); University of Cincinnati, Personal guaranties: The enemy of limited liability (Mar 3, 2023); "
            "FreshBooks, Recourse debt (May 1, 2025). Loan and sale price are illustrative. Arithmetic: 190,000 - 128,000 = 62,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PERSONAL GUARANTEE</div></div>'
            f'<h1>Who owes the loan<br><em>when the LLC defaults?</em></h1>'
            f'<div class="sub">A personal guarantee can add a second person liable</div>{b}'
            f'<div class="foot" style="top:850px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"personal-guarantee-basics": ("images/2026-12-22/1727-fb-personal-guarantee-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
