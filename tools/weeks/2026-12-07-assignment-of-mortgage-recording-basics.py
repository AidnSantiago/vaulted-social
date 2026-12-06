#!/usr/bin/env python3
"""Graphic for assignment-of-mortgage-recording-basics. Run from repo root: python3 tools/weeks/2026-12-07-assignment-of-mortgage-recording-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute}
.hdr{position:absolute;left:68px;top:54px;display:flex;align-items:center;gap:16px}
.tag{padding:7px 16px;border-radius:999px;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:15px;letter-spacing:.18em}
.eyebrow{font-size:15px;font-weight:700;letter-spacing:.2em;color:#3F5470}
h1{position:absolute;left:68px;top:104px;font-family:Georgia,'Liberation Serif',serif;font-size:45px;line-height:54px;white-space:nowrap}
h1 em{font-style:normal;color:#9C7F2B}
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.ct{position:absolute;left:24px;top:70px;font-family:Georgia,serif;font-size:27px;font-weight:700;width:240px;line-height:32px}
.cd{position:absolute;left:24px;top:160px;width:236px;font-size:18px;line-height:25px;color:#3F5470}
.pn{position:absolute;left:24px;top:22px;width:34px;height:34px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    items = [("1", "Sign the assignment", "A document naming the new holder of the mortgage."),
             ("2", "Record it", "File it in the county records."),
             ("3", "Keep the copy", "Store the recorded copy with the loan file.")]
    b = ""
    for i, (n, t, d) in enumerate(items):
        x = 68 + i * 327
        b += f'<div class="card" style="left:{x}px;top:320px;width:290px;height:290px"><div class="pn">{n}</div><div class="ct">{t}</div><div class="cd">{d}</div></div>'
        if i < 2:
            b += ARROW.format(x=x + 294, y=320 + 135)
    b += ('<div class="panel" style="top:650px;height:140px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:21px;line-height:30px;color:#3F5470">'
          '<span><b style="color:#9C7F2B">Varies by state.</b> Whether a written, recorded assignment is needed depends on state law, and some states use a deed of trust instead of a mortgage.</span></div></div>')
    foot = ("Sources: Nolo, Foreclosure Defenses: Was There a Proper Assignment of the Mortgage (updated 2023-11-15); "
            "Rocket Mortgage, Assignment of Mortgage (updated 2024-11-25).")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">EDUCATION</div><div class="eyebrow">LOAN SALES</div></div>'
            f'<h1>Sold the loan?<br><em>Record the assignment</em></h1>'
            f'<div class="sub">An outline to review with an attorney</div>{b}'
            f'<div class="foot" style="top:830px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"assignment-of-mortgage-recording-basics": ("images/2026-12-07/0842-fb-assignment-of-mortgage-recording-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
