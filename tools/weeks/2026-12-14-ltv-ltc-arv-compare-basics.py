#!/usr/bin/env python3
"""Graphic for ltv-ltc-arv-compare-basics. Run from repo root: python3 tools/weeks/2026-12-14-ltv-ltc-arv-compare-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

PRICE, REHAB, ARV, LOAN, INIT = 190000, 60000, 310000, 210000, 150000  # illustrative
COST = PRICE + REHAB
ROWS = [("Loan to value", "as-is", INIT, PRICE, f"${INIT:,} / ${PRICE:,}"),
        ("Loan to cost", "purchase + rehab", LOAN, COST, f"${LOAN:,} / ${COST:,}"),
        ("Loan to ARV", "projected finished value", LOAN, ARV, f"${LOAN:,} / ${ARV:,}")]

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
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470;white-space:nowrap}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14.5px;line-height:21px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ('<div class="abs lbl" style="left:68px;top:280px">$190,000 purchase, $60,000 rehab, $310,000 ARV, $210,000 loan</div>')
    top = 316
    BW = 440
    for i, (name, base, num, den, calc) in enumerate(ROWS):
        y = top + i * 136
        pct = num / den * 100
        track = BW
        fill = round(BW * num / den)
        gold = i == 2
        b += (f'<div class="card" style="left:68px;top:{y}px;width:944px;height:118px">'
              f'<div class="abs" style="left:24px;top:16px;font-size:22px;font-weight:700">{name}</div>'
              f'<div class="abs" style="left:24px;top:46px;font-size:16px;color:#3F5470;width:230px">on {base} value</div>'
              if i == 0 else
              f'<div class="card" style="left:68px;top:{y}px;width:944px;height:118px">'
              f'<div class="abs" style="left:24px;top:16px;font-size:22px;font-weight:700">{name}</div>'
              f'<div class="abs" style="left:24px;top:46px;font-size:16px;color:#3F5470;width:230px">on {base}</div>')
        b += (f'<div class="abs mono" style="left:24px;top:80px;font-size:17px;color:#9C7F2B;white-space:nowrap">{calc}</div>'
              f'<div class="abs" style="left:290px;top:42px;width:{track}px;height:34px;border-radius:8px;background:#E4DFD0"></div>'
              f'<div class="abs" style="left:290px;top:42px;width:{fill}px;height:34px;border-radius:8px;background:{"#C9A84C" if gold else "#3F5470"}"></div>'
              f'<div class="abs mono" style="right:24px;top:26px;font-size:40px;line-height:48px;color:{"#9C7F2B" if gold else "#0B1F3A"};white-space:nowrap">{pct:.1f}%</div></div>')
    b += ('<div class="panel" style="top:736px;height:98px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:29px;color:#0B1F3A">'
          'Sources define LTV against appraised value or against ARV. Name the value and the loan amount behind each ratio.</div></div>')
    foot = ("Sources: Kiavi, ltv vs. ltc (posted May 10, 2023; updated July 2026); Backflip, LTC, LTV and LtPP (published Mar 21, 2025). "
            "Amounts are illustrative. As-is value assumed equal to the $190,000 price; $150,000 funded at closing. "
            "Arithmetic: 190,000 + 60,000 = 250,000; 150,000 / 190,000 = 78.9%; 210,000 / 250,000 = 84.0%; 210,000 / 310,000 = 67.7%.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">LEVERAGE RATIOS</div></div>'
            '<h1>One flip, three ratios,<br><em>three different answers</em></h1>'
            '<div class="sub">LTV, LTC and loan to ARV, illustrative example</div>'
            f'{b}<div class="foot" style="top:858px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"ltv-ltc-arv-compare-basics": ("images/2026-12-17/0825-fb-ltv-ltc-arv-compare-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
