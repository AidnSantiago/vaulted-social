#!/usr/bin/env python3
"""Graphic for reserve-balance-burn-down-example. Run from repo root: python3 tools/weeks/2026-12-07-reserve-balance-burn-down-example.py"""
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
.foot{position:absolute;left:68px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
LEFT = [23000, 22000, 20500, 19000, 17000, 15000, 13000, 11000, 9000, 7000, 5000, 3000, 1000]

def gfx():
    b = '<div class="card" style="left:68px;top:284px;width:944px;height:390px">'
    b += '<div class="abs lbl" style="left:28px;top:20px">Reserve left at the end of each month</div>'
    base, maxh, bw, gap, x0 = 318, 230, 50, 14, 36
    b += f'<div class="abs" style="left:28px;top:{base}px;width:888px;height:2px;background:rgba(11,31,58,.25)"></div>'
    for i in range(14):
        x = x0 + i * (bw + gap)
        if i < 13:
            v = LEFT[i]; h = round(maxh * v / 24000)
            col = "#3F5470" if i < 4 else "#0B1F3A"
            b += f'<div class="abs" style="left:{x}px;top:{base-h}px;width:{bw}px;height:{h}px;background:{col};border-radius:5px 5px 0 0"></div>'
            b += f'<div class="abs mono" style="left:{x-4}px;top:{base-h-20}px;width:{bw+8}px;text-align:center;font-size:12px;color:#0B1F3A">{v:,}</div>'
        else:
            b += f'<div class="abs" style="left:{x}px;top:{base-28}px;width:{bw}px;height:26px;border:2px dashed #9C7F2B;border-radius:5px;background:rgba(201,168,76,.25)"></div>'
            b += f'<div class="abs mono" style="left:{x-8}px;top:{base-50}px;width:{bw+16}px;text-align:center;font-size:12px;color:#9C7F2B">short</div>'
        b += f'<div class="abs mono" style="left:{x}px;top:{base+10}px;width:{bw}px;text-align:center;font-size:13px;color:#3F5470">M{i+1}</div>'
    b += '<div class="abs" style="left:28px;top:356px;font-size:15px;color:#3F5470;width:888px">Month 14 interest of 2,000 is 1,000 more than the 1,000 left.</div>'
    b += '</div>'
    cards = [("2,000", "a month at full balance", "200,000 x 12% / 12"),
             ("15,000", "left after six months", "24,000 - 9,000 interest"),
             ("Month 14", "when the reserve runs short", "1,000 left vs 2,000 due")]
    for i, (big, cap, sm) in enumerate(cards):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:696px;width:290px;height:128px">'
              f'<div class="abs mono" style="left:20px;top:14px;font-size:38px;line-height:46px;color:#9C7F2B;white-space:nowrap">{big}</div>'
              f'<div class="abs" style="left:20px;top:64px;width:250px;font-size:18px;line-height:22px;font-weight:700">{cap}</div>'
              f'<div class="abs mono" style="left:20px;top:94px;font-size:14px;color:#3F5470;white-space:nowrap">{sm}</div></div>')
    b += ('<div class="panel" style="top:842px;height:74px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">In Vaulted</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:700px;display:flex;align-items:center;font-size:18px;line-height:24px;color:#3F5470">A reserve shows in red when more is marked paid from it than it held.</div></div>')
    foot = ("Illustrative figures: interest on funded balance, 100,000 for months 1-2, 150,000 for 3-4, 200,000 from month 5. "
            "Arithmetic: 24,000 - (1,000 x 2 + 1,500 x 2 + 2,000 x 2) = 15,000. Product line: Vaulted article, Nov 27, 2026.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">INTEREST RESERVES</div></div>'
            f'<h1>How long does a $24,000<br><em>interest reserve last?</em></h1>'
            f'<div class="sub">A $200,000 loan at 12 percent, funded in stages</div>{b}'
            f'<div class="foot" style="top:930px;width:944px;font-size:14px;line-height:20px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"reserve-balance-burn-down-example": ("images/2026-12-13/1727-fb-reserve-balance-burn-down-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
