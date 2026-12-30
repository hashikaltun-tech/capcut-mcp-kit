"""Value & trust carousel: 'Before you set your Hifdh goals for 2027, read this.'
Writes carousel.html (9 slides, 1080x1350) in the istiqamahdigital.com style. Render with render.js."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F = "../launch-carousel/fonts"
A = "../launch-carousel/assets"
N = 5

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
IA = '<span class="ar">إن شاء الله</span>'

# 1 · Curiosity (same spacious layout as the first version)
S.append(slide(1, """
<div class="label">2027 Hifdh goals</div>
<h1 style="font-size:88px">Want to memorize more Qur'an in 2027?</h1>
<h2 style="font-size:88px;margin-top:18px"><span class="pf" style="font-size:1.1em">Don't start with a Juz goal.</span></h2>
<div class="vis"><div class="big" style="font-size:300px;color:var(--yellow);text-shadow:0 0 60px rgb(247 221 114/.25)">2027</div></div>
""", dark=True))

# 2 · The advice, few words each
pts = ["An amount you can keep, even on busy days", "Time for revision", "Missed a day? Adjust, don't quit", "Work out what it adds up to"]
rows = "".join(f'<div style="display:flex;gap:30px;padding:34px 0;border-top:1px solid var(--sand);align-items:baseline"><div class="big" style="font-size:66px;color:var(--caramel);width:50px;flex:none">{i}</div><div style="font-size:46px;line-height:1.2;font-weight:600;letter-spacing:-.02em">{t}</div></div>' for i,t in enumerate(pts,1))
S.append(slide(2, f"""
<div class="label">Do this instead</div>
<h2 style="font-size:84px">Build your routine <span class="pf ul" style="font-size:1.12em">first.</span></h2>
<div class="vis"><div>{rows}</div></div>
<p class="note" style="font-size:26px">Always follow your teacher's guidance first.</p>
"""))

# 3 · The 15 Juz payoff
S.append(slide(3, f"""
<div class="label">What it adds up to</div>
<h2 style="font-size:76px;color:var(--ivory)">1 page a day.<br>6 days a week.</h2>
<div class="vis"><div>
  <div class="big" style="font-size:340px;color:var(--yellow);text-shadow:0 0 70px rgb(247 221 114/.3);line-height:.95">15 <span style="font-size:.4em">Juz</span></div>
  <div style="font-size:46px;font-weight:600;margin-top:18px">in a year, {IA}</div>
</div></div>
<p class="note" style="font-size:24px">Approximately, keeping that pace alongside revision.</p>
""", dark=True))

# 4 · Dashboard
S.append(slide(4, f"""
<h2 style="font-size:84px">Now imagine it all <span class="pf ul" style="font-size:1.12em">planned for you.</span></h2>
<div class="vis"><div style="background:#141110;border-radius:26px 26px 10px 10px;padding:14px 14px 20px;box-shadow:0 50px 90px -40px rgb(42 29 21/.55)"><img src="{A}/v2-dashboard.jpg" style="display:block;width:100%;border-radius:8px"></div><div style="height:24px;margin:0 -5%;background:linear-gradient(#d9d3cc,#a9a29b 60%,#8d8680);border-radius:3px 3px 20px 20px"></div></div>
"""))

# 5 · Hype and CTA
S.append(slide(5, f"""
<div class="label">Launching end of January, <span class="ar" style="letter-spacing:0;font-size:1.25em">إن شاء الله</span></div>
<h2 style="font-size:96px">Make 2027 your year of <span class="pf" style="font-size:1.1em">consistent Hifdh.</span></h2>
<div class="vis"><div>
  <div style="display:inline-flex;align-items:center;height:110px;padding:0 64px;border-radius:999px;background:var(--yellow);color:var(--espresso);font-size:46px;font-weight:650">Comment&nbsp;<span style="font-weight:700;letter-spacing:.04em">HAFIDH</span></div>
  <p class="sub" style="font-size:36px;margin-top:28px">to join the waitlist</p>
</div></div>
<p class="note" style="font-size:26px">Free waitlist. Paid membership at launch.</p>
""", dark=True, swipe=False))

html = (f'<!doctype html><html><head><meta charset="utf-8"><title>2027 Hifdh goals carousel</title><style>{CSS}</style></head><body>'
        + "".join(S) + "</body></html>")
open(os.path.join(HERE, "carousel.html"), "w").write(html)
