#!/usr/bin/env python3
"""Graphic for estoppel certificate basics. Run from repo root: python3 tools/weeks/2026-11-30-estoppel-certificate-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def gfx():
    body = '<div class="abs lbl" style="left:68px;top:290px">Illustrative check: two documents, same two numbers</div>'
    cols = [("Borrower rent roll", "What the borrower reports"), ("Tenant estoppel", "What the tenant signs")]
    for i, (h, s) in enumerate(cols):
        x = 68 + i * 490
        body += (f'<div class="card" style="left:{x}px;top:326px;width:454px;height:236px">'
                 f'<div class="abs" style="left:24px;top:18px;font-size:23px;font-weight:700">{h}</div>'
                 f'<div class="abs steel" style="left:24px;top:50px;font-size:16px">{s}</div>'
                 f'<div class="abs" style="left:24px;top:94px;font-size:18px">Monthly rent</div>'
                 f'<div class="abs mono gold" style="right:24px;top:88px;font-size:30px">$2,400</div>'
                 f'<div class="abs" style="left:24px;top:150px;font-size:18px">Security deposit</div>'
                 f'<div class="abs mono gold" style="right:24px;top:144px;font-size:30px">$2,400</div></div>')
    body += '<div class="abs mono gold" style="left:512px;top:416px;font-size:40px;width:56px;text-align:center">=</div>'
    body += '<div class="abs lbl" style="left:68px;top:592px">What sources say a certificate can cover</div>'
    cells = [("Rent", "The amount of rent payable by the tenant."),
             ("Deposits", "Whether prepaid rent or security deposits have been paid."),
             ("Lease status", "Whether the lease is in good standing, and any unresolved landlord defaults.")]
    for i, (h, d) in enumerate(cells):
        x = 68 + i * 321
        body += (f'<div class="card" style="left:{x}px;top:628px;width:302px;height:150px"><div class="abs lbl" style="left:20px;top:16px">{h}</div>'
                 f'<div class="abs" style="left:20px;top:46px;width:262px;font-size:17px;line-height:24px">{d}</div></div>')
    body += ('<div class="panel" style="top:800px;height:86px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">COMPARE THEM</div>'
             '<div class="abs" style="right:26px;top:0;height:100%;width:620px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Lenders can check the tenant statement against the rent roll. Practice varies by state and lender. Not legal advice.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "What does the tenant", "say in writing?",
                "A tenant estoppel certificate, in one worked example", body,
                "Sources: Reinhart Boerner Van Deuren, What Is a Tenant Estoppel Certificate and Why Are They Used? (published 2008-09-14); "
                "Blakes, Tenant Estoppel Certificates (2026-01-12). Rent and deposit figures are illustrative.", 925)

PAGES = {"estoppel-certificate-basics": ("images/2026-12-04/1247-fb-estoppel-certificate-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
