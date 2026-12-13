#!/usr/bin/env python3
"""Graphic for loan-sale-documentation-basics. Run from repo root: python3 tools/weeks/2026-12-14-loan-sale-documentation-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute}
.hdr{position:absolute;left:68px;top:54px;display:flex;align-items:center;gap:16px}
.tag{padding:7px 16px;border-radius:999px;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:15px;letter-spacing:.18em}
.eyebrow{font-size:15px;font-weight:700;letter-spacing:.2em;color:#3F5470}
h1{position:absolute;left:68px;top:104px;font-family:Georgia,'Liberation Serif',serif;font-size:45px;line-height:54px;white-space:nowrap}
h1 em{font-style:normal;color:#9C7F2B}
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{position:absolute;top:288px;font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase;white-space:nowrap}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82;width:944px}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.t{position:absolute;left:22px;right:18px;top:0;height:100%;display:flex;align-items:center;font-size:20px;line-height:26px;font-weight:700}
.t.l{color:#3F5470;font-weight:400}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

ROWS = [("The title policy from closing", "An updated title report"),
        ("The lien picture from closing", "Lien and judgment searches"),
        ("The balance and terms the seller states", "The loan payment history"),
        ("What the seller knows today", "A statement on whether a default exists or is threatened")]

def gfx():
    b = '<div class="lbl" style="left:68px">In the file at closing</div><div class="lbl" style="left:582px">A buyer can ask to see</div>'
    for i, (l, r) in enumerate(ROWS):
        y = 326 + i * 104
        b += f'<div class="card" style="left:68px;top:{y}px;width:400px;height:88px"><div class="t l">{l}</div></div>'
        b += ARROW.format(x=500, y=y + 34)
        b += f'<div class="card" style="left:560px;top:{y}px;width:452px;height:88px;border-color:rgba(154,123,34,.6)"><div class="t">{r}</div></div>'
    b += ('<div class="panel" style="top:760px;height:96px"><div class="abs" style="left:26px;right:26px;top:0;height:100%;display:flex;align-items:center;font-size:20px;line-height:28px;color:#0B1F3A">'
          'A closing file shows what was signed.<br>A buyer can ask what has changed since. A seller can check first.</div></div>')
    foot = ("Sources: Mayer Brown, US Commercial Real Estate Loan Purchase and Sale Considerations (2020-07-16): an updated preliminary title or UCC report should be ordered; lien, UCC, judgment, bankruptcy and litigation searches are recommended. "
            "Hunton, Loan Purchase Due Diligence Transaction Checklist, (c) 2020 Thomson Reuters (page undated, accessed 2026-12-13): loan payment history; a statement on whether a default exists or is threatened. Practice varies by deal and state. Not legal advice.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">SELLING A LOAN</div></div>'
            f'<h1>A loan file is a closing snapshot<br><em>a buyer asks what changed since</em></h1>'
            f'<div class="sub">What a buyer can ask to see beyond the original documents</div>{b}'
            f'<div class="foot" style="top:880px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"loan-sale-documentation-basics": ("images/2026-12-14/1134-li-loan-sale-documentation-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
