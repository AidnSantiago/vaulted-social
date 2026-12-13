#!/usr/bin/env python3
"""Graphic for insurance-renewal-tracking-basics. Run from repo root: python3 tools/weeks/2026-12-14-insurance-renewal-tracking-basics.py"""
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
.dot{position:absolute;top:0;width:26px;height:26px;border-radius:50%;background:#C9A84C;border:3px solid #F0EDE4}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">A renewal calendar, working backward from the expiration date</div>'
    b += '<div class="abs" style="left:68px;top:350px;width:944px;height:4px;background:#0B1F3A;opacity:.25"></div>'
    items = [
        ("At closing", "Record the date", "Note the policy expiration date and the insurer on the loan file.", "#0B1F3A"),
        ("1 to 3 months out", "Nonrenewal window", "CFPB: an insurer should tell the owner by now if it will not renew.", "#3F5470"),
        ("About 1 month out", "Next year&#39;s cost", "CFPB: the insurer tells the owner the cost for the next year.", "#3F5470"),
        ("Expiration date", "Proof of renewal", "Lenders can request proof. If coverage lapses, the lender may buy its own.", "#9C7F2B"),
    ]
    for i, (when, t, d, col) in enumerate(items):
        x = 68 + i * 242
        b += f'<div class="abs" style="left:{x}px;top:339px;width:26px;height:26px;border-radius:50%;background:{col};border:3px solid #F0EDE4"></div>'
        b += (f'<div class="card" style="left:{x}px;top:392px;width:224px;height:290px">'
              f'<div class="abs lbl" style="left:18px;top:20px;width:190px;line-height:20px;color:{col}">{when}</div>'
              f'<div class="abs" style="left:18px;top:78px;width:190px;font-size:22px;line-height:27px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:18px;top:152px;width:190px;font-size:16.5px;line-height:24px;color:#3F5470">{d}</div></div>')
    b += ('<div class="panel" style="top:712px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">NOTICE</div>'
          '<div class="abs" style="left:140px;top:0;height:100%;width:780px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Nolo: insurers are obligated to tell the lender of a cancellation or nonrenewal. Notice periods vary by state and policy.</div></div>')
    foot = ("Sources: CFPB, Consumer advisory on home insurance cancellation and cost (Aug. 30, 2023, page modified Jun. 25, 2026); "
            "Nolo, My homeowners insurance was canceled, now what (page undated, accessed Dec. 13, 2026); "
            "PropertyCasualty360, Standard Mortgage Clause (Feb. 10, 2014).")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">INSURANCE, EXPLAINED</div></div>'
            f'<h1>Put the renewal date<br><em>on the calendar</em></h1>'
            f'<div class="sub">A lapse is easier to catch before the expiration date than after</div>{b}'
            f'<div class="foot" style="top:840px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"insurance-renewal-tracking-basics": ("images/2026-12-19/0932-fb-insurance-renewal-tracking-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
