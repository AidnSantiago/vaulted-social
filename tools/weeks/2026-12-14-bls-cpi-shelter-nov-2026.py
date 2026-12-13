#!/usr/bin/env python3
"""Graphic for BLS CPI shelter, November 2026. Run from repo root: python3 tools/weeks/2026-12-14-bls-cpi-shelter-nov-2026.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RENT, DEBT = 1520, 1300

def gfx():
    new = RENT * 1.03
    a, b = RENT / DEBT, new / DEBT
    assert f"{a:.2f}" == "1.17" and f"{b:.2f}" == "1.20" and f"{new:,.2f}" == "1,565.60"
    body = '<div class="abs lbl" style="left:68px;top:276px">BLS CPI, as of the November 2026 release</div>'
    def stat(x, big, cap, small):
        return (f'<div class="card" style="left:{x}px;top:312px;width:300px;height:156px">'
                f'<div class="abs mono gold" style="left:22px;top:18px;font-size:50px">{big}</div>'
                f'<div class="abs" style="left:22px;top:86px;width:256px;font-size:19px;line-height:23px;font-weight:700">{cap}</div>'
                f'<div class="abs steel" style="left:22px;top:118px;font-size:15px">{small}</div></div>')
    body += stat(68, "+0.4%", "Shelter, November", "one month")
    body += stat(390, "+3.7%", "Shelter, 12 months", "Nov 2025 to Nov 2026")
    body += stat(712, "+3.0%", "Rent, 12 months", "rent of primary residence")
    body += '<div class="abs lbl" style="left:68px;top:498px">Illustrative: $1,300 monthly debt service</div>'
    def col(x, when, rent, d, big):
        c = "gold" if big else ""
        bd = "border:2px solid #9A7B22;" if big else ""
        return (f'<div class="card" style="left:{x}px;top:534px;width:420px;height:190px;{bd}">'
                f'<div class="abs steel" style="left:26px;top:18px;font-size:19px">{when}</div>'
                f'<div class="abs mono {c}" style="left:26px;top:50px;font-size:44px">{rent}</div>'
                f'<div class="abs steel" style="left:26px;top:116px;font-size:17px">Monthly rent</div>'
                f'<div class="abs mono {c}" style="left:26px;top:140px;font-size:30px">DSCR {d}</div></div>')
    body += col(68, "Rent on the lease", f"${RENT:,}", f"{a:.2f}", False)
    body += col(592, "If the lease grew 3.0%", f"${new:,.2f}", f"{b:.2f}", True)
    body += ('<svg class="abs" style="left:506px;top:608px" width="68" height="36" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9A7B22" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    body += ('<div class="panel" style="top:756px;height:92px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">LEASE FIRST</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">Lenders can underwrite from the lease and treat index growth as context, not a forecast.</div></div>')
    return page("light", "THIS WEEK", "PRIVATE LENDING, EXPLAINED", "Shelter prices rose 3.7% in a year,", "so underwrite the lease, not the index",
                "BLS Consumer Price Index, November 2026, released December 10, 2026", body,
                "Source: U.S. Bureau of Labor Statistics, Consumer Price Index news release for November 2026, Dec 10, 2026 (page undated, accessed 2026-12-13); "
                "Table 1 for rent. BLS CPI rent factsheet, Dec 1, 2026. Rent and debt service are illustrative. Arithmetic: 1,520 / 1,300 = 1.17; "
                "1,520 x 1.03 = 1,565.60; 1,565.60 / 1,300 = 1.20.", 904)

PAGES = {"bls-cpi-shelter-nov-2026": ("images/2026-12-16/0856-fb-bls-cpi-shelter-nov-2026.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
