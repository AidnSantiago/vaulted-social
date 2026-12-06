#!/usr/bin/env python3
"""Graphic for Vaulted borrower portal draws. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-borrower-portal-draws.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
src = open(os.path.join(ROOT, "tools/weeks/2026-11-30-vaulted-open-permit-condition.py")).read()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
V = eval(re.search(r"^V = (.*)$", src, re.M).group(1))

def col(x, n, head, lines, extra=""):
    h = (f'<div class="card" style="left:{x}px;top:300px;width:292px;height:330px">'
         f'<div class="n" style="top:22px">{n}</div>'
         f'<div class="abs lbl" style="left:70px;top:30px;font-size:13px">{head[0]}</div>'
         f'<div class="abs" style="left:22px;top:80px;width:250px;font-size:23px;line-height:29px;font-weight:700">{head[1]}</div>')
    y = 150
    for l in lines:
        h += f'<div class="abs" style="left:22px;top:{y}px;width:250px;font-size:17.5px;line-height:25px;color:#3F5470">{l}</div>'
        y += 34
    return h + extra + '</div>'

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:268px">One draw, three records</div>'
    b += col(68, 1, ("Borrower portal", "Request, with photos"), ["Sent by the borrower", "Borrower sees only the loans the lender invited"])
    b = b.replace("top:150px;width:250px;font-size:17.5px;line-height:25px;color:#3F5470\">Borrower sees", "top:150px;width:250px;font-size:17.5px;line-height:25px;color:#3F5470\">Borrower sees")
    b += col(394, 2, ("Lender records", "Inspection record"), ["The inspector", "The day it was ordered", "The day it was done"])
    pills = "".join(f'<div class="abs mono" style="left:22px;top:{150+i*50}px;padding:7px 14px;border-radius:999px;border:1px solid rgba(154,123,34,.6);font-size:15px;color:#9C7F2B;background:{bg}">{t}</div>'
                    for i, (t, bg) in enumerate([("Not received", "transparent"), ("Conditional", "transparent"), ("Unconditional", "rgba(201,168,76,.22)")]))
    b += (f'<div class="card" style="left:720px;top:300px;width:292px;height:330px"><div class="n" style="top:22px">3</div>'
          '<div class="abs lbl" style="left:70px;top:30px;font-size:13px">Lender tracks</div>'
          '<div class="abs" style="left:22px;top:80px;width:250px;font-size:23px;line-height:29px;font-weight:700">Lien waiver status</div>' + pills + '</div>')
    b += '<div class="abs mono" style="left:362px;top:448px;font-size:26px;color:#C9A84C">&rsaquo;</div><div class="abs mono" style="left:688px;top:448px;font-size:26px;color:#C9A84C">&rsaquo;</div>'
    b += ('<div class="card" style="left:68px;top:660px;width:944px;height:112px"><div class="abs lbl" style="left:24px;top:18px">Why it matters</div>'
          '<div class="abs" style="left:24px;top:46px;width:896px;font-size:19px;line-height:27px">A draw request is the borrower&rsquo;s description of the work. The inspection and the waiver are what a lender can check it against.</div></div>')
    b += ('<div class="panel" style="top:796px;height:76px"><div class="abs" style="left:26px;top:0;height:100%;width:892px;display:flex;align-items:center;font-size:19px;line-height:26px">'
          '<b style="color:#9C7F2B;margin-right:10px">Takeaway</b> The request starts the draw. It does not decide it.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">BORROWER PORTAL</div></div>'
            '<h1>Borrowers send the draw request,<br><em>the lender checks the work.</em></h1>'
            '<div class="sub">What sits on each draw</div>'
            f'{b}<div class="foot" style="top:888px">Source: Vaulted (vaultedonline.com), &ldquo;Five things to check before you fund a construction draw&rdquo; (2026-11-20); Vaulted security page (last reviewed November 2026).</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-borrower-portal-draws": ("images/2026-12-09/1247-fb-vaulted-borrower-portal-draws.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
