#!/usr/bin/env python3
"""Graphic for Vaulted tax CSV accountant. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-tax-csv-accountant.py"""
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
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.n{position:absolute;left:22px;top:20px;width:36px;height:36px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:19px;display:flex;align-items:center;justify-content:center}
.ct{position:absolute;left:22px;top:72px;width:252px;font-size:22px;line-height:27px;font-weight:700}
.cd{position:absolute;left:22px;top:140px;width:252px;font-size:18px;line-height:25px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20">'
         '<path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    items = [("1", "Interest received on each loan", "Includes the 1098 figures"),
             ("2", "Distributions for each investor", "Per-investor distributions"),
             ("3", "CSV downloads", "For the accountant")]
    b = '<div class="abs lbl" style="left:68px;top:292px">Year-end tax page (owner-only, under Tools)</div>'
    for i, (n, t, d) in enumerate(items):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:340px;width:290px;height:270px"><div class="n">{n}</div>'
              f'<div class="ct">{t}</div><div class="cd">{d}</div></div>')
        if i < 2:
            b += ARROW.format(x=x + 294, y=340 + 135 - 10)
    b += ('<div class="panel" style="top:662px;height:136px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:24px;color:#9C7F2B">Forms: your call</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:560px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'The page does not decide which forms are required. That stays with you and your accountant.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">YEAR-END TAX PAGE</div></div>'
            '<h1>Interest by loan, payouts by investor,<br><em>then a CSV for the accountant.</em></h1>'
            '<div class="sub">What the owner-only Year-end tax page shows</div>'
            f'{b}<div class="foot" style="top:850px">Source: Vaulted (vaultedonline.com), product backlog, shipped item dated 2026-11-08. Step numbers show reading order only. Which forms apply varies; ask your accountant.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-tax-csv-accountant": ("images/2026-12-03/1247-fb-vaulted-tax-csv-accountant.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
