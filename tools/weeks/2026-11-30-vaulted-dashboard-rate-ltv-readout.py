#!/usr/bin/env python3
"""Graphic for vaulted-dashboard-rate-ltv-readout. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-dashboard-rate-ltv-readout.py"""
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
.foot{position:absolute;left:68px;width:760px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.bar{position:absolute;top:14px;height:34px;border-radius:6px;background:linear-gradient(180deg,#5B7DAE,#3F5E8E);color:#fff;display:flex;align-items:center;justify-content:center;font-size:17px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    loans = [(100000, 11, "$100,000", "$11,000"), (200000, 12, "$200,000", "$24,000"), (300000, 10, "$300,000", "$30,000")]
    b = '<div class="abs lbl" style="left:68px;top:284px">Illustrative loans: balance, rate, interest a year</div>'
    for i, (bal, r, bs, ints) in enumerate(loans):
        y = 316 + i * 74
        w = round(bal / 300000 * 330)
        b += (f'<div class="card" style="left:68px;top:{y}px;width:944px;height:62px">'
              f'<div class="abs mono" style="left:22px;top:0;height:100%;display:flex;align-items:center;font-size:22px">{bs}</div>'
              f'<div class="bar" style="left:190px;width:{w}px"><span class="mono">{r}%</span></div>'
              f'<div class="abs mono" style="left:560px;top:0;height:100%;display:flex;align-items:center;font-size:20px;color:#3F5470">{r}% = {ints} a year</div></div>')
    b += ('<div class="card" style="left:68px;top:546px;width:462px;height:132px">'
          '<div class="abs lbl" style="left:24px;top:18px;color:#3F5470">Simple average of rates</div>'
          '<div class="abs mono" style="left:24px;top:48px;font-size:46px;line-height:54px;color:#3F5470">11.00%</div>'
          '<div class="abs" style="left:24px;top:100px;font-size:15px;color:#5A6B82">(11 + 12 + 10) / 3</div></div>')
    b += ('<div class="card" style="left:550px;top:546px;width:462px;height:132px;border:2px solid #C9A84C">'
          '<div class="abs lbl" style="left:24px;top:18px">Weighted by balance</div>'
          '<div class="abs mono" style="left:24px;top:48px;font-size:46px;line-height:54px;color:#9C7F2B">10.83%</div>'
          '<div class="abs" style="left:24px;top:100px;font-size:15px;color:#5A6B82">$65,000 / $600,000 lent</div></div>')
    b += ('<div class="card" style="left:68px;top:706px;width:944px;height:70px">'
          '<div class="abs lbl" style="left:26px;top:0;height:100%;display:flex;align-items:center">In Vaulted</div>'
          '<div class="abs" style="left:190px;top:0;height:100%;width:740px;display:flex;align-items:center;font-size:20px;line-height:27px;font-weight:700">Dashboard analytics: a chart and a year-to-date tile, plus a rate and an LTV.</div></div>')
    b += ('<div class="panel" style="top:800px;height:84px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">Weight by balance</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:520px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">The biggest loan has the lowest rate, which pulls the portfolio rate below the simple average.</div></div>')
    foot = ("Source: Vaulted (vaultedonline.com) product backlog, Dashboard analytics, PR 57, Nov 7 2026, source dated 2026-11-08. "
            "Loans are illustrative. Arithmetic: 100,000 x 11% + 200,000 x 12% + 300,000 x 10% = $65,000; $65,000 / $600,000 = 10.83%.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">DASHBOARD ANALYTICS</div></div>'
            f'<h1>Read the rate by balance,<br><em>not by loan count</em></h1>'
            f'<div class="sub">Same three loans, two different answers</div>{b}'
            f'<div class="foot" style="top:906px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"dashboard-rate-ltv-readout": ("images/2026-12-04/1727-fb-vaulted-dashboard-rate-ltv-readout.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
