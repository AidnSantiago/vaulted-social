#!/usr/bin/env python3
"""Graphic for loan-file-notes-vs-documents. Run from repo root: python3 tools/weeks/2026-11-30-loan-file-notes-vs-documents.py"""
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
.url{position:absolute;right:68px;bottom:52px;font-size:19px;font-weight:700;color:#3F5470;letter-spacing:.04em}
.chip{position:absolute;width:124px;height:62px;border-radius:8px;background:#F6F3EA;border:1px solid rgba(11,31,58,.16);display:flex;align-items:center;justify-content:center;text-align:center;font-size:14px;line-height:17px;padding:0 6px}
.note{position:absolute;left:20px;width:340px;height:78px;border-radius:10px;background:#F6F3EA;border-left:5px solid #C9A84C}
.nt{position:absolute;left:16px;top:10px;font-size:13px;font-weight:700;letter-spacing:.14em;color:#9C7F2B}
.nb{position:absolute;left:16px;top:30px;width:310px;font-size:16px;line-height:21px}
.pill{position:absolute;right:20px;top:16px;padding:5px 12px;border-radius:999px;background:#0B1F3A;color:#F0EDE4;font-size:13px;font-weight:700;letter-spacing:.16em}
"""
V = '<svg width="22" height="27.5" viewBox="0 0 24 30"><polygon points="0,0 12,30 24,0 18.2,0 12,17.4 5.8,0" fill="#C9A84C"/></svg>'

def gfx():
    docs = ["Promissory note", "Security instrument", "Guaranty", "Entity certificate", "Title policy", "Insurance declarations",
            "Tax bill", "Payment history", "Appraisal", "Closing statement", "Loan agreement", "Draw schedule"]
    b = ('<div class="card" style="left:68px;top:290px;width:560px;height:330px">'
         '<div class="abs lbl" style="left:24px;top:20px">Documents</div>'
         '<div class="abs mono" style="right:24px;top:14px;font-size:30px;color:#9C7F2B">12</div>')
    for i, d in enumerate(docs):
        b += f'<div class="chip" style="left:{24 + (i % 4) * 128}px;top:{62 + (i // 4) * 72}px">{d}</div>'
    b += '<div class="abs" style="left:24px;top:292px;font-size:14.5px;color:#5A6B82">Illustrative file of 12 documents.</div></div>'
    notes = [("CALL", "Borrower called about a late payment."), ("PROMISE", "Borrower will send a new policy."), ("CONCERN", "Ask about the contractor next call.")]
    b += ('<div class="card" style="left:652px;top:290px;width:360px;height:330px"></div>'
          '<div class="abs lbl" style="left:676px;top:310px">Notes</div><div class="abs pill" style="left:866px;top:304px;right:auto;padding:5px 12px;border-radius:999px;background:#0B1F3A;color:#F0EDE4;font-size:13px;font-weight:700;letter-spacing:.16em">TEAM ONLY</div>')
    for i, (t, d) in enumerate(notes):
        b += (f'<div class="note" style="left:672px;top:{350 + i * 84}px;width:320px"><div class="nt">{t}</div><div class="nb" style="width:290px">{d}</div></div>')
    b += '<div class="abs" style="left:676px;top:596px;font-size:14px;color:#5A6B82;display:none">x</div>'
    b += ('<div class="panel" style="top:660px;height:120px"><div class="abs mono" style="left:26px;top:0;height:100%;width:330px;display:flex;align-items:center;font-size:22px;line-height:30px;color:#9C7F2B">Documents and context, side by side</div>'
          '<div class="abs" style="right:26px;top:0;height:100%;width:540px;display:flex;align-items:center;font-size:18px;line-height:25px;color:#3F5470">Team-only notes on each loan. A boundary test proves that no borrower or investor code reads them.</div></div>')
    foot = ("Sources: New Hampshire Banking Department (banking.nh.gov), page undated, accessed 2026-11-29; Fannie Mae Selling Guide A2-4.1-01 (2024-09-04). "
            "Product text: Vaulted (vaultedonline.com) product backlog, 2026-11-08. File of 12 documents and note text illustrative. Requirements vary by lender and state.")
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            '<div class="hdr"><div class="tag">INSIDE VAULTED</div><div class="eyebrow">THE LOAN FILE</div></div>'
            '<h1>Documents show what was signed,<br><em>notes show what was said</em></h1>'
            '<div class="sub">A file of 12 documents can still leave out the context</div>'
            f'{b}<div class="foot" style="top:820px">{foot}</div>'
            f'<div class="logo">{V}<span>Vaulted</span></div><div class="url">vaultedonline.com</div></body></html>')

PAGES = {"loan-file-notes-vs-documents": ("images/2026-12-02/1727-fb-loan-file-notes-vs-documents.png", gfx)}
if __name__ == "__main__":
    render([PAGES[k] for k in (sys.argv[1:] or list(PAGES))], ROOT)
