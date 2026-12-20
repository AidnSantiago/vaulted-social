#!/usr/bin/env python3
"""Graphic for fhfa-hpi-q3-2026. Run from repo root: python3 tools/weeks/2026-12-21-fhfa-hpi-q3-2026.py"""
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

def gfx():
    b = '<div class="card" style="left:68px;top:272px;width:944px;height:430px"></div>'
    rows = [("Washington, DC-MD", "-4.9%", 285300, "#5A6B82"),
            ("U.S. national", "+2.5%", 307500, "#3F5470"),
            ("Greensboro-High Point, NC", "+8.9%", 326700, "#9C7F2B")]
    # bars: scale 270k -> 0 width ; 340k -> 560px
    for i, (name, pct, val, col) in enumerate(rows):
        y = 298 + i * 118
        w = int((val - 250000) / (340000 - 250000) * 540)
        b += f'<div class="abs lbl" style="left:92px;top:{y}px">{name}</div>'
        b += (f'<div class="abs" style="left:92px;top:{y+28}px;width:{w}px;height:56px;border-radius:8px;background:{col}"></div>')
        b += f'<div class="abs mono" style="left:{92+w+16}px;top:{y+36}px;font-size:28px;white-space:nowrap">${val:,}</div>'
        b += f'<div class="abs mono" style="left:790px;top:{y+34}px;font-size:30px;color:#3F5470;white-space:nowrap">{pct}</div>'
    b += '<div class="abs" style="left:92px;top:652px;font-size:15px;color:#5A6B82">Bar length starts at $250,000. Illustrative: $300,000 ARV moved by each annual change.</div>'
    b += ('<div class="panel" style="top:730px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:23px;color:#9C7F2B">National index = context</div>'
          '<div class="abs" style="left:430px;top:0;height:100%;width:490px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Lenders can anchor ARV and LTV on local comparable sales, not the headline.</div></div>')
    foot = ("Source: FHFA, House Price Index news release for Q3 2026 (Nov 24, 2026): 2.5 percent year over year; 82 of the 100 largest metro areas rose; "
            "Greensboro-High Point +8.9 percent, Washington, DC-MD -4.9 percent. ARV is illustrative. "
            "Arithmetic: 300,000 x 0.951 = 285,300; x 1.025 = 307,500; x 1.089 = 326,700.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">MARKET DATA</div><div class="eyebrow">FHFA HOUSE PRICE INDEX, Q3 2026</div></div>'
            f'<h1>One national number<br><em>Very different local ARVs</em></h1>'
            f'<div class="sub">Annual price change, Q3 2025 to Q3 2026, on an illustrative $300,000 ARV</div>{b}'
            f'<div class="foot" style="top:858px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"fhfa-hpi-q3-2026": ("images/2026-12-26/0932-fb-fhfa-hpi-q3-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
