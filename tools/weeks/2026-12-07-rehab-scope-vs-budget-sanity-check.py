#!/usr/bin/env python3
"""Graphic for rehab-scope-vs-budget-sanity-check. Run from repo root: python3 tools/weeks/2026-12-07-rehab-scope-vs-budget-sanity-check.py"""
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
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.bar{position:absolute;height:54px;border-radius:8px;display:flex;align-items:center;padding-left:18px;font-size:21px}
.op{position:absolute;font-size:40px;font-weight:700;color:#9C7F2B}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ""
    # formula row: budget / square feet = per sq ft
    items = [(68, 250, "$42,900", "rehab budget"), (386, 250, "1,100", "square feet renovated"), (704, 308, "$39", "per square foot")]
    for x, w, big, cap in items:
        b += (f'<div class="card" style="left:{x}px;top:284px;width:{w}px;height:130px">'
              f'<div class="abs mono" style="left:20px;top:18px;font-size:44px;line-height:52px;color:#9C7F2B">{big}</div>'
              f'<div class="abs" style="left:20px;top:84px;width:{w-40}px;font-size:19px;line-height:24px;font-weight:700">{cap}</div></div>')
    b += '<div class="op" style="left:332px;top:326px">&divide;</div><div class="op" style="left:652px;top:326px">=</div>'
    # comparison bars
    b += '<div class="card" style="left:68px;top:446px;width:944px;height:272px">'
    b += '<div class="abs lbl" style="left:28px;top:22px">Same scope, two per-square-foot figures</div>'
    b += '<div class="abs" style="left:28px;top:58px;font-size:17px;font-weight:700;color:#3F5470">Budget as submitted</div>'
    b += '<div class="bar mono" style="left:28px;top:84px;width:561px;background:#3F5470;color:#fff">$39 per sq ft</div>'
    b += '<div class="abs" style="left:28px;top:154px;font-size:17px;font-weight:700;color:#3F5470">Comparable rehabs (illustrative)</div>'
    b += '<div class="bar mono" style="left:28px;top:180px;width:561px;background:#0B1F3A;color:#fff;border-radius:8px 0 0 8px">$62 per sq ft</div>'
    b += '<div class="bar mono" style="left:589px;top:180px;width:331px;background:#C9A84C;color:#0B1F3A;border-radius:0 8px 8px 0;padding-left:14px;font-size:19px">+$23 per sq ft</div>'
    b += '</div>'
    # implied cost cards
    cards = [("$68,200", "implied by $62 per sq ft", "$62 x 1,100 sq ft"), ("$25,300", "gap to the budget", "$68,200 - $42,900")]
    for i, (big, cap, sm) in enumerate(cards):
        x = 68 + i * 480
        b += (f'<div class="card" style="left:{x}px;top:746px;width:464px;height:128px">'
              f'<div class="abs mono" style="left:20px;top:16px;font-size:42px;line-height:50px;color:#9C7F2B">{big}</div>'
              f'<div class="abs" style="left:20px;top:70px;width:420px;font-size:19px;line-height:24px;font-weight:700">{cap}</div>'
              f'<div class="abs mono" style="left:20px;top:97px;font-size:15px;color:#3F5470">{sm}</div></div>')
    b += ('<div class="panel" style="top:888px;height:54px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:18px;line-height:24px;color:#3F5470">'
          '<b style="color:#0B1F3A">A gap is a question to ask, not an answer.</b>&nbsp;Confirm with a detailed estimate.</div></div>')
    foot = ("Illustrative figures. Arithmetic: 42,900 / 1,100 = 39; 62 x 1,100 = 68,200; 68,200 - 42,900 = 25,300; 62 - 39 = 23. "
            "Formula: Grace General Construction (2026-03-20); Construct Estimates (2025-05-22).")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">REHAB BUDGETS</div></div>'
            f'<h1>Does the scope match<br><em>the budget?</em></h1>'
            f'<div class="sub">A per-square-foot screen on a 1,100 sq ft rehab</div>{b}'
            f'<div class="foot" style="top:954px;width:944px;font-size:13px;line-height:18px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"rehab-scope-vs-budget-sanity-check": ("images/2026-12-12/0932-fb-rehab-scope-vs-budget-sanity-check.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
