#!/usr/bin/env python3
"""Graphic for vaulted-document-file-types. Run from repo root: python3 tools/weeks/2026-12-21-vaulted-document-file-types.py"""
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
.ft{position:absolute;width:290px;height:104px;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.ft b{position:absolute;left:22px;top:20px;font-family:'DejaVu Sans Mono',monospace;font-size:34px;color:#9C7F2B}
.ft span{position:absolute;left:22px;top:64px;font-size:17px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">Six accepted file types</div>'
    types = [("PDF", "document"), ("JPEG", "image"), ("PNG", "image"),
             ("HEIC", "image"), ("DOCX", "Word document"), ("XLSX", "spreadsheet")]
    for i, (t, d) in enumerate(types):
        x = 68 + (i % 3) * 327
        y = 318 + (i // 3) * 124
        b += f'<div class="ft" style="left:{x}px;top:{y}px"><b>{t}</b><span>{d}</span></div>'
    b += ('<div class="card" style="left:68px;top:582px;width:455px;height:150px">'
          '<div class="abs" style="left:24px;top:22px;font-size:15px;letter-spacing:.14em;font-weight:700;color:#9C7F2B">CHECKED BY</div>'
          '<div class="abs" style="left:24px;top:56px;font-size:38px;font-family:Georgia,serif;font-weight:700">their contents</div>'
          '<div class="abs" style="left:24px;top:108px;font-size:17px;color:#3F5470">what is inside the file is checked</div></div>')
    b += ('<div class="card" style="left:557px;top:582px;width:455px;height:150px">'
          '<div class="abs" style="left:24px;top:22px;font-size:15px;letter-spacing:.14em;font-weight:700;color:#9C7F2B">SIZE LIMIT</div>'
          '<div class="abs" style="left:24px;top:56px;font-size:46px;font-family:\'DejaVu Sans Mono\',monospace;font-weight:700;color:#0B1F3A">20 MB</div>'
          '<div class="abs" style="left:24px;top:116px;font-size:17px;color:#3F5470">up to 20 MB</div></div>')
    b += ('<div class="panel" style="top:770px;height:76px"><div class="abs" style="left:26px;right:26px;top:0;height:100%;display:flex;align-items:center;font-size:20px;line-height:27px;color:#3F5470">'
          '<span><b style="color:#9C7F2B">Takeaway:</b> tell borrowers the accepted types and the 20 MB limit up front.</span></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">PRODUCT</div><div class="eyebrow">FILES</div></div>'
            '<h1>Which file types<br><em>does Vaulted accept?</em></h1>'
            '<div class="sub">PDF, JPEG, PNG, HEIC, DOCX and XLSX, up to 20 MB</div>'
            f'{b}<div class="foot" style="top:870px;width:700px">Source: Vaulted product backlog, live feature (shipped Nov 13, 2026).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-document-file-types": ("images/2026-12-24/1247-fb-vaulted-document-file-types.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
