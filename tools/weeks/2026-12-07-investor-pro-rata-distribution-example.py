#!/usr/bin/env python3
"""Graphic for investor-pro-rata-distribution-example. Run from repo root: python3 tools/weeks/2026-12-07-investor-pro-rata-distribution-example.py"""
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
.foot{position:absolute;left:68px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.seg{position:absolute;top:70px;height:62px;display:flex;align-items:center;justify-content:center;font-size:21px;color:#fff}
.th{position:absolute;top:166px;font-size:14px;font-weight:700;letter-spacing:.14em;color:#3F5470}
.row{position:absolute;left:28px;width:888px;height:2px;background:rgba(11,31,58,.12)}
.cell{position:absolute;font-size:24px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    # stacked bar: 888px wide, 60/40/20 of 120
    b = '<div class="card" style="left:68px;top:284px;width:944px;height:446px">'
    b += '<div class="abs lbl" style="left:28px;top:24px">One $120,000 loan, three investors</div>'
    cols = ["#0B1F3A", "#3F5470", "#C9A84C"]
    w = [444, 296, 148]
    x = 28
    names = ["Investor A", "Investor B", "Investor C"]
    for i in range(3):
        fg = "#0B1F3A" if i == 2 else "#fff"
        b += f'<div class="seg mono" style="left:{x}px;width:{w[i]}px;background:{cols[i]};color:{fg}">{["$60,000","$40,000","$20,000"][i]}</div>'
        x += w[i]
    for t, l in [("INVESTOR", 28), ("SHARE OF LOAN", 270), ("SHARE OF $12,000", 520), ("INTEREST PAID", 740)]:
        b += f'<div class="th" style="left:{l}px">{t}</div>'
    rows = [("Investor A", "$60,000 / $120,000", "50%", "$6,000"),
            ("Investor B", "$40,000 / $120,000", "33.3%", "$4,000"),
            ("Investor C", "$20,000 / $120,000", "16.7%", "$2,000")]
    for i, (n, f, p, d) in enumerate(rows):
        y = 200 + i * 62
        b += f'<div class="row" style="top:{y}px"></div>'
        b += f'<div class="cell" style="left:28px;top:{y+16}px;font-weight:700">{n}</div>'
        b += f'<div class="cell mono" style="left:270px;top:{y+19}px;font-size:19px;color:#3F5470">{f}</div>'
        b += f'<div class="cell mono" style="left:520px;top:{y+16}px;color:#0B1F3A">{p}</div>'
        b += f'<div class="cell mono" style="left:740px;top:{y+16}px;color:#9C7F2B">{d}</div>'
    b += '<div class="row" style="top:386px;background:#0B1F3A"></div>'
    b += '<div class="cell" style="left:28px;top:398px;font-weight:700;font-size:22px">Total</div>'
    b += '<div class="cell mono" style="left:270px;top:400px;font-size:19px;color:#3F5470">$120,000</div>'
    b += '<div class="cell mono" style="left:520px;top:398px;font-size:22px">100%</div>'
    b += '<div class="cell mono" style="left:740px;top:398px;font-size:22px;color:#9C7F2B">$12,000</div>'
    b += '</div>'
    b += ('<div class="panel" style="top:764px;height:92px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">share = investor / loan</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:470px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Each share of the interest matches that investor&#39;s share of the loan. Fees and terms vary by lender.</div></div>')
    foot = ("Illustrative figures only. Arithmetic: 60,000 / 120,000 = 50%; 40,000 / 120,000 = 33.3%; 20,000 / 120,000 = 16.7%; "
            "12,000 x those shares = 6,000, 4,000, 2,000. Product line: vaultedonline.com homepage (page undated, accessed 2026-12-06).")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">INVESTOR DISTRIBUTIONS</div></div>'
            f'<h1>Splitting interest<br><em>pro rata, step by step</em></h1>'
            f'<div class="sub">$12,000 of interest, three investors, three different shares</div>{b}'
            f'<div class="foot" style="top:884px;width:700px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"investor-pro-rata-distribution-example": ("images/2026-12-09/1727-fb-investor-pro-rata-distribution-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
