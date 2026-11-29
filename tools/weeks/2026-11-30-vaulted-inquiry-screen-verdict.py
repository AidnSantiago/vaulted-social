#!/usr/bin/env python3
"""Graphic for vaulted-inquiry-screen-verdict. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-inquiry-screen-verdict.py"""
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
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.row{position:absolute;left:24px;width:312px;height:46px;border-radius:10px;background:rgba(11,31,58,.05);border:1px solid rgba(11,31,58,.12);display:flex;align-items:center;padding-left:16px;font-size:19px;font-weight:700;color:#0B1F3A}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:700px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:456px;top:480px" width="44" height="30" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#C9A84C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    b = ''
    # left card: criteria set once in Settings
    b += '<div class="card" style="left:68px;top:284px;width:360px;height:460px">'
    b += '<div class="abs lbl" style="left:24px;top:22px">Set once in Settings</div>'
    for i, t in enumerate(["States", "Loan types", "Amount range", "Max LTV or LTC", "Minimum experience"]):
        b += f'<div class="row" style="top:{66 + i * 68}px">{t}</div>'
    b += '</div>'
    b += ARROW
    # right: two cards
    b += ('<div class="card" style="left:520px;top:284px;width:492px;height:210px">'
          '<div class="abs lbl" style="left:28px;top:22px">Inquiry card</div>'
          '<div class="abs" style="left:28px;top:56px;font-family:Georgia,serif;font-size:34px;font-weight:700">Pass or fail screen</div>'
          '<div class="abs" style="left:28px;top:112px;width:430px;font-size:19px;line-height:26px;color:#3F5470">Checked against the guidelines the owner set.</div></div>')
    b += ('<div class="card" style="left:520px;top:534px;width:492px;height:210px">'
          '<div class="abs lbl" style="left:28px;top:22px">Inquiry email</div>'
          '<div class="abs" style="left:28px;top:56px;font-family:Georgia,serif;font-size:34px;font-weight:700">One-line verdict</div>'
          '<div class="abs" style="left:28px;top:112px;width:430px;font-size:19px;line-height:26px;color:#3F5470">Included in the email for each inquiry.</div></div>')
    b += ('<div class="panel" style="top:774px;height:92px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Read order</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:660px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Screen result first, then the borrower story. Reading habits vary by lender.</div></div>')
    foot = "Source: Vaulted (vaultedonline.com) product backlog, Lending guidelines, Nov 12 2026, source dated 2026-11-08. Reading order is a suggestion, not a Vaulted feature."
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">LENDING GUIDELINES</div></div>'
            f'<h1>Read the screen first<br><em>then read the story</em></h1>'
            f'<div class="sub">What an inquiry shows against your own rules</div>{b}'
            f'<div class="foot" style="top:888px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"inquiry-screen-verdict": ("images/2026-12-02/1247-fb-vaulted-inquiry-screen-verdict.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
