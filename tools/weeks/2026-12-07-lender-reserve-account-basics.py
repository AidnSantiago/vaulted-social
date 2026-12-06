#!/usr/bin/env python3
"""Graphic for lender-reserve-account-basics. Run from repo root: python3 tools/weeks/2026-12-07-lender-reserve-account-basics.py"""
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
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.op{position:absolute;font-size:34px;font-weight:700;color:#9C7F2B;font-family:'DejaVu Sans Mono',monospace}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = ('<div class="abs lbl" style="left:68px;top:284px">Illustrative annual bills</div>')
    cards = [("$5,100", "property taxes", "per year"), ("$3,300", "insurance premium", "per year"), ("$8,400", "annual total", "5,100 + 3,300")]
    for i, (big, cap, sm) in enumerate(cards):
        x = 68 + i * 327
        b += (f'<div class="card" style="left:{x}px;top:316px;width:290px;height:150px">'
              f'<div class="abs mono" style="left:20px;top:18px;font-size:44px;line-height:52px;color:#9C7F2B">{big}</div>'
              f'<div class="abs" style="left:20px;top:78px;font-size:20px;font-weight:700">{cap}</div>'
              f'<div class="abs mono" style="left:20px;top:112px;font-size:15px;color:#3F5470">{sm}</div></div>')
    b += '<div class="op" style="left:370px;top:370px">+</div><div class="op" style="left:697px;top:370px">=</div>'
    b += ('<div class="abs lbl" style="left:68px;top:498px">Then divide and check the cap</div>'
          '<div class="card" style="left:68px;top:530px;width:464px;height:150px"><div class="abs mono" style="left:20px;top:18px;font-size:44px;line-height:52px;color:#9C7F2B">$700</div>'
          '<div class="abs" style="left:20px;top:78px;font-size:20px;font-weight:700">monthly deposit</div><div class="abs mono" style="left:20px;top:112px;font-size:15px;color:#3F5470">8,400 / 12</div></div>'
          '<div class="card" style="left:548px;top:530px;width:464px;height:150px"><div class="abs mono" style="left:20px;top:18px;font-size:44px;line-height:52px;color:#9C7F2B">$1,400</div>'
          '<div class="abs" style="left:20px;top:78px;font-size:20px;font-weight:700">cushion cap, covered loans</div><div class="abs mono" style="left:20px;top:112px;font-size:15px;color:#3F5470">8,400 / 6 (one-sixth)</div></div>')
    b += ('<div class="panel" style="top:714px;height:104px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Business purpose = varies</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:470px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">The federal rule lists an exemption for credit primarily for a business, commercial or agricultural purpose. Terms vary by lender.</div></div>')
    foot = ("Sources: CFPB, escrow account page (modified 2024-05-28); 12 CFR 1024.17 via CFPB regulations page and Cornell LII (pages undated, accessed 2026-12-06); "
            "12 CFR 1024.5(b)(2) via Cornell LII (page undated, accessed 2026-12-06). Dollar inputs illustrative. Arithmetic: 5,100 + 3,300 = 8,400; 8,400 / 12 = 700; 8,400 / 6 = 1,400.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">TAX AND INSURANCE RESERVES</div></div>'
            f'<h1>Sizing a reserve account<br><em>start with the annual bills</em></h1>'
            f'<div class="sub">Add the bills, divide by 12, then check the cushion</div>{b}'
            f'<div class="foot" style="top:850px;width:760px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"lender-reserve-account-basics": ("images/2026-12-10/0825-fb-lender-reserve-account-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
