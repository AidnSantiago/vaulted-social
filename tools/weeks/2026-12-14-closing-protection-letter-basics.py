#!/usr/bin/env python3
"""Graphic for closing protection letters. Run from repo root: python3 tools/weeks/2026-12-14-closing-protection-letter-basics.py"""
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
.big{font-size:27px;font-family:Georgia,serif;font-weight:700;line-height:33px}
.txt{font-size:19px;line-height:27px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def node(x, w, label, name):
    return (f'<div class="card" style="left:{x}px;top:322px;width:{w}px;height:96px">'
            f'<div class="abs lbl" style="left:20px;top:20px">{label}</div>'
            f'<div class="abs big" style="left:20px;top:46px;font-size:25px">{name}</div></div>')

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">A contract between two parties</div>'
    b += node(68, 300, "Party 1", "Lender")
    b += node(712, 300, "Party 2", "Title underwriter")
    b += ('<div class="abs" style="left:368px;top:369px;width:344px;height:3px;background:#9C7F2B"></div>'
          '<div class="abs mono" style="left:368px;top:338px;width:344px;text-align:center;font-size:15px;color:#9C7F2B">underwriter indemnifies</div>'
          '<div class="abs mono" style="left:368px;top:380px;width:344px;text-align:center;font-size:15px;color:#9C7F2B">lender for actual losses</div>')
    b += ('<div class="card" style="left:68px;top:452px;width:458px;height:200px">'
          '<div class="abs lbl" style="left:24px;top:22px">Provision 1</div>'
          '<div class="abs big" style="left:24px;top:50px;width:410px">Failure to follow written closing instructions</div>'
          '<div class="abs txt" style="left:24px;top:134px;width:410px">Misconduct by the closing agent.</div></div>')
    b += ('<div class="card" style="left:554px;top:452px;width:458px;height:200px">'
          '<div class="abs lbl" style="left:24px;top:22px">Provision 2</div>'
          '<div class="abs big" style="left:24px;top:50px;width:410px">Fraud or dishonesty in handling funds or documents</div>'
          '<div class="abs txt" style="left:24px;top:134px;width:410px">The lender&rsquo;s funds or documents.</div></div>')
    b += ('<div class="abs txt" style="left:68px;top:680px;width:944px">Provisions can cover these two things. Terms vary by underwriter and by state, so read the letter itself.</div>')
    b += ('<div class="panel" style="top:752px;height:96px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:28px;color:#0B1F3A">'
          'Lenders can put closing instructions in writing and ask for the letter before funds move.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">CLOSING PROTECTION LETTER</div></div>'
            '<h1>Who covers a closing agent<br><em>who goes wrong?</em></h1>'
            '<div class="sub">What a closing protection letter can provide</div>'
            f'{b}<div class="foot" style="top:878px;width:944px">Sources: Carlton Fields, An Overview of Closing Protection Letters for Title Insurers (Dec 30, 2011); Reinhart, Closing Protection Letters FAQ (Jun 10, 2015). Educational only, not legal advice.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"closing-protection-letter-basics": ("images/2026-12-16/1727-fb-closing-protection-letter-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
