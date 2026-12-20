#!/usr/bin/env python3
"""Graphic for single-borrower-exposure-limit-basics. Run from repo root: python3 tools/weeks/2026-12-21-single-borrower-exposure-limit-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CAP_BASE, CAP, L1, L2 = 2400000, 300000, 235000, 110000   # illustrative
PCT = CAP / CAP_BASE * 100
TOTAL = L1 + L2
OVER = TOTAL - CAP
assert (PCT, TOTAL, OVER) == (12.5, 345000, 45000)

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
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase;white-space:nowrap}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.seg{position:absolute;top:520px;height:64px;display:flex;align-items:center;font-size:22px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    X0, W, MAX = 68, 944, 400000
    px = lambda v: W * v / MAX
    w1, w2, xc = px(L1), px(L2), px(CAP)
    b = ""
    for i, (big, cap, sm) in enumerate([
            ("$2,400,000", "Capital", "illustrative"),
            ("$300,000", "Cap on one borrower", "illustrative"),
            (f"{PCT}%", "Cap as percent of capital", "300,000 / 2,400,000")]):
        x = 68 + i * 324
        b += (f'<div class="card" style="left:{x}px;top:288px;width:296px;height:132px">'
              f'<div class="abs mono" style="left:20px;top:16px;font-size:36px;line-height:44px;color:#9C7F2B;white-space:nowrap">{big}</div>'
              f'<div class="abs" style="left:20px;top:68px;font-size:19px;font-weight:700;white-space:nowrap">{cap}</div>'
              f'<div class="abs" style="left:20px;top:98px;font-size:15px;color:#3F5470;white-space:nowrap">{sm}</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:456px">Same borrower, two loans (illustrative)</div>'
    b += f'<div class="seg mono" style="left:{X0}px;width:{w1:.1f}px;background:#C9A84C;border-radius:8px 0 0 8px;padding-left:18px">Loan 1: $235,000</div>'
    b += f'<div class="seg mono" style="left:{X0 + w1:.1f}px;width:{w2:.1f}px;background:#3F5470;color:#fff;border-radius:0 8px 8px 0;border-left:2px solid #F0EDE4;padding-left:14px">$110,000</div>'
    b += f'<div class="abs" style="left:{X0 + xc:.1f}px;top:496px;width:0;height:100px;border-left:3px dashed #0B1F3A"></div>'
    b += f'<div class="abs mono" style="left:{X0 + xc + 12:.0f}px;top:482px;font-size:17px;color:#0B1F3A;white-space:nowrap">Cap $300,000</div>'
    b += '<div class="abs" style="left:68px;top:604px;font-size:17px;color:#3F5470;white-space:nowrap">Each loan alone is under the cap.</div>'
    b += f'<div class="abs mono" style="left:560px;width:452px;text-align:right;top:604px;font-size:17px;color:#9C7F2B;white-space:nowrap">$345,000 total, $45,000 over</div>'
    b += ('<div class="card" style="left:68px;top:652px;width:464px;height:138px"><div class="abs lbl" style="left:22px;top:18px">Add up by borrower</div>'
          '<div class="abs" style="left:22px;top:48px;width:420px;font-size:18px;line-height:26px;color:#0B1F3A">The cap can count all loans to that borrower, not one loan at a time.</div></div>')
    b += ('<div class="card" style="left:548px;top:652px;width:464px;height:138px"><div class="abs lbl" style="left:22px;top:18px">Related exposure</div>'
          '<div class="abs" style="left:22px;top:48px;width:420px;font-size:18px;line-height:26px;color:#0B1F3A">Related borrowers, or loans repaid from the same source such as a guarantor, can count. Lenders can decide.</div></div>')
    b += ('<div class="panel" style="top:808px;height:76px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B;white-space:nowrap">$300,000 / $2,400,000 = 12.5%</div>'
          '<div class="abs" style="left:440px;top:0;height:100%;width:480px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Set the cap as a percent of capital, then add up by borrower.</div></div>')
    foot = ("Sources: OCC, Comptroller's Handbook, Concentrations of Credit v3.0 (Sept 2026, pp. 2 and 8): a large exposure to one borrower or related group, measured against capital, is a potential threat; "
            "exposures dependent on the same repayment source, including guarantors, may perform similarly. 12 CFR 32.5 (1-1-23 ed.): loans to separate borrowers are aggregated when a common enterprise exists. "
            "Inputs illustrative. Arithmetic: 300,000 / 2,400,000 = 12.5%; 235,000 + 110,000 = 345,000; 345,000 - 300,000 = 45,000.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">BORROWER EXPOSURE LIMITS</div></div>'
            f'<h1>One borrower, two loans<br><em>over a 12.5 percent cap</em></h1>'
            f'<div class="sub">A cap can count every loan to the same borrower</div>{b}'
            f'<div class="foot" style="top:902px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"single-borrower-exposure-limit-basics": ("images/2026-12-22/1021-li-single-borrower-exposure-limit-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
