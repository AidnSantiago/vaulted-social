#!/usr/bin/env python3
"""Graphic for Vaulted open permit condition. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-open-permit-condition.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute} .mono{font-family:'DejaVu Sans Mono',Menlo,monospace;font-weight:700}
.hdr{position:absolute;left:68px;top:54px;display:flex;align-items:center;gap:16px}
.tag{padding:7px 16px;border-radius:999px;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:15px;letter-spacing:.18em}
.eyebrow{font-size:15px;font-weight:700;letter-spacing:.2em;color:#3F5470}
h1{position:absolute;left:68px;top:104px;font-family:Georgia,'Liberation Serif',serif;font-size:45px;line-height:54px;white-space:nowrap}
h1 em{font-style:normal;color:#9C7F2B}
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.row{position:absolute;left:0;height:62px;border-top:1px solid rgba(11,31,58,.12)}
.c{position:absolute;top:0;height:100%;display:flex;align-items:center;font-size:19px}
.n{position:absolute;left:22px;width:34px;height:34px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:18px;display:flex;align-items:center;justify-content:center}
.st{position:absolute;left:68px;font-size:19px;line-height:25px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Open permit</div>'
    b += '<div class="abs lbl" style="left:488px;top:284px">Closing checklist (illustrative)</div>'
    steps = [("Permit issued", "Work is allowed to start"), ("Final inspection", "A contractor may not request it"), ("Permit stays open", "Not closed out")]
    b += '<div class="card" style="left:68px;top:318px;width:392px;height:290px">'
    for i, (t, d) in enumerate(steps):
        y = 24 + i * 88
        b += f'<div class="n" style="top:{y}px">{i+1}</div><div class="st" style="top:{y-2}px"><b>{t}</b><br><span style="color:#3F5470;font-size:17px">{d}</span></div>'
    b += '</div>'
    rows = [("Appraisal report", "Appraiser"), ("Insurance binder", "Insurance agent"), ("Permit status check", "Lender team"), ("Title commitment", "Title company")]
    b += '<div class="card" style="left:488px;top:318px;width:524px;height:290px">'
    b += '<div class="abs lbl" style="left:24px;top:16px;font-size:13px">Condition</div><div class="abs lbl" style="left:318px;top:16px;font-size:13px">Owner</div>'
    for i, (c, o) in enumerate(rows):
        hi = (i == 2)
        bg = 'background:rgba(201,168,76,.22);' if hi else ''
        b += (f'<div class="row" style="top:{44+i*62}px;width:524px;{bg}"><div class="c" style="left:24px;font-weight:{700 if hi else 400}">{c}</div>'
              f'<div class="c" style="left:318px;color:#3F5470">{o}</div></div>')
    b += '</div>'
    b += ('<div class="abs" style="left:68px;top:640px;width:944px;font-size:21px;line-height:30px;color:#0B1F3A">'
          'Example: <span class="mono" style="color:#9C7F2B">$140,000</span> purchase, <span class="mono" style="color:#9C7F2B">$60,000</span> rehab (illustrative).</div>')
    b += ('<div class="panel" style="top:700px;height:112px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Blocking stop</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Moving a loan&rsquo;s stage past an open blocking condition is stopped with a list of what&rsquo;s open, and the lender can choose &ldquo;Move anyway&rdquo;.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">OPEN PERMITS AND CLOSING CONDITIONS</div></div>'
            '<h1>An open permit is a checklist item,<br><em>not a closing surprise.</em></h1>'
            '<div class="sub">A named owner for the permit check</div>'
            f'{b}<div class="foot" style="top:836px">Sources: South Florida Agent Magazine (2026-08-10); Lendworth (2026-09-01), lenders may require the issue corrected before closing. Product text: Vaulted (vaultedonline.com), accessed 2026-11-08. Conditions, owners and amounts illustrative. Requirements vary by lender.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-open-permit-condition": ("images/2026-11-30/1727-fb-vaulted-open-permit-condition.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
