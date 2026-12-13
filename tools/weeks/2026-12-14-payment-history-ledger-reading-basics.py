#!/usr/bin/env python3
"""Graphic for payment-history-ledger-reading-basics. Run from repo root: python3 tools/weeks/2026-12-14-payment-history-ledger-reading-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BAL, RATE, PAY, FEE = 240000, 10, 2000, 120   # illustrative
INT = BAL * RATE / 100 / 12                    # 2000.0
PRINC = PAY - INT                              # 0.0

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
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.th{position:absolute;top:18px;font-size:14px;font-weight:700;letter-spacing:.12em;color:#9C7F2B;text-transform:uppercase;white-space:nowrap}
.td{position:absolute;font-size:18px;color:#0B1F3A;white-space:nowrap}
.n{font-family:'DejaVu Sans Mono',Menlo,monospace;font-weight:700;font-size:18px;text-align:right}
.hl{position:absolute;left:12px;width:920px;height:46px;border-radius:8px;background:rgba(201,168,76,.18)}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    # columns: x, width(right-aligned numbers)
    heads = [("Date", 24, None), ("Entry", 130, None), ("Interest", 400, 150), ("Principal", 560, 130), ("Fee owed", 700, 110), ("Balance", 800, 120)]
    b = '<div class="card" style="left:68px;top:284px;width:944px;height:392px">'
    for h, x, w in heads:
        al = f";width:{w}px;text-align:right" if w else ""
        b += f'<div class="th" style="left:{x}px{al}">{h}</div>'
    b += '<div class="abs" style="left:24px;right:24px;top:52px;height:1px;background:rgba(11,31,58,.2)"></div>'
    rows = [
        ("Day 1", "Opening balance", "", "", "", "$240,000", False),
        ("Day 1", "Interest for the month", f"+${INT:,.0f}", "", "", "$240,000", False),
        ("Day 8", f"Payment received ${PAY:,}", f"-${PAY:,}", f"${PRINC:,.0f}", "", "$240,000", True),
        ("Day 8", "Late fee charged", "", "", f"+${FEE}", "$240,000", False),
        ("Day 31", "Owed at month end", "$0", "", f"${FEE}", "$240,000", False),
    ]
    y = 64
    for d, e, i, p, f, bal, hi in rows:
        if hi:
            b += f'<div class="hl" style="top:{y-6}px"></div>'
        b += f'<div class="td" style="left:24px;top:{y+6}px">{d}</div><div class="td" style="left:130px;top:{y+6}px">{e}</div>'
        for val, x, w in ((i, 400, 150), (p, 560, 130), (f, 700, 110), (bal, 800, 120)):
            if val:
                b += f'<div class="abs n" style="left:{x}px;top:{y+6}px;width:{w}px">{val}</div>'
        y += 60
    b += '<div class="abs" style="left:24px;top:362px;font-size:14px;color:#5A6B82">Highlighted row: the whole payment went to interest, so principal paid is $0.</div>'
    b += '</div>'
    b += ('<div class="panel" style="top:704px;height:100px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">CHECK</div>'
          '<div class="abs" style="left:130px;top:0;height:100%;width:790px;display:flex;align-items:center;font-size:19px;line-height:27px;color:#3F5470">'
          '$240,000 x 10 percent / 12 = $2,000 interest. $2,000 payment - $2,000 interest = $0 principal. How payments are applied varies by loan documents.</div></div>')
    foot = ("Sources: CFPB, 12 CFR 1026.41 periodic statements for residential mortgage loans (page undated, accessed 2026-12-13): the transaction activity list includes the date, a brief description and the amount of each transaction. "
            "LendingTree, How to read a mortgage statement (page undated, accessed 2026-12-13): the transaction activity section shows how last month's payment was applied and whether a late fee was charged. "
            "Balance, rate, payment and fee are illustrative. Arithmetic: 240,000 x 0.10 / 12 = 2,000; 2,000 - 2,000 = 0.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PAYMENT HISTORY</div></div>'
            f'<h1>One month on a $240,000 loan<br><em>read the ledger line by line</em></h1>'
            f'<div class="sub">Illustrative: 10 percent rate, $2,000 payment, $120 late fee</div>{b}'
            f'<div class="foot" style="top:832px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"payment-history-ledger-reading-basics": ("images/2026-12-18/1247-fb-payment-history-ledger-reading-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
