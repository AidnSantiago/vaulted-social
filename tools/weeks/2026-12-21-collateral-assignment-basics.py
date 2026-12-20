#!/usr/bin/env python3
"""Graphic for collateral-assignment-basics. Run from repo root: python3 tools/weeks/2026-12-21-collateral-assignment-basics.py"""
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
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def box(x, y, w, h, lab, big, small, col="#0B1F3A"):
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="abs lbl" style="left:20px;top:18px">{lab}</div>'
            f'<div class="abs mono" style="left:20px;top:48px;font-size:28px;color:{col};white-space:nowrap">{big}</div>'
            f'<div class="abs" style="left:20px;top:94px;width:{w-40}px;font-size:16px;line-height:22px;color:#3F5470">{small}</div></div>')

def gfx():
    b = box(68, 290, 270, 176, "Step 1", "$200,000", "A lender holds a note, secured by a deed of trust", "#3F5470")
    b += ARROW.format(x=345, y=368)
    b += box(388, 290, 270, 176, "Step 2", "Pledged", "It assigns the note and lien as collateral for its own obligation", "#9C7F2B")
    b += ARROW.format(x=665, y=368)
    b += box(708, 290, 304, 176, "Step 3", "Held", "The secured party keeps control until the obligations are fully paid", "#3F5470")
    cards = [("Possession", "One law firm article says warehouse lenders customarily take possession of the notes"),
             ("UCC rule", "A secured party may perfect a security interest in instruments by taking possession"),
             ("A note is an instrument", "Promissory notes are classed as instruments under the UCC")]
    for i, (t, d) in enumerate(cards):
        x = 68 + i * 320
        b += (f'<div class="card" style="left:{x}px;top:496px;width:304px;height:170px">'
              f'<div class="abs lbl" style="left:20px;top:18px">{t}</div>'
              f'<div class="abs" style="left:20px;top:50px;width:264px;font-size:17px;line-height:24px;color:#3F5470">{d}</div></div>')
    b += ('<div class="panel" style="top:696px;height:92px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:20px;line-height:27px;color:#3F5470">'
          'A collateral assignment pledges the note itself. Terms vary by state and by lender, so confirm specifics with counsel.</div></div>')
    foot = ("Sources: Berger Singerman, Considerations for Warehouse Mortgage Lenders (Sep 7, 2016); Cornell LII, UCC 9-313 (page undated, accessed 2026-12-20); "
            "White and Case, Lending: Taking Security, United States (May 1, 2025); Deeds.com, Texas collateral assignment of note form (validated Dec 14, 2026). Note amount is illustrative.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">COLLATERAL ASSIGNMENT</div></div>'
            f'<h1>Pledging a note<br><em>as collateral</em></h1>'
            f'<div class="sub">The note itself can secure another obligation</div>{b}'
            f'<div class="foot" style="top:818px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"collateral-assignment-basics": ("images/2026-12-26/1347-fb-collateral-assignment-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
