#!/usr/bin/env python3
"""Graphic for hazard insurance lapse basics. Run from repo root: python3 tools/weeks/2026-11-30-hazard-insurance-lapse-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

VALUE, PREM, GAP = 320000, 2555, 30
PER_DAY = PREM / 365
SKIPPED = PER_DAY * GAP

def gfx():
    assert PER_DAY == 7 and SKIPPED == 210
    track = 944
    w = track * GAP / 365
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative: one policy year, 365 days</div>'
    body += f'<div class="abs" style="left:68px;top:326px;width:{track}px;height:60px;border-radius:10px;background:#5B7DAE"></div>'
    body += f'<div class="abs" style="left:68px;top:326px;width:{w:.0f}px;height:60px;border-radius:10px 0 0 10px;background:#C9A84C"></div>'
    body += f'<div class="abs mono" style="left:{68+w+20:.0f}px;top:344px;font-size:22px;color:#fff">335 days covered</div>'
    body += '<div class="abs steel" style="left:68px;top:398px;font-size:18px">Gold: the 30 day gap with no policy in force. A claim dated inside it can stay uncovered.</div>'
    stats = [("$7 a day", "$2,555 premium / 365 days", "Illustrative yearly premium"),
             ("$210", "premium for the 30 day gap", "$7 a day x 30 days"),
             ("$320,000", "collateral value at stake", "Illustrative property value")]
    for i, (big, cap, small) in enumerate(stats):
        x = 68 + i * 321
        body += (f'<div class="card" style="left:{x}px;top:450px;width:302px;height:190px">'
                 f'<div class="abs mono gold" style="left:20px;top:22px;font-size:40px;white-space:nowrap">{big}</div>'
                 f'<div class="abs" style="left:20px;top:84px;width:262px;font-size:20px;line-height:26px;font-weight:700">{cap}</div>'
                 f'<div class="abs steel" style="left:20px;top:148px;width:262px;font-size:15px">{small}</div></div>')
    body += ('<div class="panel" style="top:672px;height:150px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:21px;line-height:30px;color:#3F5470">'
             'Lenders can check the expiration date, make sure they are listed on the policy, and request proof of renewal before it expires. Notice rules vary by state.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "A lapse is a gap in the", "collateral's cover",
                "Paying late protects going forward, not backward",
                body,
                "Sources: Insure.com, Policy lapse for nonpayment (updated Jul 29, 2026); The Baldwin Group, What happens to your mortgage if your home insurance is cancelled (updated Apr 2, 2026). "
                "Arithmetic: 2,555 / 365 = $7 a day; 7 x 30 = $210; 365 - 30 = 335 days. Premium, value and gap length illustrative.", 860)

PAGES = {"hazard-insurance-lapse-basics": ("images/2026-12-03/1727-fb-hazard-insurance-lapse-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
