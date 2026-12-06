#!/usr/bin/env python3
"""Graphic for investor statement gap. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-li-investor-statement-gap.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute}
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
.num{font-family:Georgia,serif;font-weight:700;font-size:36px}
.txt{font-size:19px;line-height:26px;color:#3F5470}
.row{position:absolute;left:68px;width:944px;height:56px;border-radius:12px;background:#fff;border:1px solid rgba(11,31,58,.16);display:flex;align-items:center}
.row .n{width:70px;text-align:center;font-family:Georgia,serif;font-weight:700;font-size:30px;color:#9C7F2B}
.row .t{font-size:23px;font-weight:700}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:280px">One month, one fund (worked example)</div>'
    cards = [("Collected", "$15,500", "of $18,000 due"), ("After expenses", "$14,500", "$1,000 of expenses"),
             ("Distributed", "$15,000", "paid to investors"), ("The gap", "$500", "paid out above intake")]
    for i, (l, n, s) in enumerate(cards):
        x = 68 + i * 242
        gold = ' style="left:%dpx;top:312px;width:220px;height:140px;border:2px solid #C9A84C"' % x if i == 3 else ' style="left:%dpx;top:312px;width:220px;height:140px"' % x
        b += (f'<div class="card"{gold}><div class="abs lbl" style="left:18px;top:16px;font-size:13px">{l}</div>'
              f'<div class="abs num" style="left:18px;top:46px">{n}</div><div class="abs txt" style="left:18px;top:96px;font-size:16px">{s}</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:484px">Five items a monthly statement should show</div>'
    items = ["Their capital and their share of the fund", "What they were paid, and for which period", "Where the money is",
             "What came in against what went out", "Loans that are not paying"]
    for i, t in enumerate(items):
        b += f'<div class="row" style="top:{512+i*64}px"><div class="n">{i+1}</div><div class="t">{t}</div></div>'
    b += ('<div class="panel" style="top:840px;height:62px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;color:#0B1F3A">'
          'If payouts run ahead of collections, say so and say why.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INVESTOR REPORTING</div><div class="eyebrow">MONTHLY STATEMENT</div></div>'
            '<h1>Payouts ran $500 ahead.<br><em>Will investors see why?</em></h1>'
            '<div class="sub">What a monthly investor statement can show</div>'
            f'{b}<div class="foot" style="top:918px;width:900px;font-size:13px;line-height:18px">Source: Vaulted (vaultedonline.com) article, What private-money investors expect in a monthly statement, 2026-11-30. Arithmetic: 15,500 - 1,000 = 14,500; 15,000 - 14,500 = 500.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"vaulted-li-investor-statement-gap": ("images/2026-12-09/1709-li-vaulted-li-investor-statement-gap.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
