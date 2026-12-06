#!/usr/bin/env python3
"""Graphic for Vaulted interest reserve. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-interest-reserve.py"""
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
.row{position:absolute;left:68px;width:944px;height:104px;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.n{position:absolute;left:24px;top:30px;width:44px;height:44px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:22px;display:flex;align-items:center;justify-content:center}
.rt{position:absolute;left:96px;top:0;height:100%;width:820px;display:flex;flex-direction:column;justify-content:center;font-size:19px;line-height:27px;color:#3F5470}
.rt b{font-size:22px;color:#0B1F3A}
.chip{display:inline-block;padding:2px 10px;border-radius:6px;background:rgba(201,168,76,.18);border:1px solid rgba(154,123,34,.5);color:#0B1F3A;font-weight:700}
.red{display:inline-block;padding:2px 10px;border-radius:6px;background:#FBE7E4;border:1px solid #C0392B;color:#A93226;font-weight:700}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Tracking a reserve on the loan</div>'
    rows = [("1", "Enter it on the loan", "The interest reserve goes on the loan terms."),
            ("2", "Label each payment", 'When you log a payment, tick <span class="chip">Paid from the loan\'s interest reserve</span>'),
            ("3", "Read what is left", "The terms show the reserve left and about how many months of interest it covers."),
            ("4", "Watch for red", 'If more is marked paid than the reserve held: <span class="red">shown in red</span>')]
    for i, (n, t, d) in enumerate(rows):
        y = 322 + i * 120
        b += f'<div class="row" style="top:{y}px"><div class="n">{n}</div><div class="rt"><b>{t}</b><span>{d}</span></div></div>'
    b += ('<div class="panel" style="top:812px;height:96px"><div class="abs" style="left:26px;right:26px;top:0;height:100%;display:flex;align-items:center;font-size:19.5px;line-height:27px;color:#3F5470">'
          '<span>A loan paid from its reserve <b style="color:#0B1F3A">can look perfectly current for months</b> while the project falls behind.</span></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">INTEREST RESERVES</div></div>'
            '<h1>Interest paid from a reserve<br><em>still needs tracking</em></h1>'
            '<div class="sub">Money set aside at closing to pay a loan\'s interest</div>'
            f'{b}<div class="foot" style="top:926px">Source: Vaulted, Interest reserves: how they work and how to track them (vaultedonline.com, 2026-11-27).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-interest-reserve": ("images/2026-12-13/1347-fb-vaulted-interest-reserve.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
