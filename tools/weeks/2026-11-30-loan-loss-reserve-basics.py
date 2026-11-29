#!/usr/bin/env python3
"""Graphic for loan loss reserve basics. Run from repo root: python3 tools/weeks/2026-11-30-loan-loss-reserve-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

PORT, PCT, LOSS = 5000000, 1.5, 22000

def gfx():
    reserve = round(PORT * PCT / 100); left = reserve - LOSS
    assert (reserve, left) == (75000, 53000)
    S = 230 / reserve; base = 610; w = 150
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative reserve, before and after one loss</div>'
    cols = [("Reserve set", "$75,000", 0, reserve, "#C9A84C", "#0B1F3A"),
            ("Loss charged off", "$22,000", left, LOSS, "#5B7DAE", "#fff"),
            ("Reserve left", "$53,000", 0, left, "#8A9BB0", "#0B1F3A")]
    for i, (name, val, off, amt, col, ink) in enumerate(cols):
        x = 80 + i * 190
        top = base - (off + amt) * S; h = amt * S
        body += f'<div class="abs mono" style="left:{x}px;top:{top-34:.0f}px;width:{w}px;text-align:center;font-size:21px">{val}</div>'
        body += f'<div class="abs" style="left:{x}px;top:{top:.0f}px;width:{w}px;height:{h:.0f}px;border-radius:6px;background:{col}"></div>'
        body += f'<div class="abs" style="left:{x-10}px;top:{base+14}px;width:{w+20}px;text-align:center;font-size:17px;font-weight:700">{name}</div>'
    body += f'<div class="abs" style="left:68px;top:{base}px;width:580px;height:2px;background:rgba(11,31,58,.35)"></div>'
    body += ('<div class="card" style="left:670px;top:330px;width:342px;height:290px">'
             '<div class="abs lbl" style="left:22px;top:20px">The setup</div>'
             '<div class="abs mono gold" style="left:22px;top:54px;font-size:30px">$5,000,000</div>'
             '<div class="abs steel" style="left:22px;top:96px;font-size:17px">portfolio (illustrative)</div>'
             '<div class="abs mono gold" style="left:22px;top:140px;font-size:30px">x 1.5%</div>'
             '<div class="abs steel" style="left:22px;top:182px;font-size:17px">reserve rate (illustrative)</div>'
             '<div class="abs mono gold" style="left:22px;top:224px;font-size:30px">= $75,000</div></div>')
    body += ('<div class="panel" style="top:700px;height:100px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">TAKEAWAY</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:700px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
             'A reserve is an estimate set aside for loans that will probably go unpaid. Whether a private lender keeps one varies by lender.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Loan loss reserve,", "in one example",
                "A reserve is an estimate of loans a lender will probably not collect", body,
                "Sources: Federal Reserve, Interagency Policy Statement on the ALLL (page undated, accessed 2026-11-29); "
                "OCC, Comptroller's Handbook, Allowances for Credit Losses, v2.0 (July 2026). Illustrative figures. "
                "Arithmetic: 5,000,000 x 1.5% = 75,000; 75,000 - 22,000 = 53,000.", 850)

PAGES = {"loan-loss-reserve-basics": ("images/2026-12-03/1540-li-loan-loss-reserve-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
