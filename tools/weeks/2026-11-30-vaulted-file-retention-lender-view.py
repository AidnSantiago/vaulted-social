#!/usr/bin/env python3
"""Graphic for vaulted-file-retention-lender-view. Run from repo root: python3 tools/weeks/2026-11-30-vaulted-file-retention-lender-view.py"""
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
.foot{position:absolute;left:68px;width:944px;font-size:15px;line-height:22px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.bar{position:absolute;height:54px;border-radius:10px;display:flex;align-items:center;padding:0 18px;font-weight:700;font-size:19px}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="card" style="left:68px;top:290px;width:944px;height:284px">'
    b += '<div class="abs lbl" style="left:28px;top:22px">Schematic, not to scale</div>'
    b += '<div class="abs mono" style="left:28px;top:70px;font-size:17px;color:#3F5470">Day of upload</div>'
    b += '<div class="abs" style="left:240px;top:60px;width:0;height:190px;border-left:3px solid #0B1F3A"></div>'
    b += '<div class="abs" style="left:262px;top:72px;font-size:17px;color:#3F5470">A loan that runs longer than one year</div>'
    b += '<div class="bar" style="left:262px;top:104px;width:640px;background:#0B1F3A;color:#F0EDE4">Loan term</div>'
    b += '<div class="abs" style="left:262px;top:180px;font-size:17px;color:#3F5470">How long the uploaded file is kept</div>'
    b += '<div class="bar" style="left:262px;top:208px;width:360px;background:#C9A84C;color:#0B1F3A">One year, then deleted</div>'
    b += '<div class="abs" style="left:628px;top:216px;width:274px;font-size:17px;line-height:22px;color:#9C7F2B;font-weight:700">File gone, loan still open</div>'
    b += '</div>'
    b += ('<div class="card" style="left:68px;top:590px;width:458px;height:170px"><div class="abs lbl" style="left:22px;top:20px">The clock starts</div>'
          '<div class="abs" style="left:22px;top:54px;width:414px;font-family:Georgia,serif;font-size:32px;font-weight:700;line-height:38px">At upload, not at closing</div>'
          '<div class="abs" style="left:22px;top:124px;width:414px;font-size:18px;line-height:24px;color:#3F5470">Deleted by the daily scheduled job</div></div>')
    b += ('<div class="card" style="left:554px;top:590px;width:458px;height:170px"><div class="abs lbl" style="left:22px;top:20px">If an account closes</div>'
          '<div class="abs" style="left:22px;top:54px;width:414px;font-family:Georgia,serif;font-size:32px;font-weight:700;line-height:38px">All uploaded files are deleted</div>'
          '<div class="abs" style="left:22px;top:124px;width:414px;font-size:18px;line-height:24px;color:#3F5470">No waiting for the year to end</div></div>')
    b += ('<div class="panel" style="top:792px;height:96px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Plan around it</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:600px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Lenders may want to check their own record keeping requirements.</div></div>')
    foot = "Source: Vaulted (vaultedonline.com) product backlog, files from document requests, source dated 2026-11-08."
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">DOCUMENT RETENTION</div></div>'
            f'<h1>Will the file outlast<br><em>the loan?</em></h1>'
            f'<div class="sub">What lenders should know about how long uploads are kept</div>{b}'
            f'<div class="foot" style="top:918px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"vaulted-file-retention-lender-view": ("images/2026-12-02/1709-li-vaulted-file-retention-lender-view.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
