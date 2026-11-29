#!/usr/bin/env python3
"""Graphic for contractor-docs-request-basics. Run from repo root: python3 tools/weeks/2026-11-30-contractor-docs-request-basics.py"""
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
.foot{position:absolute;left:68px;width:944px;font-size:14.5px;line-height:21px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.ln{position:absolute;left:20px;width:250px;font-size:17px;line-height:22px}
.n{position:absolute;left:20px;top:18px;width:34px;height:34px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center}
.st{position:absolute;left:68px;top:14px;width:210px;font-size:17px;line-height:22px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:280px">Three bids, same $85,000 rehab budget (illustrative)</div>'
    bids = [("Bid A", "$71,000", "Permits not itemized", "Materials not stated", True),
            ("Bid B", "$85,000", "Permits itemized", "Materials stated", False),
            ("Bid C", "$92,000", "Permits itemized", "Materials stated", False)]
    for i, (n, amt, l1, l2, flag) in enumerate(bids):
        x = 68 + i * 327
        border = 'border:2px solid #9C7F2B;' if flag else ''
        b += (f'<div class="card" style="left:{x}px;top:312px;width:290px;height:192px;{border}">'
              f'<div class="abs lbl" style="left:20px;top:16px">{n}</div>'
              f'<div class="abs mono" style="left:20px;top:44px;font-size:38px;color:#0B1F3A">{amt}</div>'
              f'<div class="ln" style="top:106px;color:{"#9C7F2B" if flag else "#3F5470"};font-weight:{700 if flag else 400}">{l1}</div>'
              f'<div class="ln" style="top:138px;color:{"#9C7F2B" if flag else "#3F5470"};font-weight:{700 if flag else 400}">{l2}</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:534px">Collecting the bids and scope</div>'
    steps = [("Lender asks", "Standard set in one click, or its own request with a note and due date"),
             ("Borrower uploads", "From the borrower portal, on each request"),
             ("Lender decides", "Download, Accept, or Ask again with a note")]
    for i, (t, d) in enumerate(steps):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:566px;width:290px;height:172px">'
              f'<div class="n">{i+1}</div><div class="abs" style="left:68px;top:22px;font-size:20px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:20px;top:70px;width:250px;font-size:17px;line-height:23px;color:#3F5470">{d}</div></div>')
    b += ('<div class="panel" style="top:768px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Level first</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:650px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Compare bids on one scope, then price. A low number may be missing work.</div></div>')
    foot = ('Sources: Sweeten, bid comparison guide (page undated, accessed 2026-11-29); Procore, bid leveling (updated 2024-09-06). '
            'Product text: Vaulted (vaultedonline.com), accessed 2026-11-08. Bids and budget illustrative. Requirements vary by lender.')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">CONTRACTOR BIDS AND DOCUMENT REQUESTS</div></div>'
            '<h1>Three bids, one scope.<br><em>Level them before you compare.</em></h1>'
            '<div class="sub">A lower number is not a bargain until the work matches</div>'
            f'{b}<div class="foot" style="top:888px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"contractor-docs-request-basics": ("images/2026-12-01/1727-fb-contractor-docs-request-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
