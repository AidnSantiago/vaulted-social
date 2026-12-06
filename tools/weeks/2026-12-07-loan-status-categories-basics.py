#!/usr/bin/env python3
"""Graphic for loan-status-categories-basics. Run from repo root: python3 tools/weeks/2026-12-07-loan-status-categories-basics.py"""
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
.ct{position:absolute;left:22px;top:60px;font-family:Georgia,serif;font-size:28px;font-weight:700}
.cd{position:absolute;left:22px;top:104px;width:172px;font-size:17px;line-height:23px;color:#3F5470}
.pn{position:absolute;left:22px;top:22px;width:30px;height:30px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:16px;display:flex;align-items:center;justify-content:center}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    items = [("1", "Current", "Payments are up to date."),
             ("2", "Late", "The borrower is not up to date on payments."),
             ("3", "Matured", "The day the final payment is due has arrived."),
             ("4", "Paid off", "The balance is settled.")]
    b = ""
    for i, (n, t, d) in enumerate(items):
        x = 68 + i * 242
        b += f'<div class="card" style="left:{x}px;top:296px;width:222px;height:200px"><div class="pn">{n}</div><div class="ct">{t}</div><div class="cd">{d}</div></div>'
    b += ('<div class="abs" style="left:68px;top:526px;font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B">ILLUSTRATIVE LOAN</div>'
          '<div class="card" style="left:68px;top:558px;width:944px;height:110px">'
          '<div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:26px;color:#9C7F2B">$250,000 x 11.5% / 12 = $2,395.83</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:260px;display:flex;align-items:center;font-size:18px;line-height:24px;color:#3F5470">Monthly interest-only payment on the example loan</div></div>')
    b += ('<div class="panel" style="top:698px;height:100px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Late + matured</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">A loan can be late and matured at once. A matured loan can still carry a full balance.</div></div>')
    foot = ("Sources: Upstart, Delinquent loans (updated 2026-02-24); Rocket Mortgage, What is a mortgage maturity date (updated 2025-10-15). "
            "Arithmetic: 250000 x 0.115 / 12 = 2,395.83. Loan amount and rate are illustrative.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">EDUCATION</div><div class="eyebrow">LOAN STATUSES</div></div>'
            f'<h1>Four statuses, one loan<br><em>Know which one it is</em></h1>'
            f'<div class="sub">Plain-English labels a lender can track</div>{b}'
            f'<div class="foot" style="top:826px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"loan-status-categories-basics": ("images/2026-12-08/1727-fb-loan-status-categories-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
