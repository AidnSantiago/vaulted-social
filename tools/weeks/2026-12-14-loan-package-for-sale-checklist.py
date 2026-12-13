#!/usr/bin/env python3
"""Graphic for loan-package-for-sale-checklist. Run from repo root: python3 tools/weeks/2026-12-14-loan-package-for-sale-checklist.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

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
.blk{position:absolute;top:68px;height:76px;border-radius:10px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:17px;line-height:22px;padding:0 10px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    b = ""
    steps = [("1", "Original note", "Delivered to the collateral agent or its custodian"),
             ("2", "Endorsement", "May be endorsed to the secured party or in blank"),
             ("3", "Custodian", "Receives, verifies, stores and releases the documents")]
    for i, (n, t, d) in enumerate(steps):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:290px;width:290px;height:176px">'
              f'<div class="num">{n}</div>'
              f'<div class="abs" style="left:68px;top:20px;width:206px;font-size:19px;line-height:24px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:20px;top:70px;width:250px;font-size:16.5px;line-height:23px;color:#3F5470">{d}</div></div>')
        if i < 2:
            b += ARROW.format(x=x + 290 + 4, y=290 + 88 - 10)
    # flow card
    b += '<div class="card" style="left:68px;top:496px;width:944px;height:190px">'
    b += '<div class="abs lbl" style="left:32px;top:22px">Why a financing partner may care</div>'
    xs = [(32, 190, "#3F5470", "#fff", "Loan file"), (258, 190, "#3F5470", "#fff", "Custodial document review"),
          (484, 190, "#3F5470", "#fff", "Certification"), (710, 202, "#C9A84C", "#0B1F3A", "Borrowing base")]
    for i, (x, w, bg, fg, t) in enumerate(xs):
        b += f'<div class="blk" style="left:{x}px;width:{w}px;background:{bg};color:{fg}">{t}</div>'
        if i < 3:
            b += ARROW.format(x=x + w + 3, y=68 + 28)
    b += '</div>'
    b += ('<div class="panel" style="top:716px;height:120px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">CAN DO</div>'
          '<div class="abs" style="left:150px;top:0;height:100%;width:760px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can keep a log of where each original note sits and whether it is endorsed, before they need financing.</div></div>')
    foot = ("Sources: Mayer Brown, Asset-Level Eligibility Series: Delivery of Promissory Notes (Jan 13, 2026); "
            "U.S. Bank, Avoiding the pitfalls of warehouse lending (page last modified Jul 22, 2026). "
            "Sample eligibility test, not a rule for every lender. Terms vary by financing partner.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">FINANCING A LOAN</div></div>'
            f'<h1>Can your loan file<br><em>back a credit line?</em></h1>'
            f'<div class="sub">What a financing partner may check first</div>{b}'
            f'<div class="foot" style="top:866px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"loan-package-for-sale-checklist": ("images/2026-12-20/1727-fb-loan-package-for-sale-checklist.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
