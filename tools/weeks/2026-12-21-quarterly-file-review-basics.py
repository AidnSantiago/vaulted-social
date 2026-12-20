#!/usr/bin/env python3
"""Graphic for quarterly-file-review-basics. Run from repo root: python3 tools/weeks/2026-12-21-quarterly-file-review-basics.py"""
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
.card{position:absolute;left:68px;width:944px;height:80px;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{position:absolute;left:24px;top:0;height:100%;width:180px;display:flex;align-items:center;font-size:15px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.q{position:absolute;left:210px;top:0;height:100%;width:710px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#0B1F3A}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ROWS = [("Insurance", "Is coverage still in force?"),
        ("Taxes", "Are property taxes current?"),
        ("Payments", "Does the history match the loan terms?"),
        ("Maturity", "Is the date close, and is the exit still credible?"),
        ("Collateral", "Do recent photos show deferred maintenance?")]

def gfx():
    b = ('<div class="abs" style="left:68px;top:268px;width:944px;height:60px;border-radius:12px;background:#0B1F3A;color:#F0EDE4;display:flex;align-items:center;padding-left:24px;font-size:19px">'
         '<span class="mono" style="color:#E2C265;font-size:22px;margin-right:16px">20 loans, sample 5</span>'
         '<span>= 25 percent of files re-checked (illustrative)</span></div>')
    for i, (l, q) in enumerate(ROWS):
        b += f'<div class="card" style="top:{348 + i * 92}px"><div class="lbl">{l}</div><div class="q">{q}</div></div>'
    b += ('<div class="panel" style="top:820px;height:70px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;color:#3F5470">'
          'Takeaway: a short, repeatable list makes gaps easier to spot.</div></div>')
    foot = ("Sources: FDIC Risk Management Manual, CRE Lending (May 2024 version; page undated, accessed 2026-12-20). NAIC, Lender-Placed Insurance (2025-06-02). "
            "Jimerson Firm (2021-05-24), Nelson Mullins (2020-05-13): a tax lien can outrank a mortgage. 5 / 20 = 25 percent. Varies by state and lender.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">LOAN FILE REVIEW, EXPLAINED</div></div>'
            f'<h1>Quarterly file review:<br><em>five things to re-check</em></h1>'
            f'<div class="sub">Pull a sample of loan files and ask five questions</div>{b}'
            f'<div class="foot" style="top:906px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"quarterly-file-review-basics": ("images/2026-12-25/1727-fb-quarterly-file-review-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
