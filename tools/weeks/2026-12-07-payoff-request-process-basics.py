#!/usr/bin/env python3
"""Graphic for payoff request basics. Run from repo root: python3 tools/weeks/2026-12-07-payoff-request-process-basics.py"""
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
.gold{color:#9C7F2B} .steel{color:#3F5470}
.big{font-size:44px;line-height:54px;white-space:nowrap}
.cap{font-size:19px;line-height:25px;font-weight:700}
.sm{font-size:16px;line-height:22px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def card(x, y, w, h, big, cap, small):
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="abs mono gold big" style="left:22px;top:18px">{big}</div>'
            f'<div class="abs cap" style="left:22px;top:80px;width:{w-44}px">{cap}</div>'
            f'<div class="abs sm" style="left:22px;top:112px;width:{w-44}px">{small}</div></div>')

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:288px">Worked example (illustrative)</div>'
    b += ('<div class="card" style="left:68px;top:322px;width:944px;height:112px">'
          '<div class="abs mono gold" style="left:28px;top:0;height:100%;display:flex;align-items:center;font-size:31px;white-space:nowrap">$90,000 &times; 12% &divide; 360</div>'
          '<div class="abs mono" style="right:28px;top:0;height:100%;display:flex;align-items:center;font-size:31px">= $30 a day</div></div>')
    b += card(68, 462, 458, 172, "17 days", "Interest accrued so far", "17 &times; $30 = $510, before any fees")
    b += card(554, 462, 458, 172, "$510", "Interest on the figure", "Good through the date it states")
    b += '<div class="abs lbl" style="left:68px;top:664px">If closing slips</div>'
    b += card(68, 698, 458, 150, "+$60", "Two more days", "2 &times; $30 = $60 added")
    b += ('<div class="card" style="left:554px;top:698px;width:458px;height:150px">'
          '<div class="abs cap" style="left:22px;top:22px;width:414px">Every payoff figure is true for one day only.</div>'
          '<div class="abs sm" style="left:22px;top:84px;width:414px">A lender can show the good-through date and the per-day amount on the statement.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PAYOFF REQUESTS</div></div>'
            '<h1>The payoff figure<br><em>is good for one day</em></h1>'
            '<div class="sub">Per diem interest on a $90,000 loan at 12 percent</div>'
            f'{b}<div class="foot" style="top:872px;width:944px">Sources: Vaulted (vaultedonline.com), insights article, Nov 23, 2026; Consumer Financial Protection Bureau, last reviewed Aug 28, 2026. Illustrative loan, Actual/360. Arithmetic: 90,000 x 0.12 / 360 = 30; 30 x 17 = 510; 30 x 2 = 60.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"payoff-request-process-basics": ("images/2026-12-12/1727-fb-payoff-request-process-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
