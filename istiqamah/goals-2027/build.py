"""Value & trust carousel: 'Before you set your Hifdh goals for 2027, read this.'
Writes carousel.html (9 slides, 1080x1350) in the istiqamahdigital.com style. Render with render.js."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F = "../launch-carousel/fonts"
A = "../launch-carousel/assets"
N = 9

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
<h1 style="font-size:96px">Before you set your Hifdh goals for 2027, <span class="pf ul" style="font-size:1.14em">read this.</span></h1>
<div class="vis"><div class="big" style="font-size:330px;color:var(--yellow);text-shadow:0 0 60px rgb(247 221 114/.25);margin-top:10px">2027</div></div>
""", dark=True))

# 2 · Half a goal
S.append(slide(2, """
<h2>"Memorize 10 Juz in 2027."</h2>
<p class="sub">It sounds like a great goal. <b>But it's only half of one.</b></p>
<div class="vis"><div class="card" style="padding:44px 50px;display:flex;align-items:center;gap:36px">
  <div class="big" style="font-size:150px;color:var(--espresso)">½</div>
  <div style="font-size:44px;line-height:1.3;font-weight:500">It tells you what to <b>add</b>.<br>It says nothing about how you'll <mark><b>keep</b></mark> it.</div>
</div></div>
"""))

# 3 · Two parts
S.append(slide(3, """
<h2>A full Hifdh goal has <span class="pf ul" style="font-size:1.12em">2 parts.</span></h2>
<div class="vis" style="gap:26px">
  <div class="card" style="padding:40px 46px"><div class="label" style="margin:0 0 10px">Part 1</div><div style="font-size:54px;font-weight:650;letter-spacing:-.025em">What you'll memorize</div><div class="sub" style="margin-top:10px;font-size:34px">Your new pages.</div></div>
  <div class="dcard" style="padding:40px 46px"><div class="label" style="margin:0 0 10px;color:var(--yellow)">Part 2</div><div style="font-size:54px;font-weight:650;letter-spacing:-.025em;line-height:1.1">How you'll keep what you have</div><div style="margin-top:10px;font-size:34px;color:#E9DFD3">Your revision.</div></div>
</div>
"""))

# 4 · Step 1: time first
chips = "".join(f'<div class="card" style="padding:34px 0;text-align:center"><div class="big" style="font-size:80px">{m}</div><div style="font-size:26px;color:var(--muted);margin-top:6px">minutes</div></div>' for m in (15, 30, 45, 60, 90, 120))
S.append(slide(4, f"""
<div class="label">Step 1</div>
<h2>Start with your <span class="pf ul" style="font-size:1.12em">time,</span> not the number.</h2>
<p class="sub">How many minutes can you give on a <b>normal</b> day? Not your best day. Build the goal from that.</p>
<div class="vis"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px">{chips}</div></div>
"""))

# 5 · Step 2: daily amount
S.append(slide(5, """
<div class="label">Step 2</div>
<h2>Turn it into a <span class="pf ul" style="font-size:1.12em">daily amount.</span></h2>
<p class="sub">A small amount you keep up adds up fast.</p>
<div class="vis" style="gap:20px">
  <div class="card" style="padding:32px 44px;display:flex;align-items:center;justify-content:space-between"><div style="font-size:42px;font-weight:650">½ page a day</div><div style="text-align:right"><div class="big" style="font-size:88px">156</div><div style="font-size:28px;color:var(--muted)">pages a year · about 7 Juz</div></div></div>
  <div class="dcard" style="padding:32px 44px;display:flex;align-items:center;justify-content:space-between"><div style="font-size:42px;font-weight:650">1 page a day</div><div style="text-align:right"><div class="big" style="font-size:88px;color:var(--yellow)">312</div><div style="font-size:28px;color:#E9DFD3">pages a year · about 15 Juz</div></div></div>
  <div class="note" style="margin-top:4px">6 days a week, 52 weeks. A Juz is about 20 pages in a 604-page Mushaf.</div>
</div>
"""))

# 6 · Step 3: revision grows
bars = "".join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:12px"><div style="width:100%;height:{h}px;border-radius:14px;background:{c}"></div><div style="font-size:24px;color:var(--muted)">{l}</div></div>'
               for h, c, l in ((70, "var(--sand)", "Jan"), (130, "var(--caramel)", "Apr"), (200, "var(--walnut)", "Aug"), (280, "var(--espresso)", "Dec")))
S.append(slide(6, f"""
<div class="label">Step 3</div>
<h2>Plan for your revision <span class="pf ul" style="font-size:1.12em">growing.</span></h2>
<p class="sub">Every page you add is a page you'll revise. <b>The more you memorize, the more time revision takes.</b> Leave room for it.</p>
<div class="vis"><div class="card" style="padding:40px 46px"><div style="font-size:28px;font-weight:600;margin-bottom:26px">Your revision through the year</div><div style="display:flex;align-items:flex-end;gap:24px;height:400px">{bars}</div></div></div>
"""))

# 7 · Step 4: real life
S.append(slide(7, """
<div class="label">Step 4</div>
<h2>Leave room for <span class="pf ul" style="font-size:1.12em">real life.</span></h2>
<div class="vis" style="gap:22px">
  <div class="card" style="padding:40px 46px;font-size:42px;line-height:1.3"><b>Plan 6 days a week, not 7.</b><br><span style="color:var(--muted)">Keep one day for rest or catching up.</span></div>
  <div class="card" style="padding:40px 46px;font-size:42px;line-height:1.3"><b>Missed a day?</b> Continue where you stopped.<br><span style="color:var(--muted)">Don't double up the next day.</span></div>
  <div class="note" style="font-size:28px;margin-top:6px">If you study with a teacher, follow their amounts first.</div>
</div>
"""))

# 8 · Bridge (the 20%)
S.append(slide(8, f"""
<h2 style="font-size:72px">This is exactly what <span class="pf ul" style="font-size:1.12em">Your Hifdh System</span> works out for you.</h2>
<p class="sub" style="font-size:34px">Your time, your Hifdh, your revision cycle. Then an estimate of when you could finish, <b>إن شاء الله.</b></p>
<div class="vis" style="position:relative">
  <div class="float" style="width:640px;transform:rotate(-2deg)"><img src="{A}/v2-onb-cycle.jpg"></div>
  <div class="float" style="width:660px;align-self:flex-end;margin-top:-30px;transform:rotate(2deg)"><img src="{A}/v2-onb-reveal.jpg"></div>
</div>
<div class="note">Illustrative example. Estimates, never promises.</div>
""").replace("<b>إن شاء الله.</b>", '<span class="ar" style="color:var(--ink)">إن شاء الله</span>.'))

# 9 · CTA
S.append(slide(9, """
<div class="label">Your Hifdh System</div>
<h2 style="font-size:92px">Set your 2027 goals with a plan that <span class="pf" style="font-size:1.12em">keeps up.</span></h2>
<p class="sub">Coming end of January, <span class="ar" style="color:var(--yellow)">إن شاء الله</span>.</p>
<div class="vis"><div>
  <div style="display:inline-flex;align-items:center;height:104px;padding:0 60px;border-radius:999px;background:var(--yellow);color:var(--espresso);font-size:42px;font-weight:650">Comment&nbsp;<span style="font-weight:700;letter-spacing:.04em">HAFIDH</span></div>
  <p class="sub" style="font-size:34px;margin-top:26px">to join the waitlist and hear first when membership opens.</p>
  <p class="note" style="margin-top:22px;font-size:28px">Free waitlist. Paid membership at launch.</p>
</div></div>
<p class="note" style="font-size:28px">Save this before you set your goals.</p>
""", dark=True, swipe=False))

html = (f'<!doctype html><html><head><meta charset="utf-8"><title>2027 Hifdh goals carousel</title><style>{CSS}</style></head><body>'
        + "".join(S) + "</body></html>")
open(os.path.join(HERE, "carousel.html"), "w").write(html)
