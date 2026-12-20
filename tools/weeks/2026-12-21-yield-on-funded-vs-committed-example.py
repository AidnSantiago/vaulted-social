#!/usr/bin/env python3
"""Graphic for yield-on-funded-vs-committed-example. Run from repo root: python3 tools/weeks/2026-12-21-yield-on-funded-vs-committed-example.py"""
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
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ""
    # commitment bar: 944 wide = $400,000; funded 150k = 354px
    b += '<div class="card" style="left:68px;top:272px;width:944px;height:196px"></div>'
    b += '<div class="abs lbl" style="left:90px;top:290px">$400,000 commitment</div>'
    W = 900; fw = int(W * 150000 / 400000)
    b += (f'<div class="abs" style="left:90px;top:326px;width:{fw}px;height:110px;border-radius:8px 0 0 8px;background:#9C7F2B;color:#F0EDE4">'
          '<div class="abs mono" style="left:16px;top:20px;font-size:28px;white-space:nowrap">$150,000</div>'
          '<div class="abs" style="left:16px;top:60px;font-size:17px">funded, earns 12%</div></div>')
    b += (f'<div class="abs" style="left:{90+fw}px;top:326px;width:{W-fw}px;height:110px;border-radius:0 8px 8px 0;background:#E3E8EF;border:2px dashed #3F5470;color:#3F5470">'
          '<div class="abs mono" style="left:16px;top:18px;font-size:28px;white-space:nowrap">$250,000</div>'
          '<div class="abs" style="left:16px;top:58px;font-size:17px">reserved, earns no interest yet</div></div>')
    # two comparison cards
    b += '<div class="card" style="left:68px;top:492px;width:462px;height:170px"></div>'
    b += '<div class="abs lbl" style="left:90px;top:510px">Headline rate</div>'
    b += '<div class="abs mono" style="left:90px;top:540px;font-size:54px;color:#3F5470">12%</div>'
    b += '<div class="abs" style="left:90px;top:610px;width:420px;font-size:18px;line-height:24px;color:#3F5470">$18,000 a year on $150,000 funded</div>'
    b += '<div class="card" style="left:550px;top:492px;width:462px;height:170px;border:2px solid #9C7F2B"></div>'
    b += '<div class="abs lbl" style="left:572px;top:510px">Yield on committed capital</div>'
    b += '<div class="abs mono" style="left:572px;top:540px;font-size:54px;color:#9C7F2B">4.5%</div>'
    b += '<div class="abs" style="left:572px;top:610px;width:420px;font-size:18px;line-height:24px;color:#3F5470">$18,000 divided by $400,000 committed</div>'
    b += ('<div class="panel" style="top:690px;height:84px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:23px;color:#9C7F2B">$150,000 x 12% = $18,000</div>'
          '<div class="abs" style="left:430px;top:0;height:100%;width:490px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Track both numbers. As draws fund, yield on commitment moves toward 12%.</div></div>')
    foot = ("Sources: Fortune, Construction loans (Sep 15, 2026); GetBuilt, What to know about construction loans: a primer for lenders (updated Nov 23, 2026). "
            "Amounts and rate are illustrative; assumes the funded balance stays at $150,000 for 12 months and ignores points and fees. "
            "Arithmetic: 150,000 x 0.12 = 18,000; 18,000 / 400,000 = 4.5%; 400,000 - 150,000 = 250,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">YIELD ON COMMITMENT</div></div>'
            f'<h1>Interest accrues on funded dollars<br><em>Not on the full commitment</em></h1>'
            f'<div class="sub">Illustrative: $400,000 commitment, $150,000 funded, 12 percent rate</div>{b}'
            f'<div class="foot" style="top:802px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"yield-on-funded-vs-committed-example": ("images/2026-12-24/1727-fb-yield-on-funded-vs-committed-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
