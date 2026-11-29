#!/usr/bin/env python3
"""Graphic for vaulted-capital-before-health. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-capital-before-health.py"""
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
.foot{position:absolute;left:68px;width:720px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="29" height="20" viewBox="0 0 29 20">'
         '<path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#C9A84C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    items = [("1", "Money to Lend", "How much is available to lend?", "Capital"),
             ("2", "Portfolio Health", "How are the loans already out doing?", "Existing loans"),
             ("3", "The new deal", "Weigh it against both answers", "Decision")]
    b = '<div class="abs lbl" style="left:68px;top:292px">Before saying yes to a new deal</div>'
    for i, (n, t, d, pill) in enumerate(items):
        x = 68 + i * 332
        b += (f'<div class="card" style="left:{x}px;top:332px;width:280px;height:300px">'
              f'<div class="abs mono" style="left:24px;top:20px;font-size:60px;line-height:60px;color:#C9A84C">{n}</div>'
              f'<div class="abs" style="left:24px;top:104px;width:236px;font-family:Georgia,serif;font-size:29px;line-height:34px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:24px;top:186px;width:236px;font-size:19px;line-height:26px;color:#3F5470">{d}</div>'
              f'<div class="abs lbl" style="left:24px;bottom:22px">{pill}</div></div>')
        if i < 2:
            b += ARROW.format(x=x + 280 + 12, y=472)
    b += ('<div class="card" style="left:68px;top:662px;width:944px;height:84px">'
          '<div class="abs lbl" style="left:26px;top:0;height:100%;display:flex;align-items:center">In Vaulted</div>'
          '<div class="abs" style="left:190px;top:0;height:100%;width:720px;display:flex;align-items:center;font-size:21px;line-height:28px;font-weight:700">Money to Lend is shown above Portfolio Health.</div></div>')
    b += ('<div class="panel" style="top:772px;height:92px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Same order, every deal</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:480px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Asking in the same order can keep either question from being skipped.</div></div>')
    foot = "Source: Vaulted (vaultedonline.com) product backlog, Money to Lend above Portfolio Health, PR 59, Nov 7 2026, source dated 2026-11-08. The three-step order is a suggestion, not a Vaulted feature."
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">MONEY TO LEND</div></div>'
            f'<h1>Two questions come<br><em>before the yes</em></h1>'
            f'<div class="sub">Ask them in the same order every time</div>{b}'
            f'<div class="foot" style="top:896px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"capital-before-health": ("images/2026-12-01/1021-li-vaulted-capital-before-health.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
