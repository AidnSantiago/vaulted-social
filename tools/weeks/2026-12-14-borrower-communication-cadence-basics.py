#!/usr/bin/env python3
"""Graphic for borrower-communication-cadence-basics. Run from repo root: python3 tools/weeks/2026-12-14-borrower-communication-cadence-basics.py"""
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
.box{position:absolute;left:24px;top:24px;width:30px;height:30px;border-radius:7px;border:2.5px solid #9C7F2B;background:#F6F3EA}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    nodes = [
        ("Before draw 1", "Agree the rhythm", "Put the schedule in writing so both sides know what to expect."),
        ("Every two weeks", "Short update", "Illustrative: progress, issues and what is coming next."),
        ("After each inspection", "Follow-up call", "Walk through the findings and any open items."),
        ("Any variance", "Discuss right away", "A budget variance is raised with the borrower immediately."),
    ]
    b = '<div class="abs lbl" style="left:68px;top:284px">An illustrative cadence, set up front</div>'
    b += '<div class="abs" style="left:68px;top:392px;width:944px;height:4px;background:#C9A84C;border-radius:2px"></div>'
    for i, (when, t, d) in enumerate(nodes):
        x = 68 + i * 242
        b += (f'<div class="abs" style="left:{x}px;top:381px;width:26px;height:26px;border-radius:50%;background:#C9A84C;border:4px solid #F0EDE4;box-shadow:0 0 0 2px #9C7F2B"></div>'
              f'<div class="abs lbl" style="left:{x}px;top:334px;width:226px;font-size:13px;letter-spacing:.1em">{when}</div>'
              f'<div class="card" style="left:{x}px;top:432px;width:226px;height:218px">'
              f'<div class="abs" style="left:18px;top:20px;width:190px;font-size:23px;line-height:29px;font-weight:700">{t}</div>'
              f'<div class="abs" style="left:18px;top:96px;width:190px;font-size:16.5px;line-height:23px;color:#3F5470">{d}</div></div>')
    b += ('<div class="card" style="left:68px;top:672px;width:944px;height:118px"><div class="box" style="top:44px"></div>'
          '<div class="abs lbl" style="left:72px;top:22px">Then keep the record</div>'
          '<div class="abs" style="left:72px;top:50px;width:860px;font-size:18px;line-height:26px;font-weight:700">Staff should document conversations with borrowers<br>in which material information is discussed.</div></div>')
    b += ('<div class="panel" style="top:812px;height:66px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;line-height:26px;color:#3F5470">'
          'The cadence sets expectations. The file shows what was said.</div></div>')
    foot = ("Source: NCUA Examiner's Guide, Commercial Loan Administration (last updated Oct. 14, 2021); "
            "NCUA Examiner's Guide, Construction and Development Loans (last updated Nov. 25, 2016). Every two weeks and after each inspection are illustrative choices, not a sourced norm.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">CONSTRUCTION LOANS, EXPLAINED</div></div>'
            f'<h1>Set the borrower update rhythm<br><em>before the first draw</em></h1>'
            f'<div class="sub">A cadence agreed in writing, and a record of what was said</div>{b}'
            f'<div class="foot" style="top:904px;width:944px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"borrower-communication-cadence-basics": ("images/2026-12-16/1709-li-borrower-communication-cadence-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
