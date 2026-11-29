#!/usr/bin/env python3
"""Graphic for cost-to-complete estimate basics. Run from repo root: python3 tools/weeks/2026-11-30-cost-to-complete-estimate-basics.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "mockups"))
from gfx_lib import render
from product_posts_mockup import page
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

BUDGET, SPENT, TO_FINISH = 86000, 49000, 42500   # illustrative
LEFT = BUDGET - SPENT            # 37000
GAP = TO_FINISH - LEFT           # 5500
assert (LEFT, GAP) == (37000, 5500)

def m(n): return f"${n:,}"

def gfx():
    X = 68
    S = 800 / BUDGET
    b = '<div class="abs lbl" style="left:68px;top:290px">Illustrative rehab, drawn to scale</div>'
    # bar 1: budget split
    y1 = 340
    b += f'<div class="abs steel" style="left:68px;top:{y1}px;font-size:18px">Budget {m(BUDGET)}: spent, then left to fund</div>'
    b += (f'<div class="abs" style="left:{X}px;top:{y1+30}px;width:{SPENT*S:.1f}px;height:54px;border-radius:8px 0 0 8px;background:#5B7DAE;color:#fff;'
          f'display:flex;align-items:center;padding-left:16px;font-size:20px;white-space:nowrap"><span class="mono">{m(SPENT)}</span>&nbsp;spent</div>')
    b += (f'<div class="abs" style="left:{X+SPENT*S:.1f}px;top:{y1+30}px;width:{LEFT*S:.1f}px;height:54px;border-radius:0 8px 8px 0;background:#C9A84C;color:#0B1F3A;'
          f'display:flex;align-items:center;padding-left:16px;font-size:20px;white-space:nowrap"><span class="mono">{m(LEFT)}</span>&nbsp;left</div>')
    # bar 2: cost to finish, aligned to the start of the "left" segment
    y2 = 480
    x0 = X + SPENT * S
    b += f'<div class="abs steel" style="left:68px;top:{y2}px;font-size:18px">Estimated cost to finish the work</div>'
    b += (f'<div class="abs" style="left:{x0:.1f}px;top:{y2+30}px;width:{LEFT*S:.1f}px;height:54px;border-radius:8px 0 0 8px;background:#8A9BB0;color:#0B1F3A;'
          f'display:flex;align-items:center;padding-left:16px;font-size:20px;white-space:nowrap"><span class="mono">{m(LEFT)}</span>&nbsp;covered</div>')
    b += (f'<div class="abs" style="left:{x0+LEFT*S:.1f}px;top:{y2+30}px;width:{GAP*S:.1f}px;height:54px;border-radius:0 8px 8px 0;border:2px dashed #9A7B22;border-left:none"></div>')
    b += (f'<div class="abs mono gold" style="left:{x0+LEFT*S+GAP*S+12:.1f}px;top:{y2+43}px;font-size:21px;white-space:nowrap">{m(TO_FINISH)}</div>')
    b += f'<div class="abs mono gold" style="left:{x0:.1f}px;top:{y2+94}px;width:{(LEFT+GAP)*S:.1f}px;text-align:right;font-size:19px">gap {m(GAP)}</div>'
    # card
    b += ('<div class="card" style="left:68px;top:625px;width:944px;height:118px"><div class="abs lbl" style="left:24px;top:18px">What the check compares</div>'
          '<div class="abs" style="left:24px;top:48px;width:896px;font-size:19px;line-height:27px">Money left to fund against the estimated cost of the work left. Doing it before the next draw shows a gap while the lender can still ask who covers it.</div></div>')
    b += ('<div class="panel" style="top:770px;height:84px"><div class="abs mono gold" style="left:26px;top:0;height:100%;display:flex;align-items:center;font-size:22px">'
          f'{m(TO_FINISH)} &minus; {m(LEFT)} = {m(GAP)}</div><div class="abs" style="right:26px;top:0;height:100%;width:380px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">'
          'Terms vary by lender.</div></div>')
    return page("light", "LENDER BASICS", "PRIVATE LENDING, EXPLAINED", "Cost to complete,", "checked before the next draw",
                "Remaining budget against the work still to do", b,
                "Source: NCUA, Examiner's Guide, Construction and Development Loans (last updated 2016-11-25). Illustrative figures. "
                "Arithmetic: 86,000 - 49,000 = 37,000; 42,500 - 37,000 = 5,500. Not legal or investment advice.", 900)

PAGES = {"cost-to-complete-estimate-basics": ("images/2026-12-06/1727-fb-cost-to-complete-estimate-basics.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
