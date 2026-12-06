#!/usr/bin/env python3
"""Graphic for Vaulted loan page overview. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-loan-page-overview.py"""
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
.txt{font-size:19px;line-height:26px;color:#3F5470}
.st{position:absolute;top:0;width:296px;height:96px;border-radius:12px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.n{position:absolute;left:20px;top:24px;font-size:30px;line-height:40px;color:#9C7F2B}
.t{position:absolute;left:66px;top:0;width:210px;height:100%;display:flex;align-items:center;font-size:20px;line-height:25px;font-weight:700}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
STAGES = ["Screen the inquiry", "Read the term sheet", "Clear to close", "Fund the draws", "Collect and pay off", "Report to investors"]

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">The six stages on the sample loan page</div>'
    for i, s in enumerate(STAGES):
        row, col = divmod(i, 3)
        hl = i == 2
        style = f'left:{68+col*324}px;top:{322+row*116}px' + (';border:2.5px solid #C9A84C' if hl else '')
        b += f'<div class="st" style="{style}"><div class="abs mono n">{i+1}</div><div class="t">{s}</div></div>'
    b += ('<div class="card" style="left:68px;top:566px;width:944px;height:176px;border:2.5px solid #C9A84C">'
          '<div class="abs lbl" style="left:28px;top:24px">Stage 3 · Clear to close</div>'
          '<div class="abs" style="left:28px;top:60px;width:888px;font-family:Georgia,serif;font-size:31px;line-height:42px">'
          'A checklist per loan with <span style="color:#9C7F2B">an owner for every item.</span><br>'
          'Blocking items stop the loan moving to closing.</div></div>')
    b += ('<div class="panel" style="top:786px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:890px;display:flex;align-items:center;font-size:21px;line-height:28px;color:#0B1F3A">'
          'Before the clock starts, put one name next to every closing item.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">THE LOAN PAGE</div></div>'
            '<h1>Every stage of one loan<br><em>and who owns each item</em></h1>'
            '<div class="sub">Sample loan: 1550 Pine Ave, a $285,000 bridge</div>'
            f'{b}<div class="foot" style="top:892px;width:900px">Source: Vaulted home page, section Every stage of the loan, on the same page (page undated, accessed 2026-12-06).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"vaulted-loan-page-overview": ("images/2026-12-11/1400-li-vaulted-loan-page-overview.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
