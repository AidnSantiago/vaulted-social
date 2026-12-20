#!/usr/bin/env python3
"""Graphic for vaulted-document-review-loop. Run from repo root: python3 tools/weeks/2026-12-21-vaulted-document-review-loop.py"""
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
.opt{position:absolute;left:24px;width:380px;height:56px;border-radius:10px;border:1.5px solid rgba(11,31,58,.18);display:flex;align-items:center;padding:0 18px;font-size:21px;font-weight:700}
.opt.gold{background:#C9A84C;border-color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">The vague version</div>'
    b += '<div class="abs lbl" style="left:540px;top:284px">The lender can</div>'
    b += ('<div class="card" style="left:68px;top:318px;width:420px;height:262px">'
          '<div class="abs" style="left:24px;top:28px;font-size:16px;letter-spacing:.12em;color:#9C7F2B;font-weight:700">EMAIL</div>'
          '<div class="abs" style="left:24px;top:64px;width:372px;font-size:26px;line-height:34px;font-style:italic">&ldquo;Please resend.&rdquo;</div>'
          '<div class="abs" style="left:24px;top:142px;width:372px;font-size:18px;line-height:26px;color:#3F5470">Which document? What was wrong with it? The borrower may have to ask.</div></div>')
    b += '<div class="card" style="left:540px;top:318px;width:472px;height:262px">'
    for i, (t, g) in enumerate([("Download the file", ""), ("Accept it", ""), ("Ask again with a note", " gold")]):
        b += f'<div class="opt{g}" style="top:{24+i*72}px">{t}</div>'
    b += '<div class="abs" style="left:24px;top:240px;font-size:15px;color:#5A6B82"></div></div>'
    b += '<div class="abs lbl" style="left:68px;top:614px">What the borrower sees</div>'
    b += ('<div class="card" style="left:68px;top:648px;width:944px;height:112px">'
          '<div class="abs" style="left:28px;top:0;height:100%;width:430px;display:flex;flex-direction:column;justify-content:center;font-size:20px;line-height:27px"><b>&ldquo;Documents for your lender&rdquo;</b><span style="color:#3F5470;font-size:17px">in the portal, with an upload button on each request</span></div>'
          '<div class="abs" style="left:470px;top:0;height:100%;display:flex;align-items:center;font-size:30px;color:#C9A84C;font-weight:700">&rarr;</div>'
          '<div class="abs" style="left:530px;top:0;height:100%;width:386px;display:flex;flex-direction:column;justify-content:center;font-size:20px;line-height:27px"><b>The review note</b><span style="color:#3F5470;font-size:17px">shown on the request. Emails are sent both ways.</span></div></div>')
    b += ('<div class="panel" style="top:790px;height:76px"><div class="abs" style="left:26px;right:26px;top:0;height:100%;display:flex;align-items:center;font-size:20px;line-height:27px;color:#3F5470">'
          '<span><b style="color:#9C7F2B">Takeaway:</b> a note that says what to fix gives the borrower something to act on.</span></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">PRODUCT</div><div class="eyebrow">DOCUMENT REVIEW</div></div>'
            '<h1>Replace &ldquo;please resend&rdquo;<br><em>with a review note</em></h1>'
            '<div class="sub">Download, Accept, or Ask again with a note</div>'
            f'{b}<div class="foot" style="top:884px;width:700px">Source: Vaulted product backlog, live feature (shipped Nov 13, 2026).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-document-review-loop": ("images/2026-12-22/1247-fb-vaulted-document-review-loop.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
