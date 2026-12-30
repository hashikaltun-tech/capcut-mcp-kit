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

# 1 · Curiosity
S.append(slide(1, """
<h1 style="font-size:84px">Want to memorize more Qur'an in 2027?</h1>
<h2 style="font-size:84px;margin-top:30px"><span class="pf" style="font-size:1.1em">Don't start by setting a Juz goal.</span></h2>
<div class="vis"><div class="big" style="font-size:260px;color:var(--yellow);opacity:.9;text-shadow:0 0 60px rgb(247 221 114/.25)">2027</div></div>
<p class="sub" style="font-size:36px;margin-top:0">Here's what to do instead.</p>
""", dark=True))

# 2 · Educational payoff
pts = [
  "Choose an amount you can maintain, even on busy days.",
  "Make time for revision, not just new memorization.",
  "If you miss a day, adjust your plan instead of giving up.",
  "Calculate what your daily efforts could add up to over a year.",
]
rows = "".join(f'<div style="display:flex;gap:26px;padding:30px 0;border-top:1px solid var(--sand);align-items:baseline"><div class="big" style="font-size:60px;color:var(--caramel);width:46px;flex:none">{i}</div><div style="font-size:40px;line-height:1.3;font-weight:500">{t}</div></div>' for i,t in enumerate(pts,1))
S.append(slide(2, f"""
<h2 style="font-size:74px">Build your routine before setting your <span class="pf ul" style="font-size:1.12em">goal.</span></h2>
<div class="vis"><div>{rows}</div></div>
<p class="note" style="font-size:28px">Always prioritize your teacher's guidance.</p>
"""))

# 3 · The WOW payoff
S.append(slide(3, f"""
<div style="display:flex;gap:22px">
  <div class="card" style="flex:1;padding:34px 36px;background:rgb(251 248 243/.08);border-color:rgb(251 248 243/.18);box-shadow:none"><div class="big" style="font-size:96px;color:var(--ivory)">1</div><div style="font-size:34px;color:#E9DFD3;margin-top:8px">page a day</div></div>
  <div class="card" style="flex:1;padding:34px 36px;background:rgb(251 248 243/.08);border-color:rgb(251 248 243/.18);box-shadow:none"><div class="big" style="font-size:96px;color:var(--ivory)">6</div><div style="font-size:34px;color:#E9DFD3;margin-top:8px">days a week</div></div>
</div>
<div class="vis"><div>
  <div style="font-size:40px;color:#E9DFD3;font-weight:500">Approximately</div>
  <div class="big" style="font-size:330px;color:var(--yellow);text-shadow:0 0 70px rgb(247 221 114/.3);line-height:.95">15 <span style="font-size:.42em">Juz</span></div>
  <div style="font-size:42px;font-weight:600;margin-top:16px">in one year, {IA}</div>
</div></div>
<p class="sub" style="font-size:36px;margin-top:0;color:var(--ivory)">Small daily efforts can lead to incredible progress.</p>
<p class="note" style="font-size:24px;margin-top:14px">Assuming you maintain that pace throughout the year alongside revision.</p>
""", dark=True))

# 4 · Product reveal
S.append(slide(4, f"""
<h2 style="font-size:70px">Now imagine having all of this <span class="pf ul" style="font-size:1.12em">planned for you.</span></h2>
<p class="sub" style="font-size:34px">That's why we're building an intelligent Hifdh system that personalizes your memorization, revision and daily routine around your life. Making consistency easier, <span class="ar" style="color:var(--ink)">إن شاء الله</span>.</p>
<div class="vis"><div style="background:#141110;border-radius:26px 26px 10px 10px;padding:14px 14px 20px;box-shadow:0 50px 90px -40px rgb(42 29 21/.55)"><img src="{A}/v2-dashboard.jpg" style="display:block;width:100%;border-radius:8px"></div><div style="height:24px;margin:0 -5%;background:linear-gradient(#d9d3cc,#a9a29b 60%,#8d8680);border-radius:3px 3px 20px 20px"></div></div>
<p style="font-size:30px;font-weight:650;letter-spacing:-.015em">Your 2027 Hifdh journey starts here. <span style="background:var(--yellow);border-radius:999px;padding:6px 18px;margin-left:8px">Comment HAFIDH</span></p>
"""))

# 5 · Excitement and CTA
S.append(slide(5, f"""
<h2 style="font-size:92px">Make 2027 your year of <span class="pf" style="font-size:1.1em">consistent Hifdh.</span></h2>
<p class="sub" style="font-size:38px">So many of you are already waiting for our system, Alhamdulillah.</p>
<p class="sub" style="font-size:38px;margin-top:14px;color:var(--ivory);font-weight:600">Launching at the end of January, <span class="ar" style="color:var(--yellow)">إن شاء الله</span>.</p>
<div class="vis"><div>
  <div style="display:inline-flex;align-items:center;height:104px;padding:0 60px;border-radius:999px;background:var(--yellow);color:var(--espresso);font-size:42px;font-weight:650">Comment&nbsp;<span style="font-weight:700;letter-spacing:.04em">HAFIDH</span></div>
  <p class="sub" style="font-size:34px;margin-top:26px">to join the waitlist and be notified when membership opens.</p>
</div></div>
<p class="note" style="font-size:28px">Free waitlist. Paid membership at launch.</p>
""", dark=True, swipe=False))

html = (f'<!doctype html><html><head><meta charset="utf-8"><title>2027 Hifdh goals carousel</title><style>{CSS}</style></head><body>'
        + "".join(S) + "</body></html>")
open(os.path.join(HERE, "carousel.html"), "w").write(html)
