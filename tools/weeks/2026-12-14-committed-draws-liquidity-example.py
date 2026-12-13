#!/usr/bin/env python3
"""Graphic for committed-draws-liquidity-example. Run from repo root: python3 tools/weeks/2026-12-14-committed-draws-liquidity-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CASH, UNFUNDED, NEWLOAN = 1200000, 850000, 210000  # illustrative
FREE = CASH - UNFUNDED
LEFT = FREE - NEWLOAN
# (label, sub, start, end, color, value text, value color)
ROWS = [("Cash on hand", "", 0, CASH, "#3F5470", f"${CASH:,}", "#0B1F3A"),
        ("Unfunded draws", "promised, not yet paid", FREE, CASH, "#B8B2A0", f"-${UNFUNDED:,}", "#3F5470"),
        ("Uncommitted cash", "", 0, FREE, "#C9A84C", f"${FREE:,}", "#9C7F2B"),
        ("New loan", "funded at closing", LEFT, FREE, "#B8B2A0", f"-${NEWLOAN:,}", "#3F5470"),
        ("Still uncommitted", "", 0, LEFT, "#C9A84C", f"${LEFT:,}", "#9C7F2B")]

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
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14.5px;line-height:21px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ''
    top, h, gap = 282, 82, 8
    X0, W = 330, 410
    for i, (name, sub, s, e, col, vt, vc) in enumerate(ROWS):
        y = top + i * (h + gap)
        x = X0 + round(W * s / CASH)
        w = round(W * (e - s) / CASH)
        b += (f'<div class="card" style="left:68px;top:{y}px;width:944px;height:{h}px">'
              f'<div class="abs" style="left:24px;top:{16 if sub else 28}px;font-size:22px;font-weight:700;white-space:nowrap">{name}</div>'
              + (f'<div class="abs" style="left:24px;top:46px;font-size:16px;color:#3F5470;white-space:nowrap">{sub}</div>' if sub else '')
              + f'<div class="abs" style="left:{X0-68}px;top:24px;width:{W}px;height:32px;border-radius:7px;background:#ECE8DB"></div>'
              f'<div class="abs" style="left:{x-68}px;top:24px;width:{w}px;height:32px;border-radius:7px;background:{col}"></div>'
              f'<div class="abs mono" style="right:24px;top:17px;font-size:32px;line-height:44px;color:{vc};white-space:nowrap">{vt}</div></div>')
    b += ('<div class="panel" style="top:752px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:29px">'
          'Before saying yes to a new loan, subtract what is already promised to open construction draws.</div></div>')
    foot = ("Sources: Office of the Comptroller of the Currency, Commercial Real Estate Lending (v2.0, Mar 2022; updated Mar 20, 2025); "
            "Federal Reserve, Interagency Policy Statement on Funding and Liquidity Risk Management (Mar 17, 2010); "
            "Capital Connect, Rehab draws (page undated, accessed 2026-12-13). Amounts are illustrative. "
            "Arithmetic: 1,200,000 - 850,000 = 350,000; 350,000 - 210,000 = 140,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">LIQUIDITY</div></div>'
            '<h1>Cash on hand is not<br><em>cash available</em></h1>'
            '<div class="sub">Illustrative: $1,200,000 cash, $850,000 in unfunded draws</div>'
            f'{b}<div class="foot" style="top:856px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"committed-draws-liquidity-example": ("images/2026-12-17/1727-fb-committed-draws-liquidity-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
