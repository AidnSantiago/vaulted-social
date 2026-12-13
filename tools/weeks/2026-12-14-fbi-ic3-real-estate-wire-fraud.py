#!/usr/bin/env python3
"""Graphic for FBI IC3 2025 Financial Fraud Kill Chain and wire verification. Run from repo root: python3 tools/weeks/2026-12-14-fbi-ic3-real-estate-wire-fraud.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ATT, FRZ = 1163919846, 679013183

def gfx():
    assert f"{ATT/1e9:.2f}" == "1.16" and round(FRZ/1e6) == 679 and round(FRZ/ATT*100) == 58
    track = 944
    w = track * FRZ / ATT
    b = '<div class="abs lbl" style="left:68px;top:290px">FBI Recovery Asset Team, 3,900 incidents in 2025</div>'
    b += '<div class="abs steel" style="left:68px;top:326px;font-size:18px">Attempted theft</div>'
    b += f'<div class="abs" style="left:68px;top:354px;width:{track}px;height:48px;border-radius:8px;background:#5B7DAE"></div>'
    b += '<div class="abs mono" style="left:86px;top:365px;font-size:22px;color:#FFFFFF">$1.16 billion</div>'
    b += '<div class="abs steel" style="left:68px;top:424px;font-size:18px">Frozen</div>'
    b += f'<div class="abs" style="left:68px;top:452px;width:{w:.0f}px;height:48px;border-radius:8px;background:#C9A84C"></div>'
    b += '<div class="abs mono" style="left:86px;top:463px;font-size:22px;color:#0B1F3A">$679 million</div>'
    b += '<div class="abs mono gold" style="right:68px;top:463px;font-size:26px;white-space:nowrap">58% success rate</div>'
    def card(x, lab, txt):
        return (f'<div class="card" style="left:{x}px;top:540px;width:458px;height:176px"><div class="abs lbl" style="left:22px;top:18px">{lab}</div>'
                f'<div class="abs" style="left:22px;top:50px;width:414px;font-size:19px;line-height:27px">{txt}</div></div>')
    b += card(68, "After a bad wire", "Time is of the essence. Contact your financial institution immediately and request a recall of the funds.")
    b += card(554, "Before the wire", "Verify any change in account number with the person making the request. Look up their phone number yourself.")
    b += ('<div class="panel" style="top:748px;height:96px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">CALL FIRST</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can look up the phone number themselves and call before acting on a wire change.</div></div>')
    return page("light", "DATA POINT", "PRIVATE LENDING, EXPLAINED", "Wire fraud freezes depend on speed", "a call first is the better fix",
                "FBI IC3 2025 Annual Report, Financial Fraud Kill Chain", b,
                "Sources: FBI IC3, 2025 Internet Crime Report, p. 17 (page undated, accessed 2026-12-13); FBI, Business Email Compromise page (last modified 2026-04-08). "
                "Arithmetic: $1,163,919,846 attempted = $1.16 billion; $679,013,183 frozen = $679 million; 679,013,183 / 1,163,919,846 = 58%.", 880)

PAGES = {"fbi-ic3-real-estate-wire-fraud": ("images/2026-12-18/1400-li-fbi-ic3-real-estate-wire-fraud.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
