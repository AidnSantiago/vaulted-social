#!/usr/bin/env python3
"""Graphic for loan-tape-fields-basics. Run from repo root: python3 tools/weeks/2026-12-21-loan-tape-fields-basics.py"""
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
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.th{position:absolute;top:0;height:44px;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:700;color:#F0EDE4;background:#0B1F3A}
.eq{position:absolute;top:0;display:flex;align-items:center;font-size:17px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ""
    # tape card
    b += '<div class="card" style="left:68px;top:272px;width:944px;height:196px"></div>'
    b += '<div class="abs lbl" style="left:90px;top:286px">Loan tape: one row per loan</div>'
    cols = ["Loan ID", "Origination date", "Maturity date", "Balance", "Rate", "Term"]
    w = 146
    b += '<div class="abs" style="left:90px;top:318px;width:900px;height:44px">'
    for i, c in enumerate(cols):
        b += f'<div class="th" style="left:{i*150}px;width:{w}px">{c}</div>'
    b += '</div>'
    b += '<div class="abs" style="left:90px;top:368px;width:900px;height:84px;border-radius:6px;border:1.5px dashed rgba(63,84,112,.45)">'
    for r in range(2):
        for i in range(6):
            b += f'<div class="abs" style="left:{i*150+14}px;top:{14+r*34}px;width:{w-28}px;height:14px;border-radius:7px;background:rgba(63,84,112,.18)"></div>'
    b += '</div>'
    # two consistency cards
    b += '<div class="card" style="left:68px;top:488px;width:462px;height:200px"></div>'
    b += '<div class="abs lbl" style="left:90px;top:504px">Same date, two readings</div>'
    b += '<div class="abs mono" style="left:90px;top:540px;font-size:38px;color:#0B1F3A">03/04/2026</div>'
    b += '<div class="abs" style="left:90px;top:596px;font-size:18px;line-height:26px;color:#3F5470">March 4 or April 3?<br>Choose one format for every row.</div>'
    b += '<div class="card" style="left:550px;top:488px;width:462px;height:200px"></div>'
    b += '<div class="abs lbl" style="left:572px;top:504px">Same field, two names</div>'
    b += '<div class="abs mono" style="left:572px;top:540px;font-size:21px;line-height:34px;color:#0B1F3A">Margin Over Reference<br>Applicable Margin</div>'
    b += '<div class="abs" style="left:572px;top:618px;font-size:18px;line-height:26px;color:#3F5470">One template name,<br>one deal file name.</div>'
    b += ('<div class="panel" style="top:708px;height:88px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:24px;color:#9C7F2B">one name, one format</div>'
          '<div class="abs" style="left:380px;top:0;height:100%;width:540px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'Lenders can settle field names and date formats before a counterparty asks for the tape.</div></div>')
    foot = ("Sources: Clear Value Lending, Loan Tape glossary (page undated, accessed 2026-12-20); KORE1, loan tape cleanup (Nov 17, 2026). "
            "Field names shown are those the sources list. The table is a layout illustration with no loan data.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">LOAN TAPE FIELDS</div></div>'
            f'<h1>A loan tape is one row per loan.<br><em>Consistency is the hard part</em></h1>'
            f'<div class="sub">A loan-level data file a counterparty can ask for in its own template</div>{b}'
            f'<div class="foot" style="top:818px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"loan-tape-fields-basics": ("images/2026-12-24/1540-li-loan-tape-fields-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
