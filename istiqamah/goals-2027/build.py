"""Value & trust carousel: 'Before you set your Hifdh goals for 2027, read this.'
Writes carousel.html (9 slides, 1080x1350) in the istiqamahdigital.com style. Render with render.js."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F = "../launch-carousel/fonts"
A = "../launch-carousel/assets"
N = 4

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

# 1 · Hook
S.append(slide(1, """
<div class="label">2027 Hifdh goals</div>
<h1 style="font-size:94px">Before you set your Hifdh goal for <span class="pf ul" style="font-size:1.14em">2027.</span></h1>
<p class="sub" style="font-size:42px;margin-top:40px">We always plan how much we want to memorize, but we forget to plan how we'll actually <b style="color:var(--yellow)">keep it.</b></p>
<div class="vis"><div class="big" style="font-size:300px;color:var(--yellow);text-shadow:0 0 60px rgb(247 221 114/.25)">2027</div></div>
""", dark=True))

# 2 · All the value on one slide
pts = [
  ("Go by a normal day", "not your best day. How much time do you actually have?"),
  ("Make it a daily amount", "even 1 page a day, 6 days a week, is about 15 Juz in a year."),
  ("Leave time for revision", "because the more you memorize, the more you have to revise."),
  ("Plan 6 days, not 7", "and if you miss a day, just carry on from where you stopped."),
]
rows = "".join(f'<div style="display:flex;gap:26px;padding:30px 0;border-top:1px solid var(--sand)"><div class="big" style="font-size:60px;color:var(--caramel);width:46px;flex:none">{i}</div><div style="font-size:38px;line-height:1.3"><b style="font-weight:650">{t}</b>, <span style="color:var(--muted)">{d}</span></div></div>' for i,(t,d) in enumerate(pts,1))
S.append(slide(2, f"""
<h2 style="font-size:70px">Do this before you write it <span class="pf ul" style="font-size:1.12em">down.</span></h2>
<div class="vis"><div>{rows}</div></div>
<p class="note" style="font-size:28px">If you have a teacher, follow their amounts first.</p>
"""))

# 3 · The dashboard
S.append(slide(3, f"""
<h2 style="font-size:70px">That's why I made <span class="pf ul" style="font-size:1.12em">Your Hifdh System.</span></h2>
<p class="sub" style="font-size:36px">It works out your memorization and revision for you every day, and shows how close you are to becoming a Hafidh, <span class="ar" style="color:var(--ink)">إن شاء الله</span>.</p>
<div class="vis"><div style="background:#141110;border-radius:26px 26px 10px 10px;padding:14px 14px 20px;box-shadow:0 50px 90px -40px rgb(42 29 21/.55)"><img src="{A}/v2-dashboard.jpg" style="display:block;width:100%;border-radius:8px"></div><div style="height:24px;margin:0 -5%;background:linear-gradient(#d9d3cc,#a9a29b 60%,#8d8680);border-radius:3px 3px 20px 20px"></div></div>
"""))

# 4 · CTA
S.append(slide(4, """
<div class="label">Your Hifdh System</div>
<h2 style="font-size:88px">It's coming end of January, <span class="ar" style="color:var(--yellow);font-size:.9em">إن شاء الله</span>.</h2>
<div class="vis"><div>
  <div style="display:inline-flex;align-items:center;height:104px;padding:0 60px;border-radius:999px;background:var(--yellow);color:var(--espresso);font-size:42px;font-weight:650">Comment&nbsp;<span style="font-weight:700;letter-spacing:.04em">HAFIDH</span></div>
  <p class="sub" style="font-size:36px;margin-top:28px">and I'll add you to the waitlist so you hear first when membership opens.</p>
  <p class="note" style="margin-top:22px;font-size:28px">Free waitlist. Paid membership at launch.</p>
</div></div>
<p class="note" style="font-size:28px">Save this for when you write your goal.</p>
""", dark=True, swipe=False))

html = (f'<!doctype html><html><head><meta charset="utf-8"><title>2027 Hifdh goals carousel</title><style>{CSS}</style></head><body>'
        + "".join(S) + "</body></html>")
open(os.path.join(HERE, "carousel.html"), "w").write(html)
