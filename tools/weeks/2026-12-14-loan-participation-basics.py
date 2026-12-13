#!/usr/bin/env python3
"""Graphic for loan-participation-basics. Run from repo root: python3 tools/weeks/2026-12-14-loan-participation-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

LOAN, LEAD_PCT = 500000, 60          # illustrative
LEAD = LOAN * LEAD_PCT // 100        # 300,000
PART = LOAN - LEAD                   # 200,000
PART_PCT = 100 - LEAD_PCT            # 40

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
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82;width:944px}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.num{position:absolute;left:20px;top:16px;width:34px;height:34px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    b = ""
    steps = [("1", "Lead lender", f"Makes the ${LOAN:,} loan"),
             ("2", "Sells a share", f"{PART_PCT} percent goes to a participant"),
             ("3", "One loan, two holders", "Each side holds part of it")]
    for i, (n, t, d) in enumerate(steps):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:284px;width:290px;height:128px">'
              f'<div class="num">{n}</div>'
              f'<div class="abs" style="left:68px;top:20px;width:206px;font-size:19px;line-height:24px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:20px;top:68px;width:250px;font-size:16.5px;line-height:23px;color:#3F5470">{d}</div></div>')
        if i < 2:
            b += ARROW.format(x=x + 290 + 4, y=284 + 64 - 10)
    W = 880
    w1 = round(W * LEAD_PCT / 100); w2 = W - w1
    b += '<div class="card" style="left:68px;top:436px;width:944px;height:250px">'
    b += f'<div class="abs lbl" style="left:32px;top:22px">An illustrative ${LOAN:,} loan, split {LEAD_PCT}/{PART_PCT}</div>'
    b += f'<div class="abs" style="left:32px;top:62px;width:{W}px;height:52px;border-radius:10px;background:#3F5470"></div>'
    b += f'<div class="abs mono" style="left:52px;top:62px;height:52px;display:flex;align-items:center;font-size:22px;color:#fff">${LOAN:,} total loan</div>'
    b += f'<div class="abs" style="left:32px;top:142px;width:{w1}px;height:52px;border-radius:10px 0 0 10px;background:#C9A84C"></div>'
    b += f'<div class="abs" style="left:{32+w1}px;top:142px;width:{w2}px;height:52px;border-radius:0 10px 10px 0;background:#0B1F3A"></div>'
    b += f'<div class="abs mono" style="left:52px;top:142px;height:52px;display:flex;align-items:center;font-size:22px;color:#0B1F3A">${LEAD:,} lead, {LEAD_PCT}%</div>'
    b += f'<div class="abs mono" style="left:{32+w1+20}px;top:142px;height:52px;display:flex;align-items:center;font-size:22px;color:#fff">${PART:,}, {PART_PCT}%</div>'
    b += f'<div class="abs" style="left:32px;top:206px;font-size:16px;color:#3F5470;width:880px">Participant share shown on the right. Terms vary by agreement.</div>'
    b += '</div>'
    b += ('<div class="panel" style="top:714px;height:90px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">WHY</div>'
          '<div class="abs" style="left:110px;top:0;height:100%;width:810px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">A lender may sell a share to stay within a lending limit, spread risk, or free up cash. Lenders can confirm the split in writing.</div></div>')
    foot = ("Sources: OCC, Loan Sales and Participations (Apr 23, 2019); Banklabs, Loan Participation and Loan Sales Guide (Feb 17, 2026); "
            "Alogent, What Is A Loan Participation (page undated, accessed Dec 13, 2026). Amounts are illustrative. "
            "Arithmetic: 500,000 x 60% = 300,000; 500,000 - 300,000 = 200,000 (40%).")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">LOAN PARTICIPATIONS</div></div>'
            f'<h1>Sharing one loan<br><em>between two lenders</em></h1>'
            f'<div class="sub">What a loan participation is, with a 60/40 example</div>{b}'
            f'<div class="foot" style="top:830px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"loan-participation-basics": ("images/2026-12-15/1247-fb-loan-participation-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
