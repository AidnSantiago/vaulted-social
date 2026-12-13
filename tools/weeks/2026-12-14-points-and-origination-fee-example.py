#!/usr/bin/env python3
"""Graphic for points-and-origination-fee-example. Run from repo root: python3 tools/weeks/2026-12-14-points-and-origination-fee-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

LOAN, PTS, RATE = 265000, 2, 0.11   # illustrative
FEE = LOAN * PTS / 100              # 5,300
I12 = LOAN * RATE                   # 29,150
T12 = FEE + I12                     # 34,450
Y12 = T12 / LOAN * 100              # 13.0
I6 = LOAN * RATE / 2                # 14,575
T6 = FEE + I6                       # 19,875
Y6 = T6 / LOAN * 2 * 100            # 15.0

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
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.seg{position:absolute;top:0;height:44px;display:flex;align-items:center;justify-content:center;font-size:16px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def row(top, cap, fee, intr, total, yld, ylabel):
    sc = 800 / T12
    wf, wi = fee * sc, intr * sc
    b = f'<div class="card" style="left:68px;top:{top}px;width:944px;height:176px">'
    b += f'<div class="abs lbl" style="left:32px;top:20px">{cap}</div>'
    b += f'<div class="abs" style="left:32px;top:56px;width:{wf+wi:.0f}px;height:44px">'
    b += f'<div class="seg mono" style="left:0;width:{wf:.0f}px;background:#C9A84C;color:#0B1F3A;border-radius:6px 0 0 6px">${fee:,.0f}</div>'
    b += f'<div class="seg mono" style="left:{wf:.0f}px;width:{wi:.0f}px;background:#3F5470;color:#fff;border-radius:0 6px 6px 0">${intr:,.0f} interest</div></div>'
    b += f'<div class="abs" style="left:32px;top:118px;font-size:18px;color:#3F5470">Points + interest = <b style="color:#0B1F3A">${total:,.0f}</b></div>'
    b += f'<div class="abs mono" style="right:32px;top:104px;font-size:34px;color:#9C7F2B">{yld:.1f}%</div>'
    b += f'<div class="abs" style="right:32px;top:142px;font-size:13px;color:#5A6B82;text-align:right;width:300px;white-space:nowrap;direction:rtl">{ylabel}</div>'
    return b + '</div>'

def gfx():
    b = ('<div class="card" style="left:68px;top:284px;width:944px;height:96px">'
         '<div class="abs lbl" style="left:32px;top:16px">What 2 points cost</div>'
         f'<div class="abs mono" style="left:32px;top:42px;font-size:30px;line-height:40px;color:#0B1F3A;white-space:nowrap">2% x ${LOAN:,} = <span style="color:#9C7F2B">${FEE:,.0f}</span></div></div>')
    b += row(402, "Held for the full 12 months", FEE, I12, T12, Y12, "of the loan, over 12 months")
    b += row(598, "Repaid at month 6", FEE, I6, T6, Y6, "of the loan, annualized")
    b += ('<div class="panel" style="top:794px;height:82px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">SAME FEE</div>'
          '<div class="abs" style="left:190px;top:0;height:100%;width:730px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">The fee is spread over fewer months, so the annualized yield rises. Points and rates vary by lender.</div></div>')
    foot = ("Sources: New Silver, What are Points on a Hard Money Loan (Nov 19, 2025): each point is one percent of the total loan amount. "
            "AmRes, Hard Money Loan Interest Rates (Jul 16, 2024): points are a fee expressed as a percentage of the loan amount. "
            "Loan, points, rate and term are illustrative. Arithmetic: 265,000 x 0.02 = 5,300; 265,000 x 0.11 = 29,150; 5,300 + 29,150 = 34,450 (13.0%); "
            "month 6: 14,575 + 5,300 = 19,875, x 2 / 265,000 = 15.0%. Simple interest, interest only, fee not compounded.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">POINTS</div></div>'
            f'<h1>What 2 points on $265,000<br><em>does to lender yield</em></h1>'
            f'<div class="sub">An illustrative 11 percent, interest only loan</div>{b}'
            f'<div class="foot" style="top:896px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"points-and-origination-fee-example": ("images/2026-12-20/1347-fb-points-and-origination-fee-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
