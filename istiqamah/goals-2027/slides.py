# Slide content for the Week 1 value & trust carousel. Executed by build.py (uses slide(), A, S from there).
IA = '<span class="ar">إن شاء الله</span>'
ARR = '<svg viewBox="0 0 44 16" style="width:56px;height:20px"><path d="M2 8h38M32 2l8 6-8 6" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# 1 · Hook (dark)
S.append(slide(1, f"""
<div class="label">2027 Hifdh goals</div>
<p style="font-size:52px;font-weight:600;letter-spacing:-.025em;line-height:1.15;color:#E9DFD3">Before you set your Hifdh goal for 2027…</p>
<div class="vis"><h1 style="font-size:100px;line-height:1.05">There's something more important than <span class="pf" style="font-size:1.08em">how many Juz</span> you want to memorize.</h1></div>
<div style="display:flex;align-items:center;gap:20px;font-size:38px;font-weight:600;color:var(--yellow)">Here's what to focus on instead {ARR}</div>
""", dark=True))

# 2 · Practical value (ivory)
pts = [
    ("Choose a daily amount you can maintain,", "even on busy days."),
    ("Include revision in your available time.", "Your revision load grows as you memorize more."),
    ("Missed a day?", "Continue from where you stopped."),
    ("Calculate your yearly goal", "based on a sustainable daily routine."),
]
rows = "".join(
    f'<div style="display:flex;gap:30px;padding:26px 0;border-top:1px solid var(--sand);align-items:baseline">'
    f'<div class="big" style="font-size:64px;color:var(--caramel);width:48px;flex:none">{i}</div>'
    f'<div style="font-size:39px;line-height:1.28"><b style="font-weight:650">{a}</b> <span style="color:var(--muted)">{b}</span></div></div>'
    for i, (a, b) in enumerate(pts, 1))
S.append(slide(2, f"""
<div class="label">Focus on this instead</div>
<h2 style="font-size:80px">Build your routine before setting your <span class="pf ul" style="font-size:1.12em">goal.</span></h2>
<div class="vis" style="margin-top:30px"><div>{rows}</div></div>
<p class="note" style="font-size:27px">Always prioritize your teacher's guidance.</p>
"""))

# 3 · WOW moment (dark)
# 6 days x 52 weeks = 312 days. 604-page Madani Mushaf / 30 Juz = ~20.13 pages per Juz.
# 1/4 page: 78 pages = 3.9 Juz (~4) · 1/2 page: 156 pages = 7.75 Juz (~8) · 1 page: 312 pages = 15.5 Juz
data = [("¼ page a day", "4", 3.9), ("½ page a day", "8", 7.75), ("1 page a day", "15.5", 15.5)]
bars = "".join(
    '<div style="padding:28px 0;border-top:1px solid rgb(251 248 243/.15)">'
    '<div style="display:flex;justify-content:space-between;align-items:baseline">'
    f'<div style="font-size:40px;font-weight:600">{l}</div>'
    '<div><span style="font-size:30px;color:#D3C1AD;margin-right:10px">≈</span>'
    f'<span class="big" style="font-size:104px;color:var(--yellow);text-shadow:0 0 40px rgb(247 221 114/.25)">{n}</span>'
    '<span style="font-size:34px;font-weight:600;margin-left:10px">Juz</span></div></div>'
    '<div style="height:22px;border-radius:11px;background:rgb(251 248 243/.12);margin-top:16px">'
    f'<div style="height:100%;width:{v / 15.5 * 100:.1f}%;border-radius:11px;background:var(--yellow)"></div></div></div>'
    for l, n, v in data)
S.append(slide(3, f"""
<h2 style="font-size:80px">Small daily efforts.<br><span class="pf" style="font-size:1.1em">Big yearly progress.</span></h2>
<div class="vis"><div>{bars}</div></div>
<p style="font-size:40px;font-weight:600;margin-bottom:22px">In one year, {IA}</p>
<p class="note" style="font-size:23px;line-height:1.35">Approximate Juz equivalents, 604-page Madani Mushaf, memorizing 6 days a week for 52 weeks while maintaining revision.</p>
""", dark=True))

# 4 · Intelligent system reveal (ivory) — real dashboard: Your Road to Hafidh + Today's Hifdh
S.append(slide(4, f"""
<h2 style="font-size:72px">What if an app could calculate all of this <span class="pf ul" style="font-size:1.12em">for you?</span></h2>
<p class="sub" style="font-size:33px;margin-top:24px">Based on what you've memorized, your time and your goals, our intelligent Hifdh system builds your personalized routine. <b>So you can focus on staying consistent.</b></p>
<div class="vis"><div style="width:860px;align-self:center"><div style="background:#141110;border-radius:26px 26px 10px 10px;padding:14px 14px 20px;box-shadow:0 50px 90px -40px rgb(42 29 21/.55)"><img src="{A}/v4-road-today.jpg" style="display:block;width:100%;border-radius:8px"></div><div style="height:22px;margin:0 -5%;background:linear-gradient(#d9d3cc,#a9a29b 60%,#8d8680);border-radius:3px 3px 20px 20px"></div></div></div>
"""))

# 5 · Desire and conversion (dark)
S.append(slide(5, """
<div class="label">Launching end of January, <span class="ar" style="letter-spacing:0;font-size:1.25em">إن شاء الله</span></div>
<h2 style="font-size:86px">Make 2027 the year you finally stay <span class="pf" style="font-size:1.1em">consistent</span> with your Hifdh.</h2>
<p class="sub" style="font-size:38px">Your entire journey to becoming a Hafidh, personalized around your life.</p>
<div class="vis"><div>
  <div style="display:inline-flex;align-items:center;height:110px;padding:0 64px;border-radius:999px;background:var(--yellow);color:var(--espresso);font-size:46px;font-weight:650">Comment&nbsp;<span style="font-weight:700;letter-spacing:.04em">HAFIDH</span></div>
  <p class="sub" style="font-size:34px;margin-top:26px">to join the waitlist and be notified when membership opens.</p>
</div></div>
<p class="note" style="font-size:26px">Free waitlist · Paid membership at launch</p>
""", dark=True, swipe=False))
