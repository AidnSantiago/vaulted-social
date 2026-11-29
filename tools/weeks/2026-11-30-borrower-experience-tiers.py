#!/usr/bin/env python3
"""Graphic for borrower-experience-tiers. Run from repo root: python3 tools/weeks/2026-11-30-borrower-experience-tiers.py"""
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
.foot{position:absolute;left:68px;width:944px;font-size:14.5px;line-height:21px;color:#5A6B82}
.logo{position:absolute;left:68px;bottom:46px;display:flex;align-items:center;gap:12px;font-family:Georgia,serif;font-weight:700;font-size:27px;color:#C9A84C}
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

PRICE = 245000
TIERS = [("0 deals", "0 flips", "Lower leverage, stricter pricing", 58),
         ("3 deals", "1 to 4 flips", "Moderate leverage", 72),
         ("10 deals", "5 or more flips", "Higher leverage", 86)]

def gfx():
    b = f'<div class="abs lbl" style="left:68px;top:284px">Illustrative advance on a ${PRICE:,} purchase</div>'
    for i, (deals, tier, desc, pct) in enumerate(TIERS):
        adv = PRICE * pct // 100
        cash = PRICE - adv
        x = 68 + i * 321
        bw = 262
        b += (f'<div class="card" style="left:{x}px;top:318px;width:302px;height:416px">'
              f'<div class="abs" style="left:20px;top:20px;font-family:Georgia,serif;font-size:32px;font-weight:700">{deals}</div>'
              f'<div class="abs" style="left:20px;top:66px;font-size:17px;font-weight:700;color:#3F5470">Tier: {tier}</div>'
              f'<div class="abs" style="left:20px;top:92px;width:262px;font-size:16.5px;line-height:23px;color:#3F5470">{desc}</div>'
              f'<div class="abs mono" style="left:20px;top:148px;font-size:40px;color:#9C7F2B">{pct}%</div>'
              f'<div class="abs" style="left:20px;top:200px;font-size:15px;color:#5A6B82">of price (illustrative)</div>'
              f'<div class="abs" style="left:20px;top:232px;width:{bw}px;height:26px;border-radius:6px;background:rgba(11,31,58,.12)"></div>'
              f'<div class="abs" style="left:20px;top:232px;width:{bw * pct / 100:.1f}px;height:26px;border-radius:6px;background:#C9A84C"></div>'
              f'<div class="abs" style="left:20px;top:278px;font-size:15px;color:#5A6B82">Lender advances</div>'
              f'<div class="abs mono" style="left:20px;top:298px;font-size:26px">${adv:,}</div>'
              f'<div class="abs" style="left:20px;top:340px;font-size:15px;color:#5A6B82">Borrower brings</div>'
              f'<div class="abs mono" style="left:20px;top:360px;font-size:19px;white-space:nowrap">${cash:,}</div></div>')
    pan = ('<div class="panel" style="top:762px;height:88px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:21px;color:#9C7F2B">Track record, tiered</div>'
           '<div class="abs" style="right:26px;top:0;height:100%;width:540px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">A lender can tier borrowers by deals completed. Tiers and terms vary by lender.</div></div>')
    foot = ("Sources: RCN Capital, Fix &amp; Flip Lending for Repeat Investors (Feb 20, 2026), tiers by completed flips in the last 3 years; "
            "Biz2Credit, hard money requirements guide (Jun 8, 2026). The 58, 72 and 86 percent advances are illustrative. "
            "Arithmetic: 245,000 x 0.58 = 142,100; x 0.72 = 176,400; x 0.86 = 210,700; borrower brings 245,000 minus each: 102,900; 68,600; 34,300.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="hdr"><div class="tag">LENDER BASICS</div><div class="eyebrow">BORROWER TIERS</div></div>'
            f'<h1>Same loan, three track records.<br><em>Terms can step up with deals.</em></h1>'
            f'<div class="sub">One lender&#8217;s published tiers, with an illustrative worked example</div>{b}{pan}'
            f'<div class="foot" style="top:874px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"borrower-experience-tiers": ("images/2026-12-03/0825-fb-borrower-experience-tiers.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
