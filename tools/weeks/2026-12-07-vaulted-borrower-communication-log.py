#!/usr/bin/env python3
"""Graphic for borrower communication log basics. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-borrower-communication-log.py"""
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
.q{position:absolute;left:24px;width:372px;font-size:21px;line-height:28px;font-style:italic}
.f{position:absolute;left:24px;width:424px;height:40px;display:flex;align-items:center;font-size:20px;border-top:1px solid rgba(11,31,58,.12)}
.f b{color:#9C7F2B;width:120px;font-size:15px;letter-spacing:.12em;text-transform:uppercase}
.st{position:absolute;top:0;width:288px;height:100%;padding:18px 20px;font-size:20px;line-height:26px}
.st span{display:block;color:#3F5470;font-size:16.5px;margin-top:6px;line-height:22px}
.arr{position:absolute;top:0;height:100%;display:flex;align-items:center;font-size:30px;color:#C9A84C;font-weight:700}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">No record</div>'
    b += '<div class="abs lbl" style="left:540px;top:284px">A log entry can hold</div>'
    b += ('<div class="card" style="left:68px;top:318px;width:420px;height:230px">'
          '<div class="q" style="top:26px">&ldquo;I sent it last week.&rdquo;</div>'
          '<div class="q" style="top:96px">&ldquo;I never saw it.&rdquo;</div>'
          '<div class="abs" style="left:24px;top:162px;width:372px;font-size:17px;line-height:24px;color:#3F5470">Memory against memory, with nothing written down.</div></div>')
    fields = [("Date", "When it happened"), ("Channel", "Call, email or text"), ("Asked", "What was requested"), ("Next", "What happens next")]
    b += '<div class="card" style="left:540px;top:318px;width:472px;height:230px">'
    for i, (k, v) in enumerate(fields):
        b += f'<div class="f" style="top:{12+i*52}px;{"border-top:none;" if i==0 else ""}"><b>{k}</b><span>{v}</span></div>'
    b += '</div>'
    b += '<div class="abs lbl" style="left:68px;top:584px">Document requests in Vaulted</div>'
    b += '<div class="card" style="left:68px;top:618px;width:944px;height:118px">'
    steps = [("Ask once", "Borrowers upload from their own secure login"), ("Review", "You accept it"), ("Or ask again", "Send it back with a note")]
    for i, (t, d) in enumerate(steps):
        b += f'<div class="st" style="left:{i*328}px"><b>{t}</b><span>{d}</span></div>'
        if i < 2:
            b += f'<div class="arr" style="left:{i*328+296}px">&rarr;</div>'
    b += '</div>'
    b += ('<div class="panel" style="top:764px;height:84px"><div class="abs" style="left:26px;right:26px;top:0;height:100%;display:flex;align-items:center;font-size:20px;line-height:27px;color:#3F5470">'
          '<span><b style="color:#9C7F2B">Takeaway:</b> keep a record of what was asked, and what came back.</span></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">EDUCATION</div><div class="eyebrow">BORROWER COMMUNICATION</div></div>'
            '<h1>Write it down<br><em>when it happens</em></h1>'
            '<div class="sub">A dated log can settle what was asked and what came back</div>'
            f'{b}<div class="foot" style="top:872px">Source: Vaulted (vaultedonline.com), page undated, accessed 2026-12-06. Log fields are an illustrative example, not a legal standard.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-borrower-communication-log": ("images/2026-12-10/1727-fb-vaulted-borrower-communication-log.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
