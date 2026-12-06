#!/usr/bin/env python3
"""Graphic for Vaulted draw request hard stop. Run from repo root: python3 tools/weeks/2026-12-07-vaulted-draw-request-hard-stop.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gfx_lib import render
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
src = open(os.path.join(ROOT, "tools/weeks/2026-11-30-vaulted-open-permit-condition.py")).read()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
V = re.search(r"^V = (.*)$", src, re.M).group(1)
V = eval(V)

def gfx():
    b = '<div class="abs lbl" style="left:68px;top:284px">The draw rule</div>'
    b += ('<div class="card" style="left:68px;top:318px;width:944px;height:96px"><div class="abs" style="left:28px;top:0;height:100%;width:890px;display:block;padding-top:30px;font-size:23px;line-height:30px">'
          'Total funded, including this draw, stays <b style="color:#9C7F2B">at or below</b> the work verified in place.</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:440px">Once an inspection percent complete is recorded</div>'
    b += ('<div class="card" style="left:68px;top:474px;width:460px;height:170px"><div class="abs lbl" style="left:24px;top:20px;font-size:13px">Draw at or below verified work</div>'
          '<div class="abs mono" style="left:24px;top:56px;font-size:30px;color:#9C7F2B">Can be approved</div>'
          '<div class="abs" style="left:24px;top:108px;width:410px;font-size:17px;line-height:24px;color:#3F5470">Within the work verified in place</div></div>')
    b += ('<div class="card" style="left:552px;top:474px;width:460px;height:170px;background:rgba(201,168,76,.22)"><div class="abs lbl" style="left:24px;top:20px;font-size:13px">Draw above verified work</div>'
          '<div class="abs mono" style="left:24px;top:56px;font-size:30px;color:#0B1F3A">Not approved</div>'
          '<div class="abs" style="left:24px;top:108px;width:410px;font-size:17px;line-height:24px;color:#3F5470">No override: approve less, or record a newer inspection</div></div>')
    b += '<div class="abs lbl" style="left:68px;top:670px">Optional settings</div>'
    b += ('<div class="panel" style="top:704px;height:112px"><div class="abs mono" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px;color:#9C7F2B">Refuse until</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:660px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Set Vaulted to refuse any approval until an inspection is recorded, and to refuse the next draw while the previous one has no lien waiver.</div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">DRAW REQUESTS</div></div>'
            '<h1>A draw cannot outrun the work,<br><em>and there is no override.</em></h1>'
            '<div class="sub">Approvals checked against the verified inspection</div>'
            f'{b}<div class="foot" style="top:840px">Source: Vaulted (vaultedonline.com), &ldquo;Five things to check before you fund a construction draw&rdquo; (2026-11-20). No example amounts shown. Settings are optional.</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"vaulted-draw-request-hard-stop": ("images/2026-12-07/1247-fb-vaulted-draw-request-hard-stop.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
