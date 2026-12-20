#!/usr/bin/env python3
"""Graphic for the Fannie Mae Dec 2026 housing forecast. Run from repo root: python3 tools/weeks/2026-12-21-freddie-mac-outlook-dec-2026.py"""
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

def col(x, label, a, b, unit, chg):
    s = f'<div class="card" style="left:{x}px;top:290px;width:300px;height:360px"></div>'
    s += f'<div class="abs lbl" style="left:{x+22}px;top:302px">{label}</div>'
    s += f'<div class="abs" style="left:{x+22}px;top:340px;font-size:16px;color:#5A6B82">2026 forecast</div>'
    s += f'<div class="abs mono" style="left:{x+22}px;top:362px;font-size:38px;color:#3F5470">{a}</div>'
    s += f'<div class="abs" style="left:{x+22}px;top:424px;font-size:16px;color:#5A6B82">2027 forecast</div>'
    s += f'<div class="abs mono" style="left:{x+22}px;top:446px;font-size:38px;color:#9C7F2B">{b}</div>'
    s += f'<div class="abs" style="left:{x+22}px;top:510px;width:256px;font-size:17px;line-height:23px;color:#3F5470">{unit}</div>'
    s += f'<div class="abs mono" style="left:{x+22}px;top:596px;font-size:20px;color:#0B1F3A">{chg}</div>'
    return s

def gfx():
    b = col(68, "30-yr mortgage rate", "6.6%", "7.2%", "annual average", "+0.6 pts")
    b += col(390, "Total home sales", "4,589", "4,506", "thousand units, annual", "-1.8%")
    b += col(712, "Home price index", "2.7%", "0.6%", "Fannie Mae HPI, Q4 to Q4", "slower growth")
    b += ('<div class="panel" style="top:690px;height:110px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Flat prices, higher rates</div>'
          '<div class="abs" style="left:380px;top:0;height:100%;width:540px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Lenders can stress test exit timelines and refinance assumptions against it. A forecast is not a guarantee.</div></div>')
    foot = ("Source: Fannie Mae Economic and Strategic Research, Housing Forecast (December 9, 2026), annual columns. "
            "Arithmetic: 7.2 - 6.6 = 0.6 points; (4,589 - 4,506) / 4,589 = 1.8%.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">MARKET DATA</div><div class="eyebrow">DECEMBER 2026 OUTLOOK</div></div>'
            f'<h1>Fannie Mae forecast for 2027<br><em>Higher rates, fewer sales</em></h1>'
            f'<div class="sub">2026 versus 2027 forecast, as published December 9, 2026</div>{b}'
            f'<div class="foot" style="top:840px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"freddie-mac-outlook-dec-2026": ("images/2026-12-25/1400-li-freddie-mac-outlook-dec-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
