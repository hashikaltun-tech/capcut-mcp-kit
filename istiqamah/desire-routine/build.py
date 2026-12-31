"""Value & trust carousel: 'Before you set your Hifdh goals for 2027, read this.'
Writes carousel.html (9 slides, 1080x1350) in the istiqamahdigital.com style. Render with render.js."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F = "../launch-carousel/fonts"
A = "../launch-carousel/assets"
N = 6

CSS = f"""
@font-face{{font-family:'Instrument Sans';src:url({F}/instrument-sans.woff2) format('woff2');font-weight:400 700}}
@font-face{{font-family:'Playfair Display';src:url({F}/PlayfairDisplay-italic-600.woff2) format('woff2');font-weight:600;font-style:italic}}
@font-face{{font-family:'Playfair Display';src:url({F}/PlayfairDisplay-italic-700.woff2) format('woff2');font-weight:700;font-style:italic}}
@font-face{{font-family:'Playfair Display';src:url({F}/PlayfairDisplay-normal-700.woff2) format('woff2');font-weight:700;font-style:normal}}
@font-face{{font-family:'Amiri';src:url({F}/Amiri-bold-arabic.woff2) format('woff2');font-weight:700}}
:root{{--espresso:#493225;--walnut:#79563D;--caramel:#B99A7C;--sand:#E9DFD3;--ivory:#FBF8F3;--ivory2:#F5EFE6;
  --ink:#2A1D15;--muted:#7C6D61;--yellow:#F7DD72;--sans:'Instrument Sans',system-ui,sans-serif;--serif:'Playfair Display',Georgia,serif}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ddd;font-family:var(--sans);color:var(--ink);-webkit-font-smoothing:antialiased}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--ivory);margin:0 auto 40px}}
.dark{{background:radial-gradient(120% 70% at 85% 0%,#6b4a35 0%,var(--espresso) 45%,#2f1f16 100%);color:var(--ivory)}}
.logo{{position:absolute;left:72px;top:60px;height:70px}}
.count{{position:absolute;right:72px;top:80px;font-size:24px;font-weight:600;color:var(--caramel);letter-spacing:.02em}}
.swipe{{position:absolute;right:72px;bottom:58px;font-size:24px;font-weight:600;color:var(--caramel);display:flex;gap:12px;align-items:center}}
.swipe svg{{width:44px;height:16px}}
.body{{position:absolute;left:72px;right:72px;top:200px;bottom:130px;display:flex;flex-direction:column}}
.label{{font-size:26px;font-weight:650;letter-spacing:.12em;text-transform:uppercase;color:var(--walnut);margin-bottom:22px}}
.dark .label{{color:var(--yellow)}}
h1,h2{{font-weight:650;letter-spacing:-.035em;line-height:1.04}}
h2{{font-size:78px}}
.pf{{font-family:var(--serif);font-style:italic;font-weight:600;letter-spacing:-.01em;color:var(--espresso)}}
.dark .pf{{color:var(--yellow);font-weight:700}}
.ul{{position:relative;z-index:0;display:inline-block}}
.ul:after{{content:"";position:absolute;left:.06em;right:.1em;bottom:.1em;height:.2em;background:var(--yellow);opacity:.9;border-radius:.2em;z-index:-1}}
mark{{color:inherit;background:linear-gradient(var(--yellow),var(--yellow)) 0 90%/100% 42% no-repeat;padding:0 .05em}}
.sub{{margin-top:30px;font-size:38px;line-height:1.35;color:var(--muted);letter-spacing:-.015em}}
.dark .sub{{color:#E9DFD3}}
.sub b{{color:var(--ink);font-weight:650}}
.vis{{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}}
.card{{background:#fff;border:1px solid var(--sand);border-radius:28px;box-shadow:0 24px 50px -34px rgb(42 29 21/.45)}}
.dcard{{background:var(--espresso);color:var(--ivory);border-radius:28px}}
.big{{font-family:var(--serif);font-weight:700;font-style:normal;line-height:1;font-variant-numeric:lining-nums}}
.ar{{font-family:'Amiri',serif;font-weight:700;unicode-bidi:isolate;direction:rtl;display:inline-block}}
.dark .ul:after{{opacity:.3}}
.float{{border-radius:24px;overflow:hidden;box-shadow:0 40px 70px -30px rgb(42 29 21/.6);border:5px solid #fff}}
.float img{{display:block;width:100%}}
.note{{font-size:24px;color:var(--muted)}}
.dark .note{{color:#D3C1AD}}
"""

ARROW = '<svg viewBox="0 0 44 16"><path d="M2 8h38M32 2l8 6-8 6" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def slide(n, inner, dark=False, swipe=True):
    logo = "logo-cream.svg" if dark else "logo-brown.svg"
    sw = f'<div class="swipe">Swipe {ARROW}</div>' if swipe else ""
    return (f'<section class="slide{" dark" if dark else ""}" id="s{n}"><img class="logo" src="{A}/{logo}">'
            f'<div class="count">{n}/{N}</div><div class="body">{inner}</div>{sw}</section>')


S = []
exec(open(os.path.join(HERE, 'slides.py'), encoding='utf-8').read())

html = (f'<!doctype html><html><head><meta charset="utf-8"><title>Hifdh routine 2027 carousel</title><style>{CSS}</style></head><body>'
        + "".join(S) + "</body></html>")
open(os.path.join(HERE, "carousel.html"), "w").write(html)
