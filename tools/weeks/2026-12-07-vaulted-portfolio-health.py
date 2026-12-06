#!/usr/bin/env python3
"""Graphic for Vaulted portfolio health. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-portfolio-health.py"""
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
.big{font-size:30px;font-family:Georgia,serif;font-weight:700}
.txt{font-size:20px;line-height:28px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">A loan, start to maturity</div>'
    # timeline
    b += '<div class="abs" style="left:68px;top:372px;width:944px;height:6px;border-radius:3px;background:rgba(11,31,58,.18)"></div>'
    for i in range(6):
        b += f'<div class="abs" style="left:{98+i*130}px;top:361px;width:28px;height:28px;border-radius:50%;background:#fff;border:3px solid #3F5470"></div>'
    b += '<div class="abs" style="left:900px;top:350px;width:50px;height:50px;border-radius:50%;background:#C9A84C;border:3px solid #0B1F3A"></div>'
    b += '<div class="abs txt" style="left:68px;top:412px;width:560px">Regular payments</div>'
    b += '<div class="abs txt" style="left:700px;top:412px;width:312px;text-align:right;font-weight:700;color:#0B1F3A">Maturity date</div>'
    # two cards
    b += ('<div class="card" style="left:68px;top:476px;width:458px;height:250px">'
          '<div class="abs lbl" style="left:24px;top:22px">Check 1</div>'
          '<div class="abs big" style="left:24px;top:50px">Which payments are late?</div>'
          '<div class="abs txt" style="left:24px;top:108px;width:410px">The site lists &ldquo;reminders and late tracking&rdquo; under collecting and paying off.</div></div>')
    b += ('<div class="card" style="left:554px;top:476px;width:458px;height:250px">'
          '<div class="abs lbl" style="left:24px;top:22px">Check 2</div>'
          '<div class="abs big" style="left:24px;top:50px">Which loans mature soon?</div>'
          '<div class="abs txt" style="left:24px;top:108px;width:410px">The maturity date is the day a loan&rsquo;s remaining principal and interest are due in full.</div></div>')
    b += ('<div class="abs txt" style="left:68px;top:752px;width:944px">The site also lists <b style="color:#0B1F3A">maturity alerts</b>, and a dashboard showing <b style="color:#0B1F3A">portfolio health</b> for a sample lender.</div>')
    b += ('<div class="panel" style="top:810px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:28px;color:#0B1F3A">'
          'Review late payments and upcoming maturities together.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">PORTFOLIO HEALTH</div></div>'
            '<h1>Portfolio health is<br><em>two checks, not one</em></h1>'
            '<div class="sub">Late payments now, maturity dates ahead</div>'
            f'{b}<div class="foot" style="top:918px;width:900px">Source: Vaulted (vaultedonline.com) home page and glossary, both undated, accessed 2026-12-06. Dashboard shown on the site with a sample portfolio.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-portfolio-health": ("images/2026-12-10/1247-fb-vaulted-portfolio-health.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
