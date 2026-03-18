#!/usr/bin/env python3
"""
Build final Instagram-ready carousel posts
- Embeds ComfyUI background images into HTML slides
- Outputs to mens-channel/05-final-posts/
"""

import base64, os, json

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG_DIR = os.path.join(ROOT, "04-comfy-images")
OUT_DIR = os.path.join(ROOT, "05-final-posts")
os.makedirs(OUT_DIR, exist_ok=True)

# Load ComfyUI images as base64
imgs = {}
for fname in os.listdir(IMG_DIR):
    if fname.endswith(".png"):
        key = fname.replace("_00001_.png", "")
        with open(os.path.join(IMG_DIR, fname), "rb") as f:
            imgs[key] = "data:image/png;base64," + base64.b64encode(f.read()).decode()

print(f"Loaded {len(imgs)} ComfyUI images")

# ── helpers ──────────────────────────────────────────────────────────────────

def bg_css(img_key, fallback="#0a0a0a"):
    if img_key in imgs:
        return f"background-image:url({imgs[img_key]});background-size:cover;background-position:center;"
    return f"background:{fallback};"

def slide(content, bg_key="bg_dark_gold_01", overlay=0.55, extra_css=""):
    overlay_rgba = f"rgba(0,0,0,{overlay})"
    return f"""
<div class="slide" style="{bg_css(bg_key)}{extra_css}">
  <div class="overlay" style="background:{overlay_rgba};"></div>
  <div class="content">{content}</div>
</div>"""

def char_slide(content, char_key, overlay=0.3, side="right"):
    pos = "right:0" if side == "right" else "left:0"
    char_css = ""
    if char_key in imgs:
        char_css = f"""<div class="char-img" style="position:absolute;{pos};bottom:0;width:55%;height:100%;
background-image:url({imgs[char_key]});background-size:cover;background-position:top center;
mask-image:linear-gradient(to {'left' if side=='right' else 'right'},transparent 0%,black 40%);
-webkit-mask-image:linear-gradient(to {'left' if side=='right' else 'right'},transparent 0%,black 40%);"></div>"""
    return f"""
<div class="slide" style="{bg_css('bg_dark_gold_01')}">
  <div class="overlay" style="background:rgba(0,0,0,0.6);"></div>
  {char_css}
  <div class="content" style="position:relative;z-index:2;{'padding-right:50%' if side=='right' else 'padding-left:50%'}">{content}</div>
</div>"""

def html(title, slides_html, accent="#D4AF37"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700;900&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#111;font-family:'Inter',sans-serif;display:flex;flex-wrap:wrap;gap:8px;padding:8px}}
.slide{{
  position:relative;width:1080px;height:1080px;
  display:flex;align-items:center;justify-content:center;
  overflow:hidden;flex-shrink:0;
}}
.overlay{{position:absolute;inset:0;z-index:1}}
.content{{position:relative;z-index:2;width:100%;padding:80px;text-align:center}}
.corner-tl,.corner-tr,.corner-bl,.corner-br{{
  position:absolute;width:60px;height:60px;z-index:3;
  border-color:{accent};border-style:solid;
}}
.corner-tl{{top:24px;left:24px;border-width:3px 0 0 3px}}
.corner-tr{{top:24px;right:24px;border-width:3px 3px 0 0}}
.corner-bl{{bottom:24px;left:24px;border-width:0 0 3px 3px}}
.corner-br{{bottom:24px;right:24px;border-width:0 3px 3px 0}}
.series-tag{{font-family:'Inter',sans-serif;font-size:13px;letter-spacing:4px;text-transform:uppercase;color:{accent};opacity:0.8;margin-bottom:32px}}
h1{{font-family:'Playfair Display',serif;font-size:62px;line-height:1.15;color:#fff;font-weight:700;margin-bottom:24px;text-shadow:0 2px 20px rgba(0,0,0,0.5)}}
h2{{font-family:'Playfair Display',serif;font-size:48px;line-height:1.2;color:#fff;font-weight:600;margin-bottom:20px}}
h3{{font-family:'Playfair Display',serif;font-size:36px;line-height:1.3;color:#fff;font-weight:600;margin-bottom:20px}}
.quote{{font-family:'Playfair Display',serif;font-size:44px;line-height:1.3;color:#fff;font-style:italic;margin-bottom:24px}}
.body-text{{font-family:'Inter',sans-serif;font-size:22px;line-height:1.7;color:rgba(255,255,255,0.85);margin-bottom:24px}}
.accent{{color:{accent}}}
.divider{{width:60px;height:2px;background:{accent};margin:24px auto}}
.cta-main{{font-family:'Playfair Display',serif;font-size:42px;color:{accent};font-weight:700;margin-bottom:16px}}
.cta-sub{{font-family:'Inter',sans-serif;font-size:18px;color:rgba(255,255,255,0.7);letter-spacing:2px;text-transform:uppercase}}
.handle{{font-family:'Inter',sans-serif;font-size:16px;letter-spacing:3px;color:{accent};text-transform:uppercase;margin-top:40px;opacity:0.9}}
.swipe{{font-size:14px;color:rgba(255,255,255,0.5);letter-spacing:2px;text-transform:uppercase;margin-top:20px}}
.list{{text-align:left;display:inline-block;}}
.list li{{font-size:20px;line-height:2;color:rgba(255,255,255,0.85);list-style:none;padding-left:20px;position:relative}}
.list li::before{{content:"—";color:{accent};position:absolute;left:0}}
.sanskrit{{font-size:28px;color:{accent};font-style:italic;margin-bottom:12px;font-family:'Playfair Display',serif}}
.translation{{font-size:20px;color:rgba(255,255,255,0.7);margin-bottom:24px;font-style:italic}}
</style>
</head>
<body>
{''.join(slides_html)}
</body>
</html>"""

def corners():
    return '<div class="corner-tl"></div><div class="corner-tr"></div><div class="corner-bl"></div><div class="corner-br"></div>'

# ── POST DEFINITIONS ──────────────────────────────────────────────────────────

posts = []

# ─── A-01: The Burden ────────────────────────────────────────────────────────
posts.append(("A-01_the-burden", "The Burden | Series A", [
    slide(f"""{corners()}
      <div class="series-tag">The Burden · Series A</div>
      <h1>Nobody talks about the weight<br><span class="accent">Indian men carry.</span></h1>
      <div class="swipe">Swipe if you feel it →</div>
    """, "bg_dark_gold_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">The 2AM Calculator</div>
      <h2>You haven't slept.<br>You're doing math in your head.</h2>
      <div class="divider"></div>
      <div class="body-text">EMI. Rent. Groceries.<br>Your sibling's fees.<br>Your parents' medicine.</div>
      <div class="body-text accent" style="font-style:italic">"This is just what we do."</div>
    """, "char_thinker_2am_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">First In Family</div>
      <h2>First in your family<br>to do <span class="accent">this alone.</span></h2>
      <div class="divider"></div>
      <div class="body-text">No blueprint. No mentor.<br>Just Google and gut feeling.</div>
      <div class="body-text">And somehow, you figure it out.</div>
    """, "char_first_gen_01"),

    slide(f"""{corners()}
      <div class="series-tag">The Provider's Silence</div>
      <h2>They ask "how are you?"</h2>
      <div class="divider"></div>
      <div class="body-text" style="font-size:28px;font-style:italic;color:#fff">"Fine."</div>
      <div class="body-text">Because explaining the weight<br>feels heavier than carrying it.</div>
    """, "bg_dark_stone_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">Quiet Strength</div>
      <h2>You carry it all<br>and never <span class="accent">ask for help.</span></h2>
      <div class="divider"></div>
      <div class="body-text">That's not strength.<br>That's conditioning.</div>
      <div class="body-text">Strength is knowing<br>when to put it down.</div>
    """, "char_provider_01"),

    slide(f"""{corners()}
      <div class="cta-main">You are allowed to rest.</div>
      <div class="divider"></div>
      <div class="body-text">Share this with the man in your life<br>who never asks for help.</div>
      <div class="cta-sub">Tag him. He needs this.</div>
      <div class="handle">@YourChannelHandle</div>
    """, "bg_deep_burgundy_01"),
]))

# ─── A-02: Midnight Calculator ───────────────────────────────────────────────
posts.append(("A-02_midnight-calculator", "Midnight Calculator | Series A", [
    slide(f"""{corners()}
      <div class="series-tag">Series A · The Burden</div>
      <h1>It's 2AM.<br><span class="accent">You should be sleeping.</span></h1>
      <div class="swipe">Swipe →</div>
    """, "bg_dark_navy_smoke_01"),

    slide(f"""{corners()}
      <div class="series-tag">The List</div>
      <h2>Instead you're running numbers.</h2>
      <div class="divider"></div>
      <ul class="list">
        <li>Home loan EMI: ₹42,000</li>
        <li>Parents' monthly: ₹15,000</li>
        <li>Sister's college: ₹8,500</li>
        <li>Savings target: somehow</li>
      </ul>
      <div class="body-text" style="margin-top:32px;font-style:italic">Sleep feels selfish.</div>
    """, "bg_dark_stone_01"),

    slide(f"""{corners()}
      <div class="series-tag">Nobody Prepared You</div>
      <h2>Nobody told you<br>adulting would feel like<br><span class="accent">this.</span></h2>
      <div class="divider"></div>
      <div class="body-text">School taught you calculus.<br>Not how to survive at 2AM<br>with a spreadsheet and anxiety.</div>
    """, "bg_warm_amber_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">You're Not Alone</div>
      <h2>Lakhs of Indian men<br>are awake right now.<br><span class="accent">Same calculation.</span></h2>
      <div class="divider"></div>
      <div class="body-text">You just never see it.<br>Because we all pretend<br>we have it figured out.</div>
    """, "char_thinker_2am_01"),

    slide(f"""{corners()}
      <div class="series-tag">The Truth</div>
      <div class="quote">"The weight you carry in silence<br>is heavier than any debt."</div>
      <div class="divider"></div>
      <div class="body-text">Talk to someone.<br>Even if it's just yourself<br>in a notes app at 2AM.</div>
    """, "bg_dark_gold_01"),

    slide(f"""{corners()}
      <div class="cta-main">Save this for tonight.</div>
      <div class="divider"></div>
      <div class="body-text">When the calculator starts,<br>come back here.</div>
      <div class="cta-sub">Follow for more real talk</div>
      <div class="handle">@YourChannelHandle</div>
    """, "bg_deep_burgundy_01"),
]))

# ─── H-01: Chanakya Monday ───────────────────────────────────────────────────
posts.append(("H-01_chanakya-monday", "Chanakya Monday | Series H", [
    char_slide(f"""{corners()}
      <div class="series-tag">Chanakya Monday · Series H</div>
      <h1>He built an empire<br>with <span class="accent">strategy,</span><br>not luck.</h1>
      <div class="swipe">The wisdom that built India →</div>
    """, "char_chanakya_01"),

    slide(f"""{corners()}
      <div class="series-tag">The Teaching</div>
      <div class="sanskrit">यो ध्रुवाणि परित्यज्य अध्रुवं परिसेवते।<br>ध्रुवाणि तस्य नश्यन्ति अध्रुवं नष्टमेव च॥</div>
      <div class="translation">— Chanakya Niti</div>
      <div class="divider"></div>
      <div class="body-text">He who abandons the certain<br>in pursuit of the uncertain<br>loses both.</div>
    """, "bg_dark_gold_01"),

    slide(f"""{corners()}
      <div class="series-tag">What It Means</div>
      <h2>Stop betting your stability<br>on <span class="accent">uncertainty.</span></h2>
      <div class="divider"></div>
      <div class="body-text">Your secure job is real.<br>That "quick money" scheme is not.<br>Your family is real.<br>That shortcut is not.</div>
    """, "bg_dark_stone_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">For the Indian Man</div>
      <h2>You've been conditioned<br>to chase <span class="accent">what glitters.</span></h2>
      <div class="divider"></div>
      <div class="body-text">The startup that'll make you a crore.<br>The crypto that'll 100x.<br>The side hustle that'll free you.</div>
      <div class="body-text">Chanakya says: <em style="color:#D4AF37">build the certain first.</em></div>
    """, "char_provider_01"),

    slide(f"""{corners()}
      <div class="series-tag">The Principle</div>
      <div class="quote">"Build your fortress<br>before you go to war."</div>
      <div class="divider"></div>
      <div class="body-text">Emergency fund. Family secured.<br>Health covered. Mind stable.</div>
      <div class="body-text accent">Then — and only then — take the leap.</div>
    """, "bg_warm_amber_01"),

    char_slide(f"""{corners()}
      <div class="cta-main">Every Monday.<br>Ancient wisdom.<br><span style="color:#fff">Modern life.</span></div>
      <div class="divider"></div>
      <div class="cta-sub">Follow for Chanakya Mondays</div>
      <div class="handle">@YourChannelHandle</div>
    """, "char_chanakya_01"),
]))

# ─── F-01: The Friend You Lost ───────────────────────────────────────────────
posts.append(("F-01_friend-you-lost", "The Friend You Lost | Series F", [
    slide(f"""{corners()}
      <div class="series-tag">Brotherhood · Series F</div>
      <h1>There's a friend you<br>used to talk to <span class="accent">every day.</span></h1>
      <div class="swipe">Swipe →</div>
    """, "bg_dark_navy_smoke_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">How It Happens</div>
      <h2>No fight.<br>No drama.<br><span class="accent">Just life.</span></h2>
      <div class="divider"></div>
      <div class="body-text">Jobs. Cities. Marriages.<br>Different timelines.<br>Different pressures.</div>
      <div class="body-text">One day you realise —<br>you haven't spoken in 8 months.</div>
    """, "char_brotherhood_01"),

    slide(f"""{corners()}
      <div class="series-tag">What Men Don't Say</div>
      <div class="quote">"I miss my friend.<br>I just don't know<br>how to say it."</div>
      <div class="divider"></div>
      <div class="body-text">So instead we send a meme.<br>A 😂 on their story.<br>A "bhai, long time."</div>
    """, "bg_dark_stone_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">The Real Loneliness</div>
      <h2>Adult male loneliness<br>is <span class="accent">a crisis</span><br>no one names.</h2>
      <div class="divider"></div>
      <div class="body-text">Studies show Indian men<br>have fewer close friends<br>as they age.</div>
      <div class="body-text">But we joke about it<br>instead of fixing it.</div>
    """, "char_thinker_2am_01"),

    slide(f"""{corners()}
      <div class="series-tag">What To Do</div>
      <h2>Text him.<br><span class="accent">Right now.</span></h2>
      <div class="divider"></div>
      <div class="body-text">Not "we should catch up sometime."<br>Set a date. A call. A chai.</div>
      <div class="body-text">Brotherhood doesn't maintain itself.<br>You have to choose it.</div>
    """, "bg_warm_amber_01"),

    slide(f"""{corners()}
      <div class="cta-main">Tag the friend<br>you've been meaning<br>to call.</div>
      <div class="divider"></div>
      <div class="cta-sub">He needs to see this too</div>
      <div class="handle">@YourChannelHandle</div>
    """, "bg_deep_burgundy_01"),
]))

# ─── D-01: I'm Fine ──────────────────────────────────────────────────────────
posts.append(("D-01_im-fine-translation", "I'm Fine Translation | Series D", [
    slide(f"""{corners()}
      <div class="series-tag">Mental Health · Series D</div>
      <h1>What Indian men say<br>vs. <span class="accent">what they mean.</span></h1>
      <div class="swipe">A translation guide →</div>
    """, "bg_dark_gold_01"),

    slide(f"""{corners()}
      <div class="series-tag">Translation #1</div>
      <h2 style="color:#D4AF37">"I'm fine."</h2>
      <div class="divider"></div>
      <div class="body-text" style="font-size:26px">Actually means:</div>
      <ul class="list" style="margin:16px auto">
        <li>I haven't slept properly in weeks</li>
        <li>I'm anxious about money every day</li>
        <li>I don't know who to talk to</li>
        <li>I can't afford to not be fine</li>
      </ul>
    """, "bg_dark_stone_01"),

    slide(f"""{corners()}
      <div class="series-tag">Translation #2</div>
      <h2 style="color:#D4AF37">"I'm just tired."</h2>
      <div class="divider"></div>
      <div class="body-text" style="font-size:26px">Actually means:</div>
      <div class="body-text">I've been running on empty<br>for so long I've forgotten<br>what it feels like to be full.</div>
    """, "bg_dark_navy_smoke_01"),

    slide(f"""{corners()}
      <div class="series-tag">Translation #3</div>
      <h2 style="color:#D4AF37">"It's not a big deal."</h2>
      <div class="divider"></div>
      <div class="body-text" style="font-size:26px">Actually means:</div>
      <div class="body-text">It is a big deal.<br>But I learned early<br>that my feelings<br>are inconvenient to others.</div>
    """, "bg_warm_amber_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">Why We Do This</div>
      <h2>We were taught<br>feelings are <span class="accent">weakness.</span></h2>
      <div class="divider"></div>
      <div class="body-text">The men who raised us<br>didn't know how either.</div>
      <div class="body-text">We inherited the silence.</div>
    """, "char_thinker_2am_01"),

    slide(f"""{corners()}
      <div class="cta-main">You can say<br>"I'm not fine."</div>
      <div class="divider"></div>
      <div class="body-text">Here, that's allowed.<br>Here, that's brave.</div>
      <div class="cta-sub">Save this. Share this.</div>
      <div class="handle">@YourChannelHandle</div>
    """, "bg_deep_burgundy_01"),
]))

# ─── G-01: Daily Affirmation ─────────────────────────────────────────────────
posts.append(("G-01_affirmation-monday", "Daily Affirmation | Monday", [
    slide(f"""{corners()}
      <div class="series-tag">Daily Affirmation · Monday</div>
      <h1>Good morning.<br><span class="accent">You made it</span><br>to another week.</h1>
    """, "bg_dark_gold_01"),

    slide(f"""{corners()}
      <div class="series-tag">Today's Truth</div>
      <div class="quote">"I am allowed to take<br>up space in this world."</div>
      <div class="divider"></div>
      <div class="body-text">Your needs matter.<br>Your rest matters.<br>Your peace matters.</div>
    """, "bg_dark_navy_smoke_01"),

    slide(f"""{corners()}
      <div class="series-tag">Carry This Today</div>
      <h2>You don't have to<br><span class="accent">earn</span> your worth<br>today.</h2>
      <div class="divider"></div>
      <div class="body-text">You already have it.<br>It was never something<br>you had to prove.</div>
      <div class="handle">@YourChannelHandle</div>
    """, "bg_warm_amber_01"),
]))

# ─── Quote: Chanakya ─────────────────────────────────────────────────────────
posts.append(("Q-chanakya-knowledge", "Chanakya on Knowledge", [
    char_slide(f"""{corners()}
      <div class="series-tag">Ancient Indian Wisdom</div>
      <h1>Chanakya<br><span class="accent">on Knowledge</span></h1>
      <div class="swipe">372 BC · Still true →</div>
    """, "char_chanakya_01"),

    slide(f"""{corners()}
      <div class="series-tag">The Quote</div>
      <div class="quote">"Education is the best<br>friend. An educated<br>person is respected<br>everywhere."</div>
      <div class="body-text" style="margin-top:16px">— Chanakya, Arthashastra</div>
    """, "bg_dark_stone_01"),

    char_slide(f"""{corners()}
      <div class="series-tag">What He Meant</div>
      <h2>Wealth can be taken.<br>Status can fall.<br><span class="accent">Knowledge cannot.</span></h2>
      <div class="divider"></div>
      <div class="body-text">In a world of instability,<br>what you know<br>is your truest security.</div>
    """, "char_chanakya_01"),

    slide(f"""{corners()}
      <div class="series-tag">For You Today</div>
      <h2>What are you<br>learning <span class="accent">this month?</span></h2>
      <div class="divider"></div>
      <div class="body-text">One book. One course.<br>One skill. One conversation<br>that challenges you.</div>
      <div class="body-text">That is your compound interest.</div>
    """, "bg_warm_amber_01"),

    slide(f"""{corners()}
      <div class="cta-main">Save this quote.</div>
      <div class="divider"></div>
      <div class="cta-sub">More Chanakya every Monday</div>
      <div class="handle">@YourChannelHandle</div>
    """, "bg_dark_gold_01"),
]))

# ─── Generate all ────────────────────────────────────────────────────────────
for fname, title, slides in posts:
    content = html(title, slides)
    path = os.path.join(OUT_DIR, f"{fname}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✓  {fname}.html")

print(f"\n{len(posts)} final carousel posts saved to mens-channel/05-final-posts/")
print("Open in Chrome at 1080px width → screenshot each slide → done.")
EOF
