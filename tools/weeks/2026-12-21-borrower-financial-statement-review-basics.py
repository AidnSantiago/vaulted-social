#!/usr/bin/env python3
"""Graphic for borrower-financial-statement-review-basics. Run from repo root: python3 tools/weeks/2026-12-21-borrower-financial-statement-review-basics.py"""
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
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470;white-space:nowrap}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.num{position:absolute;left:22px;top:20px;width:38px;height:38px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:20px;display:flex;align-items:center;justify-content:center}
.ct{position:absolute;left:22px;top:72px;width:246px;font-size:21px;line-height:26px;font-weight:700}
.cd{position:absolute;left:22px;top:136px;width:246px;font-size:17px;line-height:23px;color:#3F5470}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;white-space:nowrap}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def cards():
    items = [("1", "Match assets to statements", "Compare each listed asset to bank and investment statements."),
             ("2", "Find contingent liabilities", "Look for other loans the borrower has guaranteed."),
             ("3", "Compare liquidity to the loan", "Weigh the cash that checks out against the loan amount.")]
    h = ""
    for i, (n, t, d) in enumerate(items):
        x = 68 + i * 327
        h += (f'<div class="card" style="left:{x}px;top:278px;width:290px;height:230px"><div class="num">{n}</div>'
              f'<div class="ct">{t}</div><div class="cd" style="top:{136}px">{d}</div></div>')
    return h

def bar():
    # bar width 944 = $180,000 loan; $60,000 = 1/3
    return ('<div class="card" style="left:68px;top:526px;width:944px;height:196px"></div>'
            '<div class="abs lbl" style="left:92px;top:544px">ILLUSTRATIVE LIQUIDITY CHECK</div>'
            '<div class="abs" style="left:92px;top:582px;width:896px;height:44px;border-radius:8px;background:rgba(63,84,112,.16)"></div>'
            '<div class="abs mono" style="left:92px;top:582px;width:299px;height:44px;border-radius:8px;background:#C9A84C;color:#0B1F3A;font-size:20px;line-height:44px;padding-left:14px;white-space:nowrap">$60,000</div>'
            '<div class="abs mono" style="left:740px;top:582px;width:226px;height:44px;font-size:18px;line-height:44px;color:#3F5470;text-align:right;white-space:nowrap">$180,000 loan</div>'
            '<div class="abs" style="left:92px;top:648px;width:896px;font-size:19px;line-height:27px;color:#0B1F3A">'
            '$60,000 of listed cash is <b>33.3 percent</b> of a $180,000 loan, before any of it is verified or any guarantees are counted.</div>')

def gfx():
    b = cards() + bar()
    b += ('<div class="panel" style="top:748px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;line-height:27px;color:#3F5470">'
          'Takeaway: a listed number is a claim until it is checked against statements and guarantees.</div></div>')
    foot = ("Sources: SitusAMC, More lenders verifying guarantor assets and after origination (June 2025): liquidity analysis includes detailed review of bank and investment statements. "
            "PropertyMetrics, Personal Financial Statement (updated 2023-02-02): contingent liabilities are other loans the sponsors have guaranteed. "
            "Dollar amounts illustrative. Arithmetic: 60,000 / 180,000 = 33.3 percent. Practice varies by lender.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">BORROWER REVIEW, EXPLAINED</div></div>'
            f'<h1>Reviewing a borrower statement<br><em>Check it before you lean on it</em></h1>'
            f'<div class="sub">Three checks a lender can run on a personal financial statement</div>{b}'
            f'<div class="foot" style="top:856px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"borrower-financial-statement-review-basics": ("images/2026-12-27/1727-fb-borrower-financial-statement-review-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
