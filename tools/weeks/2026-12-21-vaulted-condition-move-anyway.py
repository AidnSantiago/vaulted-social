#!/usr/bin/env python3
"""Graphic for vaulted-condition-move-anyway. Run from repo root: python3 tools/weeks/2026-12-21-vaulted-condition-move-anyway.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px}
body{position:relative;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;color:#0B1F3A;background:linear-gradient(180deg,#F6F3EA 0%,#F0EDE4 100%)}
.abs{position:absolute}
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
.row{position:absolute;left:20px;right:20px;height:62px;border-radius:10px;border:1.5px solid rgba(11,31,58,.14);background:#FAF8F2}
.row .t{position:absolute;left:52px;top:11px;font-size:20px;font-weight:700}
.row .o{position:absolute;left:52px;top:36px;font-size:15px;color:#3F5470}
.row .s{position:absolute;right:16px;top:19px;font-size:14px;font-weight:700;letter-spacing:.1em;color:#9C7F2B}
.dot{position:absolute;left:16px;top:21px;width:20px;height:20px;border-radius:50%;border:2.5px solid #9C7F2B;background:#fff}
.dot.done{background:#C9A84C;border-color:#C9A84C}
.btn{position:absolute;left:24px;right:24px;height:52px;border-radius:10px;border:1.5px solid rgba(11,31,58,.2);display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700}
.btn.gold{background:#C9A84C;border-color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def row(y, title, owner, status, done=False):
    return (f'<div class="row" style="top:{y}px"><div class="dot{" done" if done else ""}"></div>'
            f'<div class="t">{title}</div><div class="o">{owner}</div><div class="s">{status}</div></div>')

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Per-loan checklist</div>'
    b += '<div class="abs lbl" style="left:560px;top:284px">Stage move</div>'
    b += '<div class="card" style="left:68px;top:318px;width:452px;height:352px">'
    b += row(20, "Title commitment", "Owner: set per item", "OPEN")
    b += row(100, "Insurance binder", "Owner: set per item", "OPEN")
    b += row(180, "Appraisal", "Owner: set per item", "DONE", True)
    b += '<div class="abs" style="left:20px;top:262px;width:412px;font-size:16px;line-height:23px;color:#3F5470">Illustrative items. A template can be saved for all loans.</div></div>'
    b += '<div class="abs" style="left:530px;top:466px;font-size:34px;color:#C9A84C;font-weight:700">&rarr;</div>'
    b += ('<div class="card" style="left:580px;top:318px;width:432px;height:352px">'
          '<div class="abs" style="left:24px;top:22px;font-size:22px;font-weight:700">Stopped: open conditions</div>'
          '<div class="abs" style="left:24px;top:58px;width:384px;font-size:17px;line-height:25px;color:#3F5470">Title commitment<br>Insurance binder</div>'
          '<div class="abs" style="left:24px;top:150px;width:384px;font-size:16px;line-height:23px;color:#3F5470">The list shows what is open. The lender can choose Move anyway.</div>'
          '<div class="btn gold" style="top:236px">Move anyway</div></div>')
    b += ('<div class="panel" style="top:706px;height:100px"><div class="abs" style="left:26px;right:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;line-height:29px;color:#3F5470">'
          '<span><b style="color:#9C7F2B">Takeaway:</b> a stop with a list makes advancing past an open item a deliberate choice.</span></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">PRODUCT</div><div class="eyebrow">LOAN CONDITIONS</div></div>'
            '<h1>An open condition<br><em>stops the stage move</em></h1>'
            '<div class="sub">The lender sees what is open, then chooses</div>'
            f'{b}<div class="foot" style="top:840px;width:700px">Source: Vaulted product backlog, live feature (shipped Nov 12, 2026). Checklist items and screen layout are illustrative.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-condition-move-anyway": ("images/2026-12-23/1247-fb-vaulted-condition-move-anyway.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
