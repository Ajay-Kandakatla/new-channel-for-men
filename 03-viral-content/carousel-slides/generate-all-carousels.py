#!/usr/bin/env python3
"""
Carousel Slide Generator — Men's Channel
Generates styled HTML carousel files for every post.
Each HTML file = one complete post (4-6 slides).
Screenshot each HTML in a 1080x1080 browser window to get Instagram-ready images.
"""

import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Inter:wght@300;400;500;600&display=swap');

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  width: 1080px;
  background: #0a0a0a;
  font-family: 'Inter', sans-serif;
  color: #f5f0e8;
}

.slide {
  width: 1080px;
  height: 1080px;
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 80px;
  overflow: hidden;
}

.slide-warm  { background: linear-gradient(145deg, #0d0d0d 0%, #1a1205 50%, #0d0d0d 100%); }
.slide-cool  { background: linear-gradient(145deg, #0a0a12 0%, #05080f 100%); }
.slide-deep  { background: linear-gradient(145deg, #0d0a0a 0%, #180c05 100%); }
.slide-green { background: linear-gradient(145deg, #080d0a 0%, #041009 100%); }
.slide-cta   { background: linear-gradient(145deg, #0a0d12 0%, #050a1a 100%); }

.slide::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background:
    radial-gradient(ellipse at 15% 15%, rgba(212,175,55,0.07) 0%, transparent 55%),
    radial-gradient(ellipse at 85% 85%, rgba(212,175,55,0.05) 0%, transparent 55%);
  pointer-events: none;
}

.corner-accent {
  position: absolute;
  width: 100px;
  height: 2px;
  background: linear-gradient(90deg, rgba(212,175,55,0.7), transparent);
}
.corner-accent.tl { top: 60px; left: 60px; }
.corner-accent.tl::after {
  content: ''; position: absolute; top: 0; left: 0;
  width: 2px; height: 100px;
  background: linear-gradient(180deg, rgba(212,175,55,0.7), transparent);
}
.corner-accent.br { bottom: 60px; right: 60px; transform: rotate(180deg); }
.corner-accent.br::after {
  content: ''; position: absolute; top: 0; left: 0;
  width: 2px; height: 100px;
  background: linear-gradient(180deg, rgba(212,175,55,0.7), transparent);
}

.slide-num {
  position: absolute; top: 58px; right: 70px;
  font-size: 12px; font-weight: 500;
  color: rgba(212,175,55,0.45);
  letter-spacing: 3px; text-transform: uppercase;
}

.channel-tag {
  position: absolute; bottom: 52px; right: 70px;
  font-size: 13px; color: rgba(245,240,232,0.2);
  letter-spacing: 2px;
}

.swipe-hint {
  position: absolute; bottom: 52px; left: 70px;
  font-size: 11px; color: rgba(245,240,232,0.15);
  letter-spacing: 3px; text-transform: uppercase;
}

.content {
  width: 100%; max-width: 880px;
  text-align: center; z-index: 1;
}

.series-label {
  font-size: 11px; font-weight: 700;
  color: rgba(212,175,55,0.65);
  letter-spacing: 5px; text-transform: uppercase;
  margin-bottom: 45px;
}

.hook {
  font-family: 'Playfair Display', serif;
  font-size: 54px; font-weight: 700; line-height: 1.25;
  color: #f5f0e8; margin-bottom: 45px;
}

.hook .gold { color: #d4af37; }

.body {
  font-size: 29px; font-weight: 300;
  line-height: 1.75; color: rgba(245,240,232,0.78);
}

.body strong { color: #f5f0e8; font-weight: 500; }

.divider {
  width: 55px; height: 2px;
  background: linear-gradient(90deg, transparent, rgba(212,175,55,0.75), transparent);
  margin: 38px auto;
}

.italic-line {
  font-family: 'Playfair Display', serif;
  font-size: 36px; font-style: italic;
  color: rgba(212,175,55,0.88); line-height: 1.45;
}

.cta-main {
  font-family: 'Playfair Display', serif;
  font-size: 46px; font-weight: 700; line-height: 1.35;
  color: #f5f0e8;
}

.cta-sub {
  font-size: 21px; font-weight: 400;
  color: rgba(245,240,232,0.4); letter-spacing: 1px;
  margin-top: 18px;
}

.cta-action {
  font-size: 18px; font-weight: 500;
  color: rgba(212,175,55,0.75);
  letter-spacing: 2px; margin-top: 28px;
}

.slide-separator { height: 8px; background: #1a1a1a; width: 100%; }
"""

def html(title, slides, channel="@mensrise.in"):
    slide_html = '\n<div class="slide-separator"></div>\n'.join(slides)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
{slide_html}
</body>
</html>"""

def slide(bg, num, total, content_html, channel="@mensrise.in", swipe=True):
    swipe_tag = f'<div class="swipe-hint">↓ Swipe</div>' if swipe else ''
    return f"""<div class="slide {bg}">
  <div class="corner-accent tl"></div>
  <div class="corner-accent br"></div>
  <div class="slide-num">{num:02d} / {total:02d}</div>
  <div class="channel-tag">{channel}</div>
  {swipe_tag}
  <div class="content">
    {content_html}
  </div>
</div>"""


# ─────────────────────────────────────────────────────────────
# POST DEFINITIONS
# ─────────────────────────────────────────────────────────────

POSTS = [

  # ── SERIES A: THE BURDEN ─────────────────────────────────

  ("A-02_midnight-calculator", "Post A-02 | The Midnight Calculator", [
    slide("slide-warm", 1, 4, """
      <div class="series-label">The Burden · 2 of 10</div>
      <div class="hook">2 AM.<br>Can't sleep.<br>Mental calculator <span class="gold">still running.</span></div>
      <div class="divider"></div>
      <div class="body">Rent. EMI. Parents' medicines.<br>Sister's fees.<br>His own dreams?<br><strong>Somewhere at the bottom.</strong></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">This is the Indian man's 2 AM.<br><br>Not insomnia.<br><strong>Math.</strong><br><br>Counting what he has.<br>Counting what he owes.<br>Counting what he's given up.</div>
    """),
    slide("slide-deep", 3, 4, """
      <div class="body">Nobody sees this calculation.<br>Nobody knows it runs every night.<br><br>But the man running it never stops.<br>Because stopping means<br><strong>something breaks.</strong></div>
      <div class="divider"></div>
      <div class="italic-line">And he won't let<br>something break.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">You are seen,<br><span style="color:#d4af37">brother.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Save this · Share it</div>
      <div class="cta-action">↓ Tag someone who lives this 2 AM</div>
    """, swipe=False),
  ]),

  ("A-03_first-in-family", "Post A-03 | First in the Family", [
    slide("slide-deep", 1, 4, """
      <div class="series-label">The Burden · 3 of 10</div>
      <div class="hook">You're the first in your family<br>to go this far.<br><br><span class="gold">Nobody warned you<br>how lonely that would be.</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">First to get the degree.<br>First to move to the city.<br>First to navigate a world<br><strong>your parents couldn't explain to you.</strong><br><br>And you figured it out alone.</div>
    """),
    slide("slide-warm", 3, 4, """
      <div class="body">No template. No map.<br>No one who'd been there.<br><br>Just you —<br>carrying the hopes of everyone behind you<br>and the fear that<br><strong>you might let them down.</strong></div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">If this is you —<br>you are <span style="color:#d4af37">extraordinary.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Save this · Share it</div>
      <div class="cta-action">↓ Tag a first-generation brother</div>
    """, swipe=False),
  ]),

  ("A-05_strong-enough-to-cry", "Post A-05 | Strong Enough to Cry", [
    slide("slide-cool", 1, 4, """
      <div class="series-label">The Burden · 5 of 10</div>
      <div class="hook">The men who never cry<br>are not the strongest<br>men in the room.<br><br><span class="gold">They're the ones who cry<br>alone in the car.</span></div>
    """, swipe=True),
    slide("slide-warm", 2, 4, """
      <div class="body">In traffic.<br>After the hard call.<br>Before walking into the house<br>and <strong>pretending everything is fine.</strong><br><br>That takes a different kind of strength.</div>
    """),
    slide("slide-deep", 3, 4, """
      <div class="body">Indian men were taught:<br><em>don't show weakness.</em><br><br>So they learned to feel in private<br>and perform in public.</div>
      <div class="divider"></div>
      <div class="italic-line">That performance is exhausting.<br>And nobody's asking for it.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">You're allowed to<br><span style="color:#d4af37">feel it, brother.</span><br>Even in front of people.</div>
      <div class="divider"></div>
      <div class="cta-action">↓ Tag someone who needed to hear this</div>
    """, swipe=False),
  ]),

  ("A-10_permission-to-rest", "Post A-10 | Permission to Rest", [
    slide("slide-green", 1, 4, """
      <div class="series-label">The Burden · 10 of 10</div>
      <div class="hook">Rest is not a reward<br>you earn after you've<br>done enough.<br><br><span class="gold">Rest is a need.<br>You already qualify.</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">You were taught:<br><em>rest when the work is done.</em><br><br>The work is never done.<br>So you never rest.<br><br>And slowly, the man<br>running on empty<br><strong>stops knowing what full feels like.</strong></div>
    """),
    slide("slide-warm", 3, 4, """
      <div class="body">The body keeping score<br>will collect eventually —<br>whether you give it willingly<br>or it takes it from you.</div>
      <div class="divider"></div>
      <div class="italic-line">You don't need to earn<br>your rest, brother.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">This is your<br><span style="color:#d4af37">permission slip.</span><br>Rest. Today.</div>
      <div class="divider"></div>
      <div class="cta-sub">Save this · Share it</div>
      <div class="cta-action">↓ Tag someone who hasn't stopped in months</div>
    """, swipe=False),
  ]),

  # ── SERIES B: NOBODY TOLD US ──────────────────────────────

  ("B-01_the-list", "Post B-01 | The List Nobody Gave Us", [
    slide("slide-deep", 1, 4, """
      <div class="series-label">Nobody Told Us · 1 of 10</div>
      <div class="hook">Nobody told Indian men:<br><span class="gold">— asking for help is smart<br>— rest is not laziness<br>— feelings are information<br>— "I don't know" is honest<br>— you can change your mind</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">We got the <strong>expectations</strong><br>without the <strong>instructions.</strong><br><br>"Be a man."<br>"Handle it."<br>"Don't cry."<br>"Provide."<br>"Be strong."</div>
    """),
    slide("slide-warm", 3, 4, """
      <div class="body">No one explained<br>how to process grief.<br>How to ask for what you need.<br>How to rest without guilt.<br><br><strong>We figured it out the hard way.</strong></div>
      <div class="divider"></div>
      <div class="italic-line">That's what this<br>channel is for.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">What did nobody<br>tell <span style="color:#d4af37">you?</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Drop it in the comments</div>
      <div class="cta-action">↓ Let's teach each other</div>
    """, swipe=False),
  ]),

  ("B-02_male-loneliness", "Post B-02 | Male Loneliness", [
    slide("slide-cool", 1, 4, """
      <div class="series-label">Nobody Told Us · 2 of 10</div>
      <div class="hook">Nobody told Indian men<br>that loneliness in adulthood<br>is <span class="gold">incredibly common.</span><br><br>So we all assumed<br>we were the only one.</div>
    """, swipe=True),
    slide("slide-warm", 2, 4, """
      <div class="body">We had groups. Brothers in college.<br>Then everyone moved.<br>Got busy. Got married.<br><br>And nobody told us that<br><strong>adult male friendships<br>require active maintenance.</strong></div>
    """),
    slide("slide-deep", 3, 4, """
      <div class="body">Most Indian men over 30<br>are quietly lonely<br>and don't have the language for it.</div>
      <div class="divider"></div>
      <div class="italic-line">That's not weakness.<br>That's a gap nobody filled.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Text a brother today.<br><span style="color:#d4af37">Right now.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Not "we should meet up" — "Are you free this weekend?"</div>
      <div class="cta-action">↓ Tag the bhai you're going to text</div>
    """, swipe=False),
  ]),

  ("B-05_anger", "Post B-05 | How to Handle Anger", [
    slide("slide-deep", 1, 4, """
      <div class="series-label">Nobody Told Us · 5 of 10</div>
      <div class="hook">Indian men were taught<br>that anger is dangerous.<br><br>So they swallowed it.<br><br><span class="gold">Nobody told them<br>swallowed anger<br>becomes something worse.</span></div>
    """, swipe=True),
    slide("slide-warm", 2, 4, """
      <div class="body">It becomes:<br><br><strong>— Shutting down in conversations<br>— Explosions at small things<br>— Distance from people they love<br>— Tension nobody can explain</strong></div>
    """),
    slide("slide-cool", 3, 4, """
      <div class="body">Anger is information.<br>It tells you something was violated.<br>A boundary. A value. A limit.<br><br>The man who <strong>reads</strong> his anger<br>instead of swallowing or exploding —</div>
      <div class="divider"></div>
      <div class="italic-line">that man has<br>a superpower.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Learn the language<br>of your own <span style="color:#d4af37">anger.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Save this · Share with a brother</div>
      <div class="cta-action">↓ Tag someone who bottles things up</div>
    """, swipe=False),
  ]),

  ("B-10_it-gets-better", "Post B-10 | It Gets Better", [
    slide("slide-green", 1, 4, """
      <div class="series-label">Nobody Told Us · 10 of 10</div>
      <div class="hook">Nobody told the young Indian man<br>grinding at 24, scared at 27,<br>lost at 30:<br><br><span class="gold">It gets better.<br>Not easier. Better.</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">The clarity comes.<br>The right people arrive.<br>The work starts to mean something.<br><br><strong>Not because life gets easier.</strong><br>Because you get stronger.<br>Clearer. More yourself.</div>
    """),
    slide("slide-warm", 3, 4, """
      <div class="body">So if you're in it right now —<br>the uncertainty, the pressure,<br>the comparison, the fear —</div>
      <div class="divider"></div>
      <div class="italic-line">Stay.<br>You're being built.<br>And what's being built<br>is worth waiting for.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Share this with the<br>young brother who<br><span style="color:#d4af37">needs it most.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Save it for your own hard days</div>
      <div class="cta-action">↓ Tag him here first</div>
    """, swipe=False),
  ]),

  # ── SERIES C: THE RESPONSIBLE ONE ───────────────────────────

  ("C-01_never-asked", "Post C-01 | You Were Never Asked", [
    slide("slide-deep", 1, 4, """
      <div class="series-label">The Responsible One · 1 of 8</div>
      <div class="hook">Nobody asked<br>the responsible one<br>if he was ready.<br><br><span class="gold">They just looked at him<br>when things went wrong.</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">At 15 — the stable one.<br>At 22 — the provider.<br>At 28 — the person<br><strong>everyone calls when life breaks.</strong><br><br>None of these were job interviews.<br>They were assignments.</div>
    """),
    slide("slide-warm", 3, 4, """
      <div class="body">And you accepted every single one.<br>Not because you had no choice —<br>but because when you looked<br>at the people you love,<br><strong>you couldn't find it in you<br>to say no.</strong></div>
      <div class="divider"></div>
      <div class="italic-line">That is a profound kind of love.<br>It deserves to be named.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">You were never asked.<br>And you showed up<br><span style="color:#d4af37">anyway.</span></div>
      <div class="divider"></div>
      <div class="cta-action">↓ Tag the responsible one in your life</div>
    """, swipe=False),
  ]),

  ("C-08_thank-you", "Post C-08 | The Thank You He Never Got", [
    slide("slide-warm", 1, 4, """
      <div class="series-label">The Responsible One · 8 of 8</div>
      <div class="hook">Nobody ever sat him down<br>and said:<br><br><span class="gold">"Thank you.<br>For everything<br>you've been carrying."</span></div>
    """, swipe=True),
    slide("slide-deep", 2, 4, """
      <div class="body">Thank you for the early mornings.<br>The calls you answered on empty.<br><strong>The dreams you put in a drawer.</strong><br>The tears you held until alone.<br>The smile you wore so nobody worried.</div>
    """),
    slide("slide-cool", 3, 4, """
      <div class="body">You didn't do it for recognition.<br>That's exactly why<br>you deserve it.</div>
      <div class="divider"></div>
      <div class="italic-line">You are seen.<br>You are valued.<br>You matter — not just for<br>what you do, but who you are.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Share this with the<br>responsible one<br>in your <span style="color:#d4af37">life.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Or save it for yourself. You deserve to read it again.</div>
    """, swipe=False),
  ]),

  # ── SERIES D: MENTAL HEALTH ──────────────────────────────────

  ("D-01_im-fine", "Post D-01 | The Indian Man's 'I'm Fine'", [
    slide("slide-cool", 1, 5, """
      <div class="series-label">Mental Health · 1 of 8</div>
      <div class="hook">"I'm fine."<br><br>Translation:</div>
      <div class="divider"></div>
      <div class="body" style="text-align:left; padding-left:60px"><span class="gold">→</span> I haven't processed this yet<br><span class="gold">→</span> I don't know how to ask<br><span class="gold">→</span> I don't want to be a burden<br><span class="gold">→</span> <strong>I'm not fine.</strong></div>
    """, swipe=True),
    slide("slide-warm", 2, 5, """
      <div class="body">This is not dishonesty.<br>This is the only language<br>we were given.<br><br>Nobody taught us the words for:<br><strong>"I'm struggling and I need support."</strong></div>
    """),
    slide("slide-deep", 3, 5, """
      <div class="body">"I'm fine" works —<br>until the body stops cooperating.<br>Until relationships show the strain.<br>Until the thing that's been<br>"fine" for years — isn't anymore.</div>
    """),
    slide("slide-cool", 4, 5, """
      <div class="italic-line">"I'm fine" is not a lie.<br>It's a cope.<br><br>And it costs something<br>every single time.</div>
    """),
    slide("slide-cta", 5, 5, """
      <div class="cta-main">How are you<br><span style="color:#d4af37">actually</span><br>doing?</div>
      <div class="divider"></div>
      <div class="cta-sub">DM me or drop it in the comments</div>
      <div class="cta-action">↓ This is a safe space</div>
    """, swipe=False),
  ]),

  ("D-06_burnout", "Post D-06 | Burnout Is Not a Badge", [
    slide("slide-deep", 1, 4, """
      <div class="series-label">Mental Health · 6 of 8</div>
      <div class="hook">"I haven't had a day off<br>in three months."<br><br><span class="gold">Bhai.</span><br>That's not ambition.<br>That's damage.</div>
    """, swipe=True),
    slide("slide-warm", 2, 4, """
      <div class="body">Burnout is not a sign<br>of how hard you work.<br>It's a sign<br><strong>your system is failing.</strong><br><br>The engine running at 100%<br>with no cooling breaks<br>doesn't win races.<br>It seizes.</div>
    """),
    slide("slide-cool", 3, 4, """
      <div class="body">You are not more valuable<br>because you are more depleted.</div>
      <div class="divider"></div>
      <div class="italic-line">The best work of your life<br>will not come from exhaustion.<br>It will come from clarity.<br>From rest. From margin.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Protect your capacity.<br>It is your most<br><span style="color:#d4af37">important asset.</span></div>
      <div class="divider"></div>
      <div class="cta-action">↓ What can you remove this week? Drop it below.</div>
    """, swipe=False),
  ]),

  # ── SERIES E: IDENTITY ───────────────────────────────────────

  ("E-01_between-two-worlds", "Post E-01 | Between Two Worlds", [
    slide("slide-warm", 1, 4, """
      <div class="series-label">Identity · 1 of 7</div>
      <div class="hook">Modern enough to<br>question traditions.<br>Indian enough to<br>feel guilty for it.<br><br><span class="gold">This is the Indian man's identity.</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">We absorbed everything<br>our parents gave us.<br>Then the world showed us more.<br><br>And suddenly both worlds<br><strong>feel like they're asking<br>us to choose.</strong></div>
    """),
    slide("slide-deep", 3, 4, """
      <div class="body">You don't have to choose.</div>
      <div class="divider"></div>
      <div class="italic-line">The man who honors his roots<br>AND questions what doesn't serve him —<br>that man is not confused.<br><br>He is <strong style="color:#f5f0e8">integrated.</strong></div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">You can be<br><span style="color:#d4af37">both.</span><br>Always.</div>
      <div class="divider"></div>
      <div class="cta-sub">What from your roots are you proud to carry?</div>
      <div class="cta-action">↓ Drop it in the comments</div>
    """, swipe=False),
  ]),

  ("E-07_man-you-are-becoming", "Post E-07 | The Man You're Becoming", [
    slide("slide-green", 1, 4, """
      <div class="series-label">Identity · 7 of 7</div>
      <div class="hook">Stop measuring yourself<br>against who you thought<br>you'd be by now.<br><br><span class="gold">Start measuring yourself<br>against who you were<br>last year.</span></div>
    """, swipe=True),
    slide("slide-cool", 2, 4, """
      <div class="body">The comparison timeline<br>was never yours.<br>It was built from<br><strong>other people's milestones,<br>social media projections,<br>a pace you didn't design.</strong></div>
    """),
    slide("slide-warm", 3, 4, """
      <div class="body">Your version of this life<br>cannot be benchmarked<br>against someone else's version.</div>
      <div class="divider"></div>
      <div class="italic-line">The man you're becoming<br>is original.<br>Nobody else is becoming him.<br>Only you.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Who were you<br>a year ago?<br><span style="color:#d4af37">Look how far you've come.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Save this for the days the comparison gets loud</div>
    """, swipe=False),
  ]),

  # ── SERIES F: BROTHERHOOD ────────────────────────────────────

  ("F-01_friend-you-lost", "Post F-01 | The Friend You Lost to Life", [
    slide("slide-cool", 1, 4, """
      <div class="series-label">Brotherhood · 1 of 7</div>
      <div class="hook">There's a friend you had<br>who you haven't spoken<br>to in two years.<br><br><span class="gold">Not because anything went wrong.<br>Because life quietly<br>separated you.</span></div>
    """, swipe=True),
    slide("slide-warm", 2, 4, """
      <div class="body">Something funny happens<br>and he's the first person<br>you want to tell.<br><br>But the gap in conversation<br>made reaching out feel<br><strong>complicated.</strong><br>Like it needed an explanation.</div>
    """),
    slide("slide-deep", 3, 4, """
      <div class="body">It doesn't.</div>
      <div class="divider"></div>
      <div class="italic-line">He's thinking about you too.<br>He also doesn't know<br>how to start.<br><br>"Bhai, been a while.<br>How are you actually doing?"<br>That's the whole message.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">Send it.<br>Not after this post.<br><span style="color:#d4af37">Right now.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Tag him here. Let this be the start.</div>
      <div class="cta-action">↓ Go first</div>
    """, swipe=False),
  ]),

  ("F-07_this-channel", "Post F-07 | This Channel Is Brotherhood", [
    slide("slide-deep", 1, 4, """
      <div class="series-label">Brotherhood · 7 of 7</div>
      <div class="hook">This channel exists<br>because Indian men deserve<br>a space that <span class="gold">sees them.</span><br><br>Not to perform for.<br>Not to be judged in.</div>
    """, swipe=True),
    slide("slide-warm", 2, 4, """
      <div class="body">A space where the weight is named.<br>The wisdom is shared.<br><br><strong>And no one has to pretend<br>they're always fine.</strong></div>
    """),
    slide("slide-cool", 3, 4, """
      <div class="body">You found this page for a reason.<br><br>Something here spoke to something in you<br>that doesn't get spoken to often.</div>
      <div class="divider"></div>
      <div class="italic-line">That thing deserves more space<br>in your life.</div>
    """),
    slide("slide-cta", 4, 4, """
      <div class="cta-main">You belong here.<br>This is your<br><span style="color:#d4af37">brotherhood.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Share with one Indian man who needs this space</div>
      <div class="cta-action">↓ One tag. That's how we grow.</div>
    """, swipe=False),
  ]),

]


# ─────────────────────────────────────────────────────────────
# GENERATE FILES
# ─────────────────────────────────────────────────────────────

generated = []
for filename, title, slides_list in POSTS:
    filepath = os.path.join(OUTPUT_DIR, f"{filename}.html")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html(title, slides_list))
    generated.append(filepath)
    print(f"✓ {filename}.html")

print(f"\n{len(generated)} carousel files generated.")
print("\nTo use:")
print("  1. Open each HTML file in Chrome")
print("  2. Set browser window to 1080px wide")
print("  3. Screenshot each slide section (1080×1080)")
print("  4. Import into Canva / CapCut for final export")
