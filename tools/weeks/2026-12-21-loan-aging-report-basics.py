#!/usr/bin/env python3
"""Graphic for loan-aging-report-basics. Run from repo root: python3 tools/weeks/2026-12-21-loan-aging-report-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BUCKETS = [("Current", 9), ("1-30 days", 2), ("31-60 days", 1), ("61-90 days", 0), ("90+ days", 0)]  # illustrative
assert sum(n for _, n in BUCKETS) == 12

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
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:276px">Loans by days past due (illustrative, 12 loans)</div>'
    base, unit, colw, gap = 560, 20, 168, 26
    b += f'<div class="abs" style="left:68px;top:{base}px;width:944px;border-top:2px solid #0B1F3A"></div>'
    for i, (lab, n) in enumerate(BUCKETS):
        x = 68 + i * (colw + gap)
        h = n * unit
        col = "#3F5470" if i == 0 else "#C9A84C"
        if n:
            b += f'<div class="abs" style="left:{x}px;top:{base - h}px;width:{colw}px;height:{h}px;background:{col};border-radius:8px 8px 0 0"></div>'
        b += f'<div class="abs mono" style="left:{x}px;width:{colw}px;text-align:center;top:{base - h - 40}px;font-size:30px;color:#0B1F3A">{n}</div>'
        b += f'<div class="abs" style="left:{x}px;width:{colw}px;text-align:center;top:{base + 12}px;font-size:19px;font-weight:700;white-space:nowrap">{lab}</div>'
    b += '<div class="abs" style="left:68px;top:608px;font-size:16px;color:#3F5470;white-space:nowrap">Labels vary by lender. This example uses current, 1-30, 31-60, 61-90 and 90+.</div>'
    for i, (t, d) in enumerate([("Moved older?", "Which loan moved to an older bucket since last week"),
                                ("Moved back?", "Which loan moved back to current"),
                                ("Trend", "Tracking buckets over several months can show better or worse")]):
        x = 68 + i * 324
        b += (f'<div class="card" style="left:{x}px;top:652px;width:296px;height:150px"><div class="abs lbl" style="left:20px;top:18px">{t}</div>'
              f'<div class="abs" style="left:20px;top:50px;width:256px;font-size:18px;line-height:26px">{d}</div></div>')
    b += ('<div class="panel" style="top:820px;height:72px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B;white-space:nowrap">9 + 2 + 1 = 12 loans</div>'
          '<div class="abs" style="left:390px;top:0;height:100%;width:530px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Here, the 31 to 60 loan is the one to review first.</div></div>')
    foot = ("Sources: Nortridge Software, Aging Report sample (rev. 2022-10-05): Current, Past Due 1-30, 31-60, 61-90, 91-120, Over 120 Days. "
            "Vergent LMS (2026-09-17): current, 1-30, 31-60, 61-90, 90+; trend analysis over several months. Bryt Software (2026-05-01): current, 30, 60, 90+. "
            "Loan counts illustrative. Arithmetic: 9 + 2 + 1 = 12.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PORTFOLIO REPORTS</div></div>'
            f'<h1>What a loan aging report shows<br><em>and what to check weekly</em></h1>'
            f'<div class="sub">Each loan sorted into a bucket by days past due</div>{b}'
            f'<div class="foot" style="top:912px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"loan-aging-report-basics": ("images/2026-12-24/0825-fb-loan-aging-report-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
