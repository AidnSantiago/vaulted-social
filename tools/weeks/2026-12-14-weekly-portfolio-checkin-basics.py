#!/usr/bin/env python3
"""Graphic for weekly-portfolio-checkin-basics. Run from repo root: python3 tools/weeks/2026-12-14-weekly-portfolio-checkin-basics.py"""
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
.box{position:absolute;left:24px;top:24px;width:30px;height:30px;border-radius:7px;border:2.5px solid #9C7F2B;background:#F6F3EA}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    items = [
        ("Maturities", "Which loans are nearing maturity?", "Lenders can contact the borrower before maturity to ask about payoff, renewal or modification."),
        ("Payments", "Is any payment late or short?", "Lenders can review delinquency and past-due reports each week."),
        ("Insurance", "Has any policy expired or is about to?", "Lenders can follow up early on expired or insufficient coverage."),
        ("Draws", "Is any draw request waiting?", "Lenders can compare it with the line-item budget and the schedule."),
    ]
    b = '<div class="abs lbl" style="left:68px;top:284px">The weekly list, one line per loan</div>'
    for i, (t, q, d) in enumerate(items):
        x = 68 + (i % 2) * 480
        y = 332 + (i // 2) * 232
        b += (f'<div class="card" style="left:{x}px;top:{y}px;width:464px;height:214px"><div class="box"></div>'
              f'<div class="abs lbl" style="left:72px;top:28px">{t}</div>'
              f'<div class="abs" style="left:24px;top:76px;width:416px;font-size:23px;line-height:29px;font-weight:700">{q}</div>'
              f'<div class="abs" style="left:24px;top:142px;width:416px;font-size:17px;line-height:24px;color:#3F5470">{d}</div></div>')
    b += ('<div class="panel" style="top:806px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'A regular check-in can catch problems while there is still time to act.</div></div>')
    foot = ("Source: NCUA Examiner's Guide, Commercial Loan Administration (last updated Oct. 14, 2021); "
            "NCUA Examiner's Guide, Construction and Development Loans (last updated Nov. 25, 2016). Checklist structure is an illustration.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PORTFOLIO, EXPLAINED</div></div>'
            f'<h1>A weekly portfolio check-in<br><em>in four questions</em></h1>'
            f'<div class="sub">Maturities, payments, insurance and draws</div>{b}'
            f'<div class="foot" style="top:910px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"weekly-portfolio-checkin-basics": ("images/2026-12-20/1015-fb-weekly-portfolio-checkin-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
