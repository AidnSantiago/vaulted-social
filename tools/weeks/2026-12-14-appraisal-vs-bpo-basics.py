#!/usr/bin/env python3
"""Graphic for appraisal-vs-bpo-basics (valuation types). Run from repo root: python3 tools/weeks/2026-12-14-appraisal-vs-bpo-basics.py"""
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
.sub{position:absolute;left:68px;top:226px;font-size:20.5px;color:#3F5470;white-space:nowrap}
.card{position:absolute;border-radius:14px;background:#fff;border:1px solid rgba(11,31,58,.16)}
.lbl{font-size:14.5px;font-weight:700;letter-spacing:.16em;color:#9C7F2B;text-transform:uppercase}
.panel{position:absolute;left:68px;width:944px;border-radius:12px;background:rgba(11,31,58,.05);border:1.5px dashed rgba(154,123,34,.6)}
.foot{position:absolute;left:68px;width:944px;font-size:14.5px;line-height:21px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

CARDS = [("1", "Appraisal", "a valuation by a licensed real estate appraiser who does a full inspection of the property"),
         ("2", "Broker price opinion", "an estimate of value provided by a real estate sales professional"),
         ("3", "Automated valuation model", "a computer-generated value that uses mathematical models")]

def gfx():
    b = ""
    for i, (n, name, d) in enumerate(CARDS):
        x = 68 + i * 324
        b += (f'<div class="card" style="left:{x}px;top:290px;width:296px;height:316px">'
              f'<div class="abs" style="left:22px;top:20px;width:38px;height:38px;border-radius:50%;background:#C9A84C;color:#0B1F3A;font-weight:700;font-size:20px;display:flex;align-items:center;justify-content:center">{n}</div>'
              f'<div class="abs" style="left:22px;top:76px;width:252px;font-family:Georgia,serif;font-weight:700;font-size:26px;line-height:32px">{name}</div>'
              f'<div class="abs lbl" style="left:22px;top:166px">What it is</div>'
              f'<div class="abs" style="left:22px;top:192px;width:252px;font-size:19px;line-height:27px;color:#3F5470">{d}</div></div>')
    b += ('<div class="panel" style="top:644px;height:112px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;flex-direction:column;justify-content:center">'
          '<div class="lbl" style="margin-bottom:8px">Federal guidance for regulated banks</div>'
          '<div style="font-size:20px;line-height:28px">A broker price opinion cannot be used as an evaluation. A model result is not an appraisal.</div></div></div>')
    b += ('<div class="abs" style="left:68px;top:778px;width:944px;font-size:21px;line-height:29px;font-weight:700">'
          'What a private lender accepts varies by lender.<br>Lenders can note which type supports each loan file.</div>')
    foot = ("Sources: CFPB, Ask CFPB valuations (last modified Jul 24, 2024); Federal Register, Interagency Appraisal and Evaluation Guidelines "
            "(Dec 10, 2010). Card text quotes CFPB. Guidance wording is from the Federal Register notice and applies to regulated institutions.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">PROPERTY VALUATION</div></div>'
            '<h1>Three ways to value a property,<br><em>three different documents</em></h1>'
            '<div class="sub">Appraisal, broker price opinion and automated valuation model</div>'
            f'{b}<div class="foot" style="top:870px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div></body></html>')

PAGES = {"appraisal-vs-bpo-basics": ("images/2026-12-17/1247-fb-appraisal-vs-bpo-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
