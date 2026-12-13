#!/usr/bin/env python3
"""Graphic for portfolio-concentration-by-borrower-example. Run from repo root: python3 tools/weeks/2026-12-14-portfolio-concentration-by-borrower-example.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BOOK, OAK, ELM = 3600000, 550000, 350000   # illustrative
GUAR = OAK + ELM                           # 900,000
REST = BOOK - GUAR                         # 2,700,000
P_OAK, P_ELM, P_G, P_REST = (round(x / BOOK * 100, 1) for x in (OAK, ELM, GUAR, REST))
assert (P_OAK, P_ELM, P_G, P_REST) == (15.3, 9.7, 25.0, 75.0) and GUAR == 900000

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
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470;white-space:nowrap}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.seg{position:absolute;top:360px;height:84px;display:flex;align-items:center;justify-content:center;font-size:24px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    W, X0 = 944, 68
    wo, we = W * OAK / BOOK, W * ELM / BOOK
    wr = W - wo - we
    b = '<div class="abs lbl" style="left:68px;top:290px">Illustrative $3,600,000 book, 8 loans</div>'
    # bracket over the two same-guarantor loans
    bx, bw = X0, wo + we
    b += (f'<div class="abs" style="left:{bx:.0f}px;top:332px;width:{bw:.0f}px;height:14px;border:2px solid #9C7F2B;border-bottom:none;border-radius:6px 6px 0 0"></div>')
    b += (f'<div class="abs mono" style="left:{bx + bw + 14:.0f}px;top:322px;font-size:17px;line-height:22px;color:#9C7F2B;white-space:nowrap">one guarantor: $900,000</div>')
    b += (f'<div class="seg mono" style="left:{X0}px;width:{wo:.1f}px;background:#C9A84C;border-radius:8px 0 0 8px;color:#0B1F3A">{P_OAK}%</div>'
          f'<div class="seg mono" style="left:{X0 + wo:.1f}px;width:{we:.1f}px;background:#E8D9A8;color:#0B1F3A;border-left:2px solid #F0EDE4">{P_ELM}%</div>'
          f'<div class="seg mono" style="left:{X0 + wo + we:.1f}px;width:{wr:.1f}px;background:#3F5470;border-radius:0 8px 8px 0;color:#fff;border-left:2px solid #F0EDE4">{P_REST:.0f}%</div>')
    ly = 458
    b += (f'<div class="abs" style="left:{X0}px;top:{ly}px;font-size:16px;line-height:21px;font-weight:700">Oak LLC<br><span class="mono" style="font-size:15px;color:#3F5470">$550,000</span></div>'
          f'<div class="abs" style="left:{X0 + wo + 14:.0f}px;top:{ly}px;font-size:16px;line-height:21px;font-weight:700">Elm LLC<br><span class="mono" style="font-size:15px;color:#3F5470">$350,000</span></div>'
          f'<div class="abs" style="left:{X0 + wo + we + 70:.0f}px;top:{ly}px;font-size:16px;line-height:21px;font-weight:700;color:#3F5470">Six other loans<br><span class="mono" style="font-size:15px">$2,700,000</span></div>')
    cy = 530
    for i, (cap, big, sm) in enumerate([
        ("Ranked by loan name", f"{P_OAK}%", "largest loan: $550,000 / $3,600,000"),
        ("Grouped by guarantor", f"{P_G:.0f}%", "$550,000 + $350,000 = $900,000 / $3,600,000")]):
        x = 68 + i * 480
        b += (f'<div class="card" style="left:{x}px;top:{cy}px;width:464px;height:170px">'
              f'<div class="abs lbl" style="left:24px;top:20px">{cap}</div>'
              f'<div class="abs mono" style="left:24px;top:50px;font-size:56px;line-height:64px;color:#9C7F2B;white-space:nowrap">{big}</div>'
              f'<div class="abs" style="left:24px;top:126px;font-size:15.5px;color:#3F5470;white-space:nowrap">{sm}</div></div>')
    b += ('<div class="panel" style="top:728px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B;white-space:nowrap">$900,000 / $3,600,000</div>'
          '<div class="abs" style="left:350px;top:0;height:100%;width:570px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">= 25 percent. Lenders can group by guarantor and by market before ranking the largest exposures.</div></div>')
    foot = ("Source: OCC, Comptroller's Handbook, Concentrations of Credit v3.0 (Sept 30, 2026, p. 8): exposures that may perform similarly include those extended to a group of related borrowers "
            "and those dependent on the same source of repayment, including guarantors. Loan sizes, borrower names and the shared guarantor are illustrative. "
            "Arithmetic: 550,000 / 3,600,000 = 15.3%; 350,000 / 3,600,000 = 9.7%; 900,000 / 3,600,000 = 25%; 3,600,000 - 900,000 = 2,700,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PORTFOLIO CONCENTRATION</div></div>'
            f'<h1>One guarantor, two loan names<br><em>25 percent of the book</em></h1>'
            f'<div class="sub">Ranking by loan name can hide how much sits with one guarantor</div>{b}'
            f'<div class="foot" style="top:850px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"portfolio-concentration-by-borrower-example": ("images/2026-12-19/1727-fb-portfolio-concentration-by-borrower-example.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
