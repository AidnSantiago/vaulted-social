#!/usr/bin/env python3
"""Graphic for default interest rate basics. Run from repo root: python3 tools/weeks/2026-12-14-default-interest-rate-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute} .mono{font-family:'DejaVu Sans Mono',Menlo,monospace;font-weight:700}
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
.big{font-size:44px;line-height:50px}
.txt{font-size:19px;line-height:26px;color:#3F5470}
.seg{position:absolute;height:64px;display:flex;align-items:center;justify-content:center;font-size:21px;font-weight:700}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Interest over 60 days on $400,000 (illustrative)</div>'
    total = 944; note = round(total * 7232.88 / 11835.62); extra = total - note
    b += f'<div class="seg" style="left:68px;top:322px;width:{note}px;background:#3F5470;color:#fff;border-radius:8px 0 0 8px">$7,232.88</div>'
    b += f'<div class="seg" style="left:{68+note}px;top:322px;width:{extra}px;background:#C9A84C;color:#0B1F3A;border-radius:0 8px 8px 0">+ $4,602.74</div>'
    b += f'<div class="abs txt" style="left:68px;top:394px;width:{note}px">11 percent note rate</div>'
    b += f'<div class="abs txt" style="left:{68+note}px;top:394px;width:{extra}px;text-align:right">18 percent default rate: $11,835.62</div>'
    b += ('<div class="card" style="left:68px;top:456px;width:458px;height:176px"><div class="abs lbl" style="left:24px;top:20px">Note rate, per day</div>'
          '<div class="abs mono big" style="left:24px;top:52px">$120.55</div>'
          '<div class="abs txt" style="left:24px;top:116px;width:410px">$400,000 x 11 percent / 365</div></div>')
    b += ('<div class="card" style="left:554px;top:456px;width:458px;height:176px;border-color:#C9A84C;border-width:2px"><div class="abs lbl" style="left:24px;top:20px">Default rate, per day</div>'
          '<div class="abs mono big" style="left:24px;top:52px;color:#9C7F2B">$197.26</div>'
          '<div class="abs txt" style="left:24px;top:116px;width:410px">$400,000 x 18 percent / 365</div></div>')
    b += ('<div class="card" style="left:68px;top:660px;width:944px;height:112px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:30px;color:#0B1F3A">'
          'Whether the higher rate applies, and to what balance, depends on the note wording. It varies by state, and usury laws may cap it.</div></div>')
    b += ('<div class="panel" style="top:800px;height:76px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:28px;color:#0B1F3A">'
          'Read the default clause first: what triggers it and what it applies to.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">DEFAULT INTEREST</div></div>'
            '<h1>Same loan, same 60 days,<br><em>a higher default rate</em></h1>'
            '<div class="sub">Note rate vs default rate, illustrative example</div>'
            f'{b}<div class="foot" style="top:896px;width:900px">Sources: UpCounsel, updated Nov 10, 2025; GoDocs (page undated, accessed 2026-12-13); Young Conaway, Spring 2013. Illustrative inputs; arithmetic: 400,000 x rate x 60 / 365 = 7,232.88 and 11,835.62; difference 4,602.74.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"default-interest-rate-basics": ("images/2026-12-16/1727-fb-default-interest-rate-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
