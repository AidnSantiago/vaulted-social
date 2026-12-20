#!/usr/bin/env python3
"""Graphic for default-vs-delinquency-basics. Run from repo root: python3 tools/weeks/2026-12-21-default-vs-delinquency-basics.py"""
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
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470;white-space:nowrap}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase;white-space:nowrap}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14px;line-height:20px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.num{position:absolute;left:20px;top:18px;width:36px;height:36px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:19px;display:flex;align-items:center;justify-content:center}
.ct{position:absolute;left:20px;top:70px;width:176px;font-size:21px;line-height:26px;font-weight:700}
.cd{position:absolute;left:20px;top:132px;width:176px;font-size:16px;line-height:23px;color:#3F5470}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'
ARROW = ('<svg class="abs" style="left:{x}px;top:{y}px" width="22" height="20" viewBox="0 0 29 20"><path d="M2 10 H24 M17 3 L25 10 L17 17" fill="none" stroke="#9C7F2B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def gfx():
    steps = [("1", "Payment due", "On the 1st of the month.", "#fff"),
             ("2", "Grace period", "Illustrative: 5 days. Late, but not yet an event of default.", "#fff"),
             ("3", "Notice and cure", "Illustrative: 10 days to pay after notice.", "#fff"),
             ("4", "Event of default", "Grace, notice and cure have lapsed. Remedies can start.", "#FBF3DC")]
    b = '<div class="abs lbl" style="left:68px;top:290px">Illustrative $230,000 loan, payment due on the 1st</div>'
    for i, (n, t, d, bg) in enumerate(steps):
        x = 68 + i * 243
        b += (f'<div class="card" style="left:{x}px;top:326px;width:212px;height:250px;background:{bg}">'
              f'<div class="num">{n}</div><div class="ct">{t}</div><div class="cd">{d}</div></div>')
        if i < 3:
            b += ARROW.format(x=x + 216, y=441)
    b += ('<div class="card" style="left:68px;top:606px;width:944px;height:120px">'
          '<div class="abs lbl" style="left:24px;top:18px">What the term means</div>'
          '<div class="abs" style="left:24px;top:48px;width:896px;font-size:19px;line-height:27px">'
          'Loan documents generally use event of default for a default for which all grace, notice and cure requirements have lapsed. Notice and cure terms vary by transaction.</div></div>')
    b += ('<div class="panel" style="top:756px;height:84px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;line-height:27px;color:#3F5470">'
          'Takeaway: read the note for its grace, notice and cure terms. They vary by note and by state. A lawyer can confirm.</div></div>')
    foot = ("Sources: Reed Smith, What just happened: a default or an event of default? (2026-03-06); Jenner &amp; Block, Commercial Real Estate Loan Defaults and Remedies "
            "(page undated, accessed 2026-12-20). 5-day grace and 10-day cure are illustrative. Terms vary by note and state. Not legal advice.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">DEFAULT, EXPLAINED</div></div>'
            f'<h1>Late is not the same<br><em>as an event of default</em></h1>'
            f'<div class="sub">Grace, notice and cure sit between a missed payment and remedies</div>{b}'
            f'<div class="foot" style="top:872px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"default-vs-delinquency-basics": ("images/2026-12-27/1347-fb-default-vs-delinquency-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
