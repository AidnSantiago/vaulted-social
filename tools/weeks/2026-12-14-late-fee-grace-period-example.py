#!/usr/bin/env python3
"""Graphic for late-fee-grace-period-example. Run from repo root: python3 tools/weeks/2026-12-14-late-fee-grace-period-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

PAY, GRACE, PCT = 2850, 5, 5   # illustrative
FEE = PAY * PCT / 100          # 142.50
TOTAL = PAY + FEE              # 2,992.50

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
.day{position:absolute;top:56px;width:80px;height:56px;display:flex;align-items:center;justify-content:center;font-size:22px;border-radius:8px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="card" style="left:68px;top:284px;width:944px;height:196px">'
    b += '<div class="abs lbl" style="left:32px;top:20px">Days of the month, payment due on the 1st</div>'
    for i in range(10):
        d = i + 1
        x = 32 + i * 89
        if d == 1: st = "background:#0B1F3A;color:#fff"
        elif d <= 6: st = "background:#E8D9A8;color:#0B1F3A"
        else: st = "background:#3F5470;color:#fff"
        b += f'<div class="day mono" style="left:{x}px;{st}">{d}</div>'
    b += '<div class="abs" style="left:32px;top:128px;font-size:16px;line-height:22px;color:#3F5470;width:880px">Dark navy: due date. Gold: 5 day grace period, days 2 to 6. Steel: grace period closed, fee applies from day 7.</div>'
    b += '<div class="abs" style="left:32px;top:158px;font-size:14px;color:#5A6B82">Whether the due date counts toward the grace period is set by the loan documents.</div>'
    b += '</div>'
    for i, (cap, big, sm, col) in enumerate([
        ("Paid on the 5th", f"${PAY:,}", "inside the grace period, no fee", "#9C7F2B"),
        ("Paid on the 8th", f"${TOTAL:,.2f}", f"${PAY:,} + ${FEE:,.2f} fee (5 percent)", "#9C7F2B")]):
        x = 68 + i * 480
        b += (f'<div class="card" style="left:{x}px;top:508px;width:464px;height:160px">'
              f'<div class="abs lbl" style="left:24px;top:20px">{cap}</div>'
              f'<div class="abs mono" style="left:24px;top:50px;font-size:44px;line-height:54px;color:{col};white-space:nowrap">{big}</div>'
              f'<div class="abs" style="left:24px;top:114px;font-size:17px;color:#3F5470;white-space:nowrap">{sm}</div></div>')
    b += ('<div class="panel" style="top:696px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">FEE</div>'
          '<div class="abs" style="left:110px;top:0;height:100%;width:810px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">$2,850 x 5 percent = $142.50. Fee amounts and grace periods come from the loan documents and vary by state and lender.</div></div>')
    foot = ("Sources: CFPB, What are late fees on a mortgage? (reviewed Apr 3, 2024): late fees can be charged only as the mortgage documents authorize; state law may also limit them. "
            "Stripe, Late fees explained (Feb 26, 2026): if a grace period is included, the late fee applies only when that window closes. "
            "Payment, grace period and fee rate are illustrative. Arithmetic: 2,850 x 0.05 = 142.50; 2,850 + 142.50 = 2,992.50.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">LATE FEES</div></div>'
            f'<h1>A $2,850 payment, late<br><em>and the grace period</em></h1>'
            f'<div class="sub">An illustrative 5 day grace period and 5 percent late fee</div>{b}'
            f'<div class="foot" style="top:822px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"late-fee-grace-period-example": ("images/2026-12-14/1247-fb-late-fee-grace-period-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
