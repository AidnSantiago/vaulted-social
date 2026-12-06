#!/usr/bin/env python3
"""Graphic for Vaulted inspection records. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-inspection-records.py"""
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
.row{position:absolute;left:0;width:100%;height:76px;border-top:1px solid rgba(11,31,58,.12)}
.c{position:absolute;top:0;height:100%;display:flex;align-items:center;font-size:21px}
.n{position:absolute;left:22px;width:34px;height:34px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center}
.st{position:absolute;left:74px;width:400px;font-size:21px;line-height:27px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Sample loan card</div>'
    b += '<div class="abs lbl" style="left:540px;top:284px">Construction draws include</div>'
    rows = [("Draw 2 &middot; framing", "$40,000 Funded"), ("Inspection Nov 12", "Passed"), ("Holdback left", "$60,000")]
    b += '<div class="card" style="left:68px;top:318px;width:440px;height:290px">'
    for i, (l, r) in enumerate(rows):
        hi = (i == 1)
        bg = 'background:rgba(201,168,76,.22);' if hi else ''
        b += (f'<div class="row" style="top:{24+i*76}px;{bg}"><div class="c" style="left:24px;font-weight:{700 if hi else 400}">{l}</div>'
              f'<div class="c mono" style="right:24px;font-size:20px;color:#9C7F2B">{r}</div></div>')
    b += '</div>'
    steps = [("Draw budget", "Broken out by line item"), ("Inspection", "Part of construction draws"), ("Lien waiver", "Part of construction draws")]
    b += '<div class="card" style="left:540px;top:318px;width:472px;height:290px">'
    for i, (t, d) in enumerate(steps):
        y = 30 + i * 86
        b += f'<div class="n" style="top:{y}px">{i+1}</div><div class="st" style="top:{y-4}px;left:76px"><b>{t}</b><br><span style="color:#3F5470;font-size:17px">{d}</span></div>'
    b += '</div>'
    b += ('<div class="abs" style="left:68px;top:640px;width:944px;font-size:21px;line-height:30px">'
          'The draw holdbacks you still owe come off the <b>money to lend</b>, against what you have.</div>')
    b += ('<div class="panel" style="top:712px;height:112px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Before funding</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:620px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'What was inspected, and what is still held back? Figures shown are sample values, not real records.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">DRAWS AND INSPECTIONS</div></div>'
            '<h1>Construction draws<br><em>with inspection records</em></h1>'
            '<div class="sub">Construction draws with inspections and lien waivers</div>'
            f'{b}<div class="foot" style="top:850px">Source: Vaulted (vaultedonline.com), page undated, accessed 2026-12-06. Sample loan values are shown on the site as sample data.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-inspection-records": ("images/2026-12-08/1247-fb-vaulted-inspection-records.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
