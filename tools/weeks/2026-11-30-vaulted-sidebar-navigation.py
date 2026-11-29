#!/usr/bin/env python3
"""Graphic for vaulted-sidebar-navigation. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-sidebar-navigation.py"""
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
.bar{position:absolute;left:22px;width:110px;height:16px;border-radius:8px;background:rgba(11,31,58,.14)}
.blk{position:absolute;border-radius:8px;background:rgba(11,31,58,.07)}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:700px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    # schematic screen (no real labels): sidebar column on the left, content area on the right
    b = '<div class="abs lbl" style="left:68px;top:284px">Schematic, not a screenshot</div>'
    b += '<div class="card" style="left:68px;top:318px;width:420px;height:380px">'
    b += '<div class="abs" style="left:0;top:0;width:150px;height:100%;border-radius:14px 0 0 14px;background:rgba(201,168,76,.18);border-right:1.5px solid rgba(154,123,34,.5)"></div>'
    for i in range(6):
        b += f'<div class="bar" style="top:{40+i*34}px;background:rgba(154,123,34,.45)"></div>'
    b += '<div class="blk" style="left:176px;top:30px;width:218px;height:70px"></div>'
    b += '<div class="blk" style="left:176px;top:120px;width:218px;height:110px"></div>'
    b += '<div class="blk" style="left:176px;top:250px;width:104px;height:100px"></div>'
    b += '<div class="blk" style="left:290px;top:250px;width:104px;height:100px"></div>'
    b += '</div>'
    b += '<div class="abs lbl" style="left:68px;top:712px;width:420px;text-align:left">Left sidebar navigation</div>'
    steps = [("1", "List", "The three pages you open most"), ("2", "Count", "The clicks it takes to reach each"), ("3", "Note", "Which one is slowest to reach")]
    for i, (n, h, d) in enumerate(steps):
        y = 318 + i * 130
        b += (f'<div class="card" style="left:520px;top:{y}px;width:492px;height:114px">'
              f'<div class="abs mono" style="left:24px;top:0;height:100%;display:flex;align-items:center;font-size:52px;color:#C9A84C">{n}</div>'
              f'<div class="abs" style="left:92px;top:22px;font-family:Georgia,serif;font-size:30px;font-weight:700">{h}</div>'
              f'<div class="abs" style="left:92px;top:66px;width:380px;font-size:18px;line-height:24px;color:#3F5470">{d}</div></div>')
    b += ('<div class="panel" style="top:768px;height:92px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">In Vaulted</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Navigation sits in a left sidebar. Daily checks vary by lender.</div></div>')
    foot = "Source: Vaulted (vaultedonline.com) product backlog, Left sidebar navigation, PR 58, Nov 7 2026, source dated 2026-11-08. The click test is a suggestion, not a Vaulted feature."
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">SIDEBAR NAVIGATION</div></div>'
            f'<h1>Where is that loan again?<br><em>Count the clicks</em></h1>'
            f'<div class="sub">A quick test for finding the pages you use most</div>{b}'
            f'<div class="foot" style="top:884px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"sidebar-navigation": ("images/2026-11-30/1247-fb-vaulted-sidebar-navigation.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
