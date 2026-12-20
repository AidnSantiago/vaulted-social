#!/usr/bin/env python3
"""Graphic for term-sheet-vs-commitment-letter-basics. Run from repo root: python3 tools/weeks/2026-12-21-term-sheet-vs-commitment-letter-basics.py"""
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
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase;white-space:nowrap}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.li{position:absolute;left:24px;width:416px;font-size:18px;line-height:25px;white-space:nowrap}
.pill{position:absolute;left:24px;padding:6px 14px;border-radius:999px;font-size:15px;white-space:nowrap}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def col(x, title, pill, pillstyle, items):
    h = (f'<div class="card" style="left:{x}px;top:288px;width:464px;height:430px">'
         f'<div class="abs lbl" style="left:24px;top:24px">{title}</div>'
         f'<div class="pill mono" style="top:58px;{pillstyle}">{pill}</div>'
         f'<div class="abs" style="left:24px;top:112px;font-size:15px;font-weight:700;letter-spacing:.12em;color:#3F5470">CAN LIST</div>')
    for i, t in enumerate(items):
        h += f'<div class="li" style="top:{142 + i * 36}px">{t}</div>'
    return h + '</div>'

def gfx():
    b = ('<div class="abs mono" style="left:68px;top:262px;font-size:0"></div>')
    b += col(68, "Term sheet", "Non-binding", "background:#3F5470;color:#fff", [
        "Borrower and purpose", "Loan amount: $265,000", "Rate and fees", "Maturity and payment terms",
        "Collateral and guarantors", "Documents needed to close", "Subject to underwriting"])
    b += col(548, "Commitment letter", "Binding on the lender", "background:#C9A84C;color:#0B1F3A", [
        "Business terms", "Conditions to closing", "No material adverse change", "No shopping competing financing",
        "Accept-by and close-by date", "Comes after full underwriting", "Terms can match the term sheet"])
    b += ('<div class="abs" style="left:68px;top:738px;width:944px;font-size:19px;line-height:27px;color:#0B1F3A">'
          'A $265,000 term sheet is not a commitment to lend. The commitment letter is where the lender commits.</div>')
    b += ('<div class="panel" style="top:800px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;line-height:27px;color:#3F5470">'
          'Takeaway: confirm which document you hold, then read its conditions and dates. A lawyer can review the wording.</div></div>')
    foot = ("Sources: Poyner Spruill, A Refresher on Term Sheets and Commitment Letters (2015-08-13): term sheet parties are generally under no financial or legal obligation; "
            "a commitment letter creates a binding agreement on the part of a lender. PropertyMetrics, How Term Sheets Work for Commercial Real Estate Loans (2019-07-23): "
            "term sheets are non-binding, a commitment is legally binding. $265,000 loan amount illustrative. Terms vary by lender.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">TERM SHEETS, EXPLAINED</div></div>'
            f'<h1>Term sheet or commitment letter?<br><em>Only one commits the lender</em></h1>'
            f'<div class="sub">What each document can list, and which one binds</div>{b}'
            f'<div class="foot" style="top:902px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"term-sheet-vs-commitment-letter-basics": ("images/2026-12-25/0800-fb-term-sheet-vs-commitment-letter-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
