#!/usr/bin/env python3
"""Graphic for break-even-occupancy-basics. Run from repo root: python3 tools/weeks/2026-12-21-break-even-occupancy-basics.py"""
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
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def seg(x, w, bg, fg, big, small, border="", radius="0"):
    return (f'<div class="abs" style="left:{x}px;top:326px;width:{w}px;height:104px;background:{bg};color:{fg};border-radius:{radius};{border}">'
            f'<div class="abs mono" style="left:14px;top:20px;font-size:25px;white-space:nowrap">{big}</div>'
            f'<div class="abs" style="left:14px;top:60px;font-size:16px;white-space:nowrap">{small}</div></div>')

def gfx():
    b = '<div class="card" style="left:68px;top:272px;width:944px;height:208px"></div>'
    b += '<div class="abs lbl" style="left:90px;top:290px">Monthly gross potential rent: $9,600</div>'
    W = 900; e = round(W*3100/9600); d = round(W*4200/9600); c = W - e - d
    b += seg(90, e, "#5A6B82", "#F0EDE4", "$3,100", "operating expenses", radius="8px 0 0 8px")
    b += seg(90+e, d, "#0B1F3A", "#F0EDE4", "$4,200", "debt service")
    b += seg(90+e+d, c, "#E3E8EF", "#3F5470", "$2,300", "cushion", border="border:2px dashed #3F5470;", radius="0 8px 8px 0")
    b += f'<div class="abs" style="left:90px;top:432px;width:{e+d}px;height:0"></div>'
    b += '<div class="abs mono" style="left:90px;top:446px;font-size:17px;color:#9C7F2B;white-space:nowrap">$7,300 must be covered = about 76% of rent</div>'
    b += '<div class="card" style="left:68px;top:532px;width:462px;height:150px"></div>'
    b += '<div class="abs lbl" style="left:90px;top:550px">Break-even occupancy</div>'
    b += '<div class="abs mono" style="left:90px;top:576px;font-size:56px;color:#9C7F2B">76%</div>'
    b += '<div class="abs" style="left:90px;top:646px;width:420px;font-size:18px;color:#3F5470">$7,300 divided by $9,600</div>'
    b += '<div class="card" style="left:550px;top:532px;width:462px;height:150px;border:2px solid #9C7F2B"></div>'
    b += '<div class="abs lbl" style="left:572px;top:550px">Cushion</div>'
    b += '<div class="abs mono" style="left:572px;top:576px;font-size:56px;color:#9C7F2B">24%</div>'
    b += '<div class="abs" style="left:572px;top:646px;width:420px;font-size:18px;color:#3F5470">about $2,300 a month of rent</div>'
    b += ('<div class="panel" style="top:714px;height:92px"><div class="abs mono" style="left:24px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B;line-height:28px">(Expenses + debt service)<br>/ gross potential rent</div>'
          '<div class="abs" style="left:430px;top:0;height:100%;width:490px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'A lender can ask how far occupancy could fall before the payment is at risk.</div></div>')
    foot = ("Sources: Adventures in CRE, Breakeven Occupancy (modified 2025-07-02); Wall Street Prep, Breakeven Occupancy Ratio (updated 2024-02-20); LoopNet, Multifamily break-even analysis (page undated, accessed 2026-12-20). "
            "Rent and costs are illustrative and ignore other income. Arithmetic: 3,100 + 4,200 = 7,300; 7,300 / 9,600 = 76.0%; 9,600 - 7,300 = 2,300 (24.0%).")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">BREAK-EVEN OCCUPANCY</div></div>'
            f'<h1>How full must the building be<br><em>to cover the loan payment?</em></h1>'
            f'<div class="sub">Illustrative example, per month</div>{b}'
            f'<div class="foot" style="top:834px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"break-even-occupancy-basics": ("images/2026-12-26/1727-fb-break-even-occupancy-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
