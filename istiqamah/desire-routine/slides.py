# Friday desire carousel: "Imagine this being your Hifdh routine in 2027."
# All dark, cinematic, few words, large real app screenshots. Executed by build.py.
IA = '<span class="ar">إن شاء الله</span>'


def laptop(img, width=940):
    return (f'<div style="width:{width}px;align-self:center"><div style="background:#0f0c0a;border-radius:28px 28px 10px 10px;'
            f'padding:15px 15px 22px;box-shadow:0 60px 110px -40px rgb(0 0 0/.75),0 0 0 1.5px #3a3330 inset">'
            f'<img src="{A}/{img}" style="display:block;width:100%;border-radius:8px"></div>'
            f'<div style="height:24px;margin:0 -5%;background:linear-gradient(#d9d3cc,#a9a29b 60%,#8d8680);border-radius:3px 3px 20px 20px"></div></div>')


def panel(img, width=960):
    return (f'<div style="width:{width}px;align-self:center;border-radius:28px;overflow:hidden;'
            f'box-shadow:0 60px 110px -40px rgb(0 0 0/.75),0 0 0 1.5px rgb(251 248 243/.12)"><img src="{A}/{img}" style="display:block;width:100%"></div>')


def text_slide(n, head, sub, visual, swipe=True):
    return slide(n, f"""
<h2 style="font-size:70px;color:var(--ivory)">{head}</h2>
{f'<p class="sub" style="font-size:36px;margin-top:22px">{sub}</p>' if sub else ''}
<div class="vis">{visual}</div>
""", dark=True, swipe=swipe)


# 1 · Desired outcome
S.append(text_slide(1,
    'Imagine this being your Hifdh routine in <span class="pf" style="font-size:1.1em">2027…</span>',
    'Your entire journey to becoming a Hafidh, already planned for you.',
    laptop("v2-dashboard.jpg", 880)))

# 2 · Clarity
S.append(text_slide(2,
    'You wake up knowing exactly what to <span class="pf" style="font-size:1.1em">memorize and revise.</span>',
    'No more figuring out your daily Hifdh routine.',
    laptop("v3-today-dashboard.jpg", 880)))

# 3 · Focus
S.append(text_slide(3,
    'You sit down with your Qur\'an and focus on <span class="pf" style="font-size:1.1em">one task at a time.</span>',
    '',
    laptop("v5-focus-full.jpg", 880)))

# 4 · Peace of mind
S.append(text_slide(4,
    'Your revision cycles are <span class="pf" style="font-size:1.1em">already organized.</span>',
    "Helping you keep what you've worked so hard to memorize.",
    panel("v5-revision-zoom.jpg", 900)))

# 5 · Progress
S.append(text_slide(5,
    f'Every completed day brings you closer to <span class="pf" style="font-size:1.1em">all 30 Juz,</span> {IA}',
    '',
    panel("v2-goals.jpg", 936)))

# 6 · Desire and CTA (ivory, mostly upright type, one italic accent)
S.append(slide(6, """
<div class="label">Launching end of January, <span class="ar" style="letter-spacing:0;font-size:1.25em">إن شاء الله</span></div>
<h2 style="font-size:84px">Not just a Hifdh app.</h2>
<h2 style="font-size:84px;margin-top:20px;color:var(--espresso)">Your whole personalized path to becoming a <span class="pf ul" style="font-size:1.12em">Hafidh.</span></h2>
<div class="vis"><div>
  <div style="display:inline-flex;align-items:center;height:110px;padding:0 64px;border-radius:999px;background:var(--yellow);color:var(--espresso);font-size:46px;font-weight:650">Comment&nbsp;<span style="font-weight:700;letter-spacing:.04em">HAFIDH</span></div>
  <p class="sub" style="font-size:34px;margin-top:26px">to join the waitlist and be notified when membership opens.</p>
</div></div>
<p class="note" style="font-size:26px">Free waitlist · Paid membership at launch</p>
""", swipe=False))
