#!/usr/bin/env python3
"""Graphic for day-count-30-360-vs-actual-365-example. Run from repo root: python3 tools/weeks/2026-12-21-day-count-30-360-vs-actual-365-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BAL, RATE, DAYS = 412000, 0.105, 31   # illustrative
A = BAL * RATE / 12                    # 3605.00 (30/360, full month)
B = BAL * RATE * DAYS / 365            # 3674.14
C = BAL * RATE * DAYS / 360            # 3725.17
SPREAD = C - A                         # 120.17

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
    b = ""
    rows = [("30/360", "Every month counts as 30 days", "30 days over a 360 day year", A, "#3F5470"),
            ("Actual/365", "31 real days over 365", "interest rate divided by 365", B, "#9C7F2B"),
            ("Actual/360", "31 real days over 360", "interest rate divided by 360", C, "#0B1F3A")]
    maxv = C
    for i, (name, l1, l2, v, col) in enumerate(rows):
        y = 284 + i * 128
        w = int(520 * v / maxv)
        b += (f'<div class="card" style="left:68px;top:{y}px;width:944px;height:112px">'
              f'<div class="abs lbl" style="left:28px;top:16px">{name}</div>'
              f'<div class="abs" style="left:28px;top:44px;font-size:17px;color:#3F5470">{l1}</div>'
              f'<div class="abs" style="left:28px;top:70px;font-size:15px;color:#5A6B82">{l2}</div>'
              f'<div class="abs" style="left:300px;top:20px;width:{w}px;height:30px;border-radius:6px;background:{col}"></div>'
              f'<div class="abs mono" style="left:300px;top:60px;font-size:30px;line-height:36px;color:{col};white-space:nowrap">${v:,.2f}</div></div>')
    b += ('<div class="panel" style="top:680px;height:100px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:26px;color:#9C7F2B">'
          f'${SPREAD:,.2f}</div>'
          '<div class="abs" style="left:190px;top:0;height:100%;width:740px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'apart in one month on the same loan. The loan documents state the day count, which can vary.</div></div>')
    foot = ("Sources: Property Metrics, 30/360 vs Actual/360 vs Actual/365 (updated Jan 3, 2023); Corporate Finance Institute, Day Count Convention (Aug 19, 2020); "
            "Margill, 30/360 and Actual/365 (Jan 11, 2026). Balance, rate and 31 day month are illustrative. "
            "Arithmetic: 412,000 x 0.105 / 12 = 3,605.00; x 31 / 365 = 3,674.14; x 31 / 360 = 3,725.17; 3,725.17 - 3,605.00 = 120.17.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">DAY COUNT</div></div>'
            f'<h1>One loan, three interest bills<br><em>30/360, actual/365, actual/360</em></h1>'
            f'<div class="sub">Illustrative: $412,000 at 10.5 percent, a 31 day month</div>{b}'
            f'<div class="foot" style="top:812px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"day-count-30-360-vs-actual-365-example": ("images/2026-12-21/1727-fb-day-count-30-360-vs-actual-365-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
