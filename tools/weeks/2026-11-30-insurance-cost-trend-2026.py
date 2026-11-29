#!/usr/bin/env python3
"""Graphic for insurance-cost-trend-2026. Run from repo root: python3 tools/weeks/2026-11-30-insurance-cost-trend-2026.py"""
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
.foot{position:absolute;left:68px;width:944px;font-size:14.5px;line-height:21px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.gold{color:#9C7F2B}.steel{color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

PREM, UP = 2400, 0.20           # illustrative
NEW = PREM * (1 + UP); EXTRA = NEW - PREM; MONTH = EXTRA / 12
assert (NEW, EXTRA, MONTH) == (2880, 480, 40)

def stat(x, big, cap, small):
    return (f'<div class="card" style="left:{x}px;top:318px;width:300px;height:150px">'
            f'<div class="abs mono gold" style="left:20px;top:20px;font-size:46px;line-height:54px">{big}</div>'
            f'<div class="abs" style="left:20px;top:80px;width:260px;font-size:19px;line-height:23px;font-weight:700">{cap}</div>'
            f'<div class="abs steel" style="left:20px;top:114px;width:260px;font-size:15px;line-height:20px">{small}</div></div>')

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">What the data shows (national average)</div>'
    b += stat(68, "+12%", "in 2025", "home insurance costs")
    b += stat(390, "+2.2%", "first half of 2026", "home insurance costs")
    b += stat(712, "$3,012", "a year", "national average cost")
    b += '<div class="abs lbl" style="left:68px;top:508px">Illustrative renewal: premium up 20%</div>'
    track = 640; S = track / NEW
    for y, name, w, cls in ((548, "Before", PREM, "#5B7DAE"), (618, "After", NEW, "#C9A84C")):
        b += f'<div class="abs" style="left:68px;top:{y}px;width:100px;height:52px;display:flex;align-items:center;font-size:20px;font-weight:700">{name}</div>'
        b += f'<div class="abs mono" style="left:176px;top:{y}px;width:{w*S:.0f}px;height:52px;border-radius:8px;background:{cls};color:#0B1F3A;display:flex;align-items:center;padding-left:16px;font-size:21px">${w:,.0f}</div>'
    b += (f'<div class="abs" style="left:{176+PREM*S:.0f}px;top:688px;width:0;height:0"></div>')
    b += '<div class="card" style="left:850px;top:548px;width:162px;height:122px"><div class="abs mono gold" style="left:16px;top:18px;font-size:30px">+$480</div><div class="abs steel" style="left:16px;top:62px;width:130px;font-size:16px;line-height:21px">a year, or $40 a month</div></div>'
    b += ('<div class="panel" style="top:722px;height:100px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:23px">CARRY COSTS MOVE</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:520px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Lenders can ask for the current premium and run carry numbers on that figure.</div></div>')
    foot = ("Source: Insurify, home insurance rate analysis (Sept 15, 2026): costs rose 12% in 2025 and 2.2% in the first half of 2026; national average $3,012 a year. "
            "Insurance Journal (Bloomberg), Mar 18, 2026: premiums jumped 12% in 2025. Illustrative: $2,400 x 1.20 = $2,880; $2,880 - $2,400 = $480; $480 / 12 = $40.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">MARKET DATA</div><div class="eyebrow">INSURANCE AND CARRY COSTS</div></div>'
            f'<h1>Home insurance rose 12% in 2025,<br><em>then 2.2% more in 2026</em></h1>'
            f'<div class="sub">Insurify national averages &middot; illustrative renewal example</div>'
            f'{b}<div class="foot" style="top:850px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"insurance-cost-trend-2026": ("images/2026-12-04/0800-fb-insurance-cost-trend-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
