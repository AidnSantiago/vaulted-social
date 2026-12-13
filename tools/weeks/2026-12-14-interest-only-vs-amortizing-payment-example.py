#!/usr/bin/env python3
"""Graphic for interest-only vs amortizing payment example. Run from repo root: python3 tools/weeks/2026-12-14-interest-only-vs-amortizing-payment-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute} .mono{font-family:'DejaVu Sans Mono',Menlo,monospace;font-weight:700}
.hdr{position:absolute;left:68px;top:54px;display:flex;align-items:center;gap:16px}
.tag{padding:7px 16px;border-radius:999px;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:15px;letter-spacing:.18em}
.eyebrow{font-size:15px;font-weight:700;letter-spacing:.2em;color:#3F5470}
h1{position:absolute;left:68px;top:104px;font-family:Georgia,'Liberation Serif',serif;font-size:45px;line-height:54px;white-space:nowrap}
h1 em{font-style:normal;color:#9C7F2B}
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.big{font-size:56px;line-height:62px;color:#0B1F3A}
.txt{font-size:19px;line-height:26px;color:#3F5470}
.bar{position:absolute;height:34px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">$150,000 at 9.5 percent, month one</div>'
    b += ('<div class="card" style="left:68px;top:322px;width:458px;height:300px">'
          '<div class="abs lbl" style="left:24px;top:22px">Interest-only</div>'
          '<div class="abs mono big" style="left:24px;top:54px">$1,187.50</div>'
          '<div class="abs txt" style="left:24px;top:132px;width:410px">Payment per month. All of it is interest.</div>'
          '<div class="bar" style="left:24px;top:196px;width:410px;background:#3F5470;color:#fff">$1,187.50 interest</div>'
          '<div class="abs txt" style="left:24px;top:244px;width:410px">Balance stays $150,000.</div></div>')
    b += ('<div class="card" style="left:554px;top:322px;width:458px;height:300px;border-color:#C9A84C;border-width:2px">'
          '<div class="abs lbl" style="left:24px;top:22px">Fully amortizing, 30 years</div>'
          '<div class="abs mono big" style="left:24px;top:54px;color:#9C7F2B">$1,261.28</div>'
          '<div class="abs txt" style="left:24px;top:132px;width:410px">Payment per month. Principal and interest.</div>'
          '<div class="bar" style="left:24px;top:196px;width:376px;background:#3F5470;color:#fff">$1,187.50 interest</div>'
          '<div class="bar" style="left:400px;top:196px;width:34px;background:#C9A84C;color:#0B1F3A"></div>'
          '<div class="abs txt" style="left:24px;top:244px;width:410px">$73.78 reduces principal in month one.</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:660px">The gap</div>'
    b += ('<div class="card" style="left:68px;top:696px;width:944px;height:100px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:29px;color:#0B1F3A">'
          'Only $73.78 apart a month. If interest-only runs to maturity, the full $150,000 is still owed.</div></div>')
    b += ('<div class="panel" style="top:826px;height:76px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:28px;color:#0B1F3A">'
          'Check which structure the note uses before you quote a payment.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PAYMENT STRUCTURE</div></div>'
            '<h1>Same loan, same rate,<br><em>two different payments</em></h1>'
            '<div class="sub">Interest-only vs fully amortizing, illustrative example</div>'
            f'{b}<div class="foot" style="top:918px;width:900px">Sources: Chase, Last Edited Sep 18, 2026; Rocket Mortgage, updated Nov 20, 2025. Illustrative inputs; arithmetic: 150,000 x 0.095 / 12 = 1,187.50; level 30-year payment 1,261.28; 1,261.28 - 1,187.50 = 73.78.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"interest-only-vs-amortizing-payment-example": ("images/2026-12-14/1727-fb-interest-only-vs-amortizing-payment-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
