#!/usr/bin/env python3
"""Graphic for Vaulted lien waiver status. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-lien-waiver-status.py"""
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
.pill{position:absolute;left:22px;top:22px;padding:7px 16px;border-radius:999px;font-weight:700;font-size:19px;border:1.5px solid #3F5470;color:#3F5470;background:#fff}
.pill.g{background:#C9A84C;border-color:#C9A84C;color:#0B1F3A}
.pill.o{border-color:#9C7F2B;color:#9C7F2B;background:rgba(201,168,76,.14)}
.ct{position:absolute;left:22px;top:84px;width:244px;font-size:20px;line-height:27px;font-weight:700}
.cd{position:absolute;left:22px;top:150px;width:244px;font-size:18px;line-height:26px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Status tracked on each draw</div>'
    cards = [("Not received", "", "Nothing on file for that draw yet.", ""),
             ("Conditional", "o", "Only takes effect once the contractor is actually paid.", "Usually comes with the payment."),
             ("Unconditional", "g", "Effective as soon as it is signed.", "The one you want once the payment has cleared.")]
    for i, (t, c, d, e) in enumerate(cards):
        x = 68 + i * 328
        b += (f'<div class="card" style="left:{x}px;top:322px;width:288px;height:262px"><div class="pill {c}">{t}</div>'
              f'<div class="ct" style="top:86px">{d}</div>'
              + (f'<div class="cd" style="top:176px">{e}</div>' if e else '') + '</div>')
    b += ('<div class="abs" style="left:68px;top:614px;width:944px;font-size:21px;line-height:30px">'
          'A general contractor waiver does <b>not</b> cover unpaid subcontractors and suppliers.</div>')
    b += ('<div class="panel" style="top:680px;height:112px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Next draw</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:640px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'Before releasing it, a lender can confirm the waiver for the money already sent. Forms and rules vary by state.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">LIEN WAIVERS ON DRAWS</div></div>'
            '<h1>Lien waiver status<br><em>on every draw</em></h1>'
            '<div class="sub">Not received, conditional or unconditional</div>'
            f'{b}<div class="foot" style="top:830px">Source: Vaulted, Five things to check before you fund a construction draw (vaultedonline.com, 2026-11-20).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-lien-waiver-status": ("images/2026-12-12/1347-fb-vaulted-lien-waiver-status.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
