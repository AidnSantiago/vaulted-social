#!/usr/bin/env python3
"""Graphic for draw request package basics. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-draw-request-package-basics.py"""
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
.seg{position:absolute;top:0;height:46px;border-radius:8px}
.n{position:absolute;left:22px;width:34px;height:34px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center}
.t{position:absolute;left:74px;width:350px;font-size:20px;line-height:26px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Illustrative draw request</div>'
    b += '<div class="abs mono" style="left:68px;top:312px;font-size:30px;color:#0B1F3A">$35,000 <span style="color:#3F5470;font-weight:400">draw from a</span> $210,000 <span style="color:#3F5470;font-weight:400">rehab holdback</span></div>'
    b += '<div class="abs" style="left:68px;top:370px;width:944px;height:46px">'
    w = (944 - 5 * 8) / 6
    for i in range(6):
        col = '#C9A84C' if i == 0 else 'rgba(11,31,58,.12)'
        b += f'<div class="seg" style="left:{i*(w+8):.1f}px;width:{w:.1f}px;background:{col}"></div>'
    b += '</div>'
    b += '<div class="abs" style="left:68px;top:428px;width:944px;font-size:19px;color:#3F5470">$35,000 &divide; $210,000 = <b style="color:#0B1F3A">one sixth</b> of the holdback</div>'
    b += '<div class="abs lbl" style="left:68px;top:480px">A lender can ask for</div>'
    items = [("The budget line", "Which line of the budget the draw belongs to"),
             ("Photos of the work", "What the borrower says is done"),
             ("The last waiver", "The lien waiver for the previous payment")]
    for i, (t, d) in enumerate(items):
        x = 68 + i * 321
        b += (f'<div class="card" style="left:{x}px;top:514px;width:302px;height:150px">'
              f'<div class="n" style="top:20px">{i+1}</div>'
              f'<div class="abs" style="left:74px;top:20px;width:206px;font-size:21px;line-height:26px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:22px;top:76px;width:260px;font-size:17.5px;line-height:24px;color:#3F5470">{d}</div></div>')
    b += '<div class="abs" style="left:68px;top:690px;width:944px;font-size:19px;line-height:26px;color:#3F5470">What a lender asks for <b style="color:#0B1F3A">varies by lender</b>.</div>'
    b += ('<div class="panel" style="top:738px;height:110px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">In Vaulted</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:660px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Borrowers send draw requests, with photos, through their portal. Each draw tracks its lien waiver as not received, conditional or unconditional.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS + VAULTED</div><div class="eyebrow">DRAW REQUESTS</div></div>'
            '<h1>What to ask for<br><em>with a draw request</em></h1>'
            '<div class="sub">A short package a lender can request, shown on illustrative numbers</div>'
            f'{b}<div class="foot" style="top:872px">Source: Vaulted (vaultedonline.com), insights article published 2026-11-20. Figures are illustrative. Arithmetic: 35,000 / 210,000 = 1/6.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-draw-request-package-basics": ("images/2026-12-11/1727-fb-vaulted-draw-request-package-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
