#!/usr/bin/env python3
"""Graphic for fund-vs-balance-sheet-lending-basics. Run from repo root: python3 tools/weeks/2026-12-21-fund-vs-balance-sheet-lending-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

TOTAL, N = 1000000, 4
EACH = TOTAL // N   # 250000 illustrative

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
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.row{position:absolute;font-size:17px;line-height:23px;color:#0B1F3A}
.rl{font-size:13.5px;font-weight:700;letter-spacing:.14em;color:#3F5470;text-transform:uppercase}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:280px">Same $1,000,000, four loans of $250,000</div>'
    for i in range(N):
        x = 68 + i * 242
        b += (f'<div class="abs mono" style="left:{x}px;top:310px;width:230px;height:46px;border-radius:8px;background:#C9A84C;color:#0B1F3A;'
              f'display:flex;align-items:center;justify-content:center;font-size:20px">${EACH:,}</div>')
    cols = [("Own balance sheet", 68, "#3F5470"), ("Pooled fund", 548, "#9C7F2B")]
    rows = [("Control", "The capital is under your control to make loans without approval from a third party.",
                        "Structured as an arrangement between the manager and its investors."),
            ("Liquidity", "No investor lock-up period on your own capital.",
                          "Funds often have a lock-up period that restricts when investors can pull capital back."),
            ("Reporting", "Reporting needs vary by lender.",
                          "Can include monthly distributions, audits and other annual requirements."),
            ("Loss", "Your own capital funds each loan.", "Depends on the fund documents. Varies by lender.")]
    for name, x, col in cols:
        b += (f'<div class="card" style="left:{x}px;top:384px;width:464px;height:378px"></div>'
              f'<div class="abs mono" style="left:{x+24}px;top:402px;font-size:22px;color:{col}">{name}</div>')
    ys = [446, 530, 614, 698]
    for (r, a, f), y in zip(rows, ys):
        b += f'<div class="abs rl" style="left:{92}px;top:{y}px">{r}</div><div class="row" style="left:92px;top:{y+20}px;width:416px">{a}</div>'
        b += f'<div class="abs rl" style="left:572px;top:{y}px">{r}</div><div class="row" style="left:572px;top:{y+20}px;width:416px">{f}</div>'
    b += ('<div class="panel" style="top:786px;height:74px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;'
          'font-size:19px;line-height:26px;color:#3F5470">Takeaway: read the fund terms and the reporting duties before you raise a dollar.</div></div>')
    foot = ("Sources: American Association of Private Lenders, Institutional Investors vs Internal Funds (updated Mar 24, 2025); "
            "SEC, Starting a Private Fund (updated Jun 21, 2024). Illustrative: $1,000,000 split into four loans. "
            "Arithmetic: 1,000,000 / 4 = 250,000. Not investment or legal advice.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">CAPITAL SOURCES</div></div>'
            f'<h1>Your money or pooled money<br><em>what changes for the lender</em></h1>'
            f'<div class="sub">Own balance sheet versus a pooled fund</div>{b}'
            f'<div class="foot" style="top:884px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"fund-vs-balance-sheet-lending-basics": ("images/2026-12-23/1709-li-fund-vs-balance-sheet-lending-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
