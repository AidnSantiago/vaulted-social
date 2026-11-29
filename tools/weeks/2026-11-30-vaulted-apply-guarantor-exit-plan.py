#!/usr/bin/env python3
"""Graphic for vaulted-apply-guarantor-exit-plan. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-apply-guarantor-exit-plan.py"""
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
.ct{position:absolute;left:24px;top:56px;font-family:Georgia,serif;font-size:30px;font-weight:700}
.cd{position:absolute;left:24px;top:108px;width:420px;font-size:19px;line-height:26px;color:#3F5470}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:700px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def card(x, y, lbl, title, desc):
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:468px;height:196px">'
            f'<div class="abs lbl" style="left:24px;top:22px">{lbl}</div><div class="ct">{title}</div>'
            f'<div class="cd" style="top:104px">{desc}</div></div>')

def gfx():
    b = ''
    b += card(68, 284, "Who is applying", "Person or entity", "Name, type and guarantor.")
    b += card(544, 284, "How it ends", "Exit plan", "The borrower states it up front.")
    b += card(68, 500, "Track record", "Deals in last 3 years", "A count the borrower provides.")
    b += card(544, 500, "Close timing", "Close-by date", "Asked with the exit plan.")
    b += ('<div class="panel" style="top:726px;height:112px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Where it shows</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">On the inquiry card and in the lender email. A converted inquiry uses the entity as the borrower name.</div></div>')
    foot = "Source: Vaulted (vaultedonline.com) product backlog, apply page questions, Nov 12 2026, source dated 2026-11-08. All apply questions are optional."
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">INQUIRY QUESTIONS</div></div>'
            f'<h1>Read the answers first<br><em>then make the call</em></h1>'
            f'<div class="sub">Optional questions a borrower can answer before you talk</div>{b}'
            f'<div class="foot" style="top:866px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"apply-guarantor-exit-plan": ("images/2026-12-04/1400-li-vaulted-apply-guarantor-exit-plan.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
