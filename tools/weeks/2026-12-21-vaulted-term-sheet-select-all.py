#!/usr/bin/env python3
"""Graphic for Vaulted term sheet Select all. Run from repo root: python3 tools/weeks/2026-12-21-vaulted-term-sheet-select-all.py"""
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
.cb{position:absolute;left:22px;top:24px;width:30px;height:30px;border-radius:6px;border:2.5px solid #3F5470;background:#fff}
.cb.g{background:#C9A84C;border-color:#9C7F2B}
.ct{position:absolute;left:68px;top:22px;width:210px;font-size:22px;line-height:30px;font-weight:700}
.cd{position:absolute;left:22px;top:92px;width:244px;font-size:18px;line-height:26px;color:#3F5470}
.red{position:absolute;left:22px;right:22px;border-radius:10px;background:rgba(190,40,40,.08);border:1.5px solid rgba(190,40,40,.55);color:#A52626;font-weight:700;font-size:18px;line-height:24px;padding:12px 14px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
DASH = '<svg class="abs" style="left:22px;top:24px" width="30" height="30" viewBox="0 0 30 30"><rect x="1.25" y="1.25" width="27.5" height="27.5" rx="6" fill="#C9A84C" stroke="#9C7F2B" stroke-width="2.5"/><path d="M8 15 H22" stroke="#0B1F3A" stroke-width="3.5" stroke-linecap="round"/></svg>'
TICK = '<svg class="abs" style="left:22px;top:24px" width="30" height="30" viewBox="0 0 30 30"><rect x="1.25" y="1.25" width="27.5" height="27.5" rx="6" fill="#C9A84C" stroke="#9C7F2B" stroke-width="2.5"/><path d="M7.5 15.5 L13 21 L22.5 9.5" fill="none" stroke="#0B1F3A" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">The Select all checkbox</div>'
    cards = [('<div class="cb"></div>', "Unticked", "Values arrive unticked.", "You choose what to tick."),
             (DASH, "Some ticked", "The box shows as indeterminate.", "An N of M ticked count keeps score."),
             (TICK, "All ticked", "Select all takes it from some to every value.", "")]
    for i, (box, t, d, e) in enumerate(cards):
        x = 68 + i * 328
        b += (f'<div class="card" style="left:{x}px;top:322px;width:288px;height:262px">{box}'
              f'<div class="ct">{t}</div><div class="cd">{d}</div>'
              + (f'<div class="cd" style="top:178px">{e}</div>' if e else '')
              + ('<div class="red" style="top:176px">Red note counts the Unsure values</div>' if i == 2 else '') + '</div>')
    b += ('<div class="abs" style="left:68px;top:624px;width:944px;font-size:21px;line-height:30px">'
          'Select all never edits a value. It never saves anything. It never turns on <b>Use this for all my loans</b>.</div>')
    b += ('<div class="panel" style="top:710px;height:112px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Before you tick</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:610px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'A lender can look at the Unsure values again first. Ticking is a choice, not a default.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">TERM SHEET READER</div></div>'
            '<h1>Speed without<br><em>blind acceptance</em></h1>'
            '<div class="sub">Tick values yourself, or Select all, and see what is Unsure</div>'
            f'{b}<div class="foot" style="top:880px">Source: Vaulted, product backlog, Shipped, PR #64 (vaultedonline.com, 2026-11-08).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-term-sheet-select-all": ("images/2026-12-21/1247-fb-vaulted-term-sheet-select-all.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
