#!/usr/bin/env python3
"""Graphic for vaulted-term-sheet-reader-documents. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-term-sheet-reader-documents.py"""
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
.num{position:absolute;left:24px;top:22px;width:40px;height:40px;border-radius:50%;background:#C9A84C;color:#0B1F3A;display:flex;align-items:center;justify-content:center;font-size:21px}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.ct{position:absolute;left:84px;top:24px;font-family:Georgia,serif;font-size:30px;font-weight:700}
.cd{position:absolute;left:84px;top:70px;width:830px;font-size:20px;line-height:28px;color:#3F5470}
.pill{position:absolute;right:24px;top:28px;padding:6px 14px;border-radius:999px;border:1px solid rgba(154,123,34,.6);color:#9C7F2B;font-size:15px;font-weight:700}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:700px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    rows = [("1", "It reads the term sheet", "The reader sits on the Documents tab and shows the values it found.", "READ"),
            ("2", "Values arrive unticked", "Select all, or Select these on the other-terms group. An N of M ticked count shows your choices.", "TICK"),
            ("3", "A red note flags Unsure", "It counts ticked values that are marked Unsure, so they can be checked against the sheet.", "CHECK")]
    b = ""
    for i, (n, t, d, p) in enumerate(rows):
        top = 290 + i * 150
        b += (f'<div class="card" style="left:68px;top:{top}px;width:944px;height:128px"><div class="num mono">{n}</div>'
              f'<div class="ct">{t}</div><div class="cd">{d}</div><div class="pill mono">{p}</div></div>')
    pan = ('<div class="panel" style="top:756px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Read, tick, review</div>'
           '<div class="abs" style="right:26px;top:0;height:100%;width:520px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">It never edits a value and never saves anything. You decide what is kept.</div></div>')
    foot = "Source: Vaulted (vaultedonline.com) product backlog, term sheet reader on the Documents tab and Select all panel, Nov 7 and Nov 8 2026, source dated 2026-11-08."
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">TERM SHEET READER</div></div>'
            f'<h1>Read the term sheet,<br><em>then tick what you keep</em></h1>'
            f'<div class="sub">What the reader on the Documents tab does, in order</div>{b}{pan}'
            f'<div class="foot" style="top:880px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"term-sheet-reader-documents": ("images/2026-12-01/1247-fb-vaulted-term-sheet-reader-documents.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
