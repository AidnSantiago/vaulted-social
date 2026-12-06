#!/usr/bin/env python3
"""Graphic for Vaulted loans and payments tracking. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-loan-payments-tracking.py"""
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
.big{font-size:56px;line-height:62px;color:#0B1F3A}
.txt{font-size:19px;line-height:26px;color:#3F5470}
.chip{position:absolute;top:668px;width:296px;height:96px;border-radius:12px;background:#fff;border:1px solid rgba(11,31,58,.16);display:flex;align-items:center;padding:0 20px;font-size:19px;line-height:25px;font-weight:700;color:#0B1F3A}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">$250,000 at 12% simple interest, one day</div>'
    b += ('<div class="card" style="left:68px;top:322px;width:458px;height:206px">'
          '<div class="abs lbl" style="left:24px;top:22px">Actual/365</div>'
          '<div class="abs mono big" style="left:24px;top:54px">$82.19</div>'
          '<div class="abs txt" style="left:24px;top:134px;width:410px">Interest per day when the note divides by 365.</div></div>')
    b += ('<div class="card" style="left:554px;top:322px;width:458px;height:206px;border-color:#C9A84C;border-width:2px">'
          '<div class="abs lbl" style="left:24px;top:22px">Actual/360</div>'
          '<div class="abs mono big" style="left:24px;top:54px;color:#9C7F2B">$83.33</div>'
          '<div class="abs txt" style="left:24px;top:134px;width:410px">Interest per day when the note divides by 360.</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:606px">What the Vaulted site lists</div>'
    for i, t in enumerate(["Loans, payments and interest that follow the note",
                           "A printable payoff to the day",
                           "Records payments, never holds money"]):
        b += f'<div class="chip" style="left:{68+i*324}px">{t}</div>'
    b += ('<div class="panel" style="top:812px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:28px;color:#0B1F3A">'
          'Read the day count in the note before you quote a payoff.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">LOANS AND PAYMENTS</div></div>'
            '<h1>Interest should follow<br><em>what the note says</em></h1>'
            '<div class="sub">Same loan, same rate, two day counts</div>'
            f'{b}<div class="foot" style="top:918px;width:900px">Source: Vaulted insights article on day count (published 2026-11-15); Vaulted home page and security page (accessed 2026-12-06; security page last reviewed November 2026). Arithmetic: 250,000 x 0.12 / 365 = 82.19; / 360 = 83.33.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-loan-payments-tracking": ("images/2026-12-11/1247-fb-vaulted-loan-payments-tracking.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
