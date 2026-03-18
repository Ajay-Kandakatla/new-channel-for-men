#!/usr/bin/env python3
"""
generate_html.py — HTML Carousel Generator for @mensrise.in

Reads post data from post_database.py (which exports a list called POSTS)
and generates 1080x1080 HTML carousel files ready for screenshot rendering.

Output directory: ../03-viral-content/carousel-slides/

Usage:
    python generate_html.py
    python generate_html.py --post L-01
"""

import os
import re
import sys
import argparse
from pathlib import Path

# ---------------------------------------------------------------------------
# Resolve paths
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
OUTPUT_DIR = PROJECT_ROOT / "03-viral-content" / "carousel-slides"

# Allow importing post_database from the same directory
sys.path.insert(0, str(SCRIPT_DIR))
from post_database import POSTS

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def slugify(text: str) -> str:
    """Convert a title string into a filename-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text


def unsplash_url(keyword: str) -> str:
    """Build an Unsplash source URL for a keyword-based background image."""
    return f"https://source.unsplash.com/1080x1080/?{keyword}"


# ---------------------------------------------------------------------------
# Content-block renderers
# ---------------------------------------------------------------------------

def render_block(block: dict) -> str:
    """Return an HTML string for a single content block dictionary."""
    btype = block.get("type", "")
    text = block.get("text", "")

    if btype == "series_label":
        return f'    <div class="series-label">{text}</div>\n'

    if btype == "headline":
        return f'    <div class="headline">{text}</div>\n'

    if btype == "stat":
        return f'    <div class="headline"><span class="stat">{text}</span></div>\n'

    if btype == "body":
        return f'    <div class="body-text">{text}</div>\n'

    if btype == "emphasis":
        return f'    <div class="emphasis">{text}</div>\n'

    if btype == "divider":
        return '    <div class="divider"></div>\n'

    if btype == "comparison":
        items = block.get("items", [])
        html = '    <div class="stat-block">\n'
        for i, item in enumerate(items):
            html += f'      <div class="stat-row">{item}</div>\n'
            if i < len(items) - 1:
                html += '      <div class="divider"></div>\n'
        html += '    </div>\n'
        return html

    if btype == "list":
        items = block.get("items", [])
        html = '    <div class="stat-block" style="text-align:left;">\n'
        for item in items:
            html += (
                f'      <div class="stat-row" style="border-left:3px solid #d4af37;'
                f'padding-left:18px;">{item}</div>\n'
            )
        html += '    </div>\n'
        return html

    if btype == "manifesto":
        items = block.get("items", block.get("lines", []))
        if isinstance(items, str):
            items = [items]
        html = '    <div style="text-align:left;max-width:800px;margin:0 auto;">\n'
        for item in items:
            html += (
                f'      <div class="body-text" style="border-left:3px solid #d4af37;'
                f'padding-left:20px;margin-bottom:18px;">{item}</div>\n'
            )
        html += '    </div>\n'
        return html

    if btype == "cta_main":
        return f'    <div class="cta-main">{text}</div>\n'

    if btype == "cta_sub":
        return f'    <div class="cta-sub">{text}</div>\n'

    if btype == "cta_action":
        return f'    <div class="cta-action">{text}</div>\n'

    # Fallback — render as body text
    if text:
        return f'    <div class="body-text">{text}</div>\n'
    return ""


# ---------------------------------------------------------------------------
# Full-slide renderer
# ---------------------------------------------------------------------------

def render_slide(
    slide: dict,
    slide_index: int,
    total_slides: int,
    bg_keyword: str,
    music: str = "",
    is_first: bool = False,
) -> str:
    """Render a single slide <div> from a slide dictionary."""
    bg_url = unsplash_url(bg_keyword)
    # Allow per-slide bg override
    if "bg_keyword" in slide:
        bg_url = unsplash_url(slide["bg_keyword"])
    if "bg_url" in slide:
        bg_url = slide["bg_url"]

    num_str = f"{slide_index:02d} / {total_slides:02d}"
    source = slide.get("source", "")

    parts: list[str] = []
    parts.append(f'<div class="slide">')
    parts.append(
        f'  <div class="bg-image" style="background-image: url(\'{bg_url}\');'
        f' filter: brightness(0.2) saturate(0.4);"></div>'
    )
    parts.append('  <div class="vignette"></div>')
    parts.append('  <div class="noise"></div>')
    parts.append('  <div class="top-bar"></div>')
    parts.append('  <div class="bottom-bar"></div>')

    # Music tag
    if music:
        parts.append(
            '  <div class="music-tag">'
            '<div class="bars"><div class="bar"></div><div class="bar"></div>'
            '<div class="bar"></div><div class="bar"></div></div>'
            f'  {music}</div>'
        )

    parts.append(f'  <div class="slide-num">{num_str}</div>')
    parts.append('  <div class="channel-tag">@mensrise.in</div>')

    if is_first:
        parts.append('  <div class="swipe-hint">SWIPE \u2192</div>')

    # Content blocks
    parts.append('')
    parts.append('  <div class="content">')
    for block in slide.get("content", []):
        parts.append(render_block(block).rstrip("\n"))
    parts.append('  </div>')

    if source:
        parts.append(f'  <div class="source">{source}</div>')

    parts.append('</div>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# CSS (identical to the hand-crafted files in the project)
# ---------------------------------------------------------------------------

CSS = r"""
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Inter:wght@300;400;500;600;700&display=swap');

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
    page-break-after: always;
    overflow: hidden;
  }

  /* Background image layer */
  .slide .bg-image {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background-size: cover;
    background-position: center;
    filter: brightness(0.3) saturate(0.6);
    z-index: 0;
  }

  /* Dark vignette overlay */
  .slide .vignette {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: radial-gradient(ellipse at center, transparent 30%, rgba(0,0,0,0.7) 100%);
    z-index: 1;
  }

  /* Noise texture overlay */
  .slide .noise {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    opacity: 0.04;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E");
    z-index: 2;
  }

  /* Top border accent */
  .slide .top-bar {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    background: linear-gradient(90deg, transparent 10%, #d4af37 50%, transparent 90%);
    z-index: 10;
  }

  /* Bottom border accent */
  .slide .bottom-bar {
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 4px;
    background: linear-gradient(90deg, transparent 10%, #d4af37 50%, transparent 90%);
    z-index: 10;
  }

  /* Slide number */
  .slide-num {
    position: absolute;
    top: 50px;
    right: 60px;
    font-size: 13px;
    font-weight: 500;
    color: rgba(212,175,55,0.5);
    letter-spacing: 3px;
    text-transform: uppercase;
    z-index: 10;
  }

  /* Channel tag */
  .channel-tag {
    position: absolute;
    bottom: 45px;
    right: 60px;
    font-size: 14px;
    font-weight: 500;
    color: rgba(245,240,232,0.3);
    letter-spacing: 2px;
    z-index: 10;
  }

  /* Swipe hint */
  .swipe-hint {
    position: absolute;
    bottom: 45px;
    left: 60px;
    font-size: 12px;
    color: rgba(245,240,232,0.2);
    letter-spacing: 2px;
    text-transform: uppercase;
    z-index: 10;
  }

  /* Source citation */
  .source {
    position: absolute;
    bottom: 75px;
    left: 0; right: 0;
    text-align: center;
    font-size: 13px;
    font-weight: 400;
    color: rgba(245,240,232,0.3);
    letter-spacing: 1px;
    z-index: 10;
  }

  /* Content container */
  .content {
    width: 100%;
    max-width: 900px;
    text-align: center;
    z-index: 5;
    position: relative;
  }

  /* Series label */
  .series-label {
    font-size: 13px;
    font-weight: 700;
    color: #d4af37;
    letter-spacing: 5px;
    text-transform: uppercase;
    margin-bottom: 45px;
  }

  /* Main headline */
  .headline {
    font-family: 'Playfair Display', serif;
    font-size: 54px;
    font-weight: 900;
    line-height: 1.2;
    color: #ffffff;
    margin-bottom: 40px;
    text-shadow: 0 2px 20px rgba(0,0,0,0.5);
  }

  .headline .gold { color: #d4af37; }

  .headline .stat {
    color: #e8c547;
    font-size: 72px;
    display: block;
    margin: 10px 0;
  }

  /* Body text */
  .body-text {
    font-family: 'Inter', sans-serif;
    font-size: 28px;
    font-weight: 300;
    line-height: 1.8;
    color: rgba(245,240,232,0.85);
    margin-bottom: 25px;
    text-shadow: 0 1px 10px rgba(0,0,0,0.5);
  }

  .body-text strong { color: #ffffff; font-weight: 600; }
  .body-text .gold  { color: #d4af37; font-weight: 500; }

  /* Divider */
  .divider {
    width: 80px;
    height: 2px;
    background: linear-gradient(90deg, transparent, #d4af37, transparent);
    margin: 35px auto;
  }

  /* Emphasis / subquote */
  .emphasis {
    font-family: 'Playfair Display', serif;
    font-size: 36px;
    font-style: italic;
    color: rgba(212,175,55,0.9);
    line-height: 1.4;
    text-shadow: 0 1px 10px rgba(0,0,0,0.5);
  }

  /* Stat block */
  .stat-block {
    display: flex;
    flex-direction: column;
    gap: 20px;
    margin: 30px 0;
  }

  .stat-row {
    font-size: 26px;
    font-weight: 400;
    color: rgba(245,240,232,0.8);
    line-height: 1.5;
  }

  .stat-row .number {
    color: #d4af37;
    font-weight: 700;
    font-size: 30px;
  }

  /* CTA styles */
  .cta-main {
    font-family: 'Playfair Display', serif;
    font-size: 46px;
    font-weight: 700;
    line-height: 1.3;
    color: #ffffff;
    margin-bottom: 35px;
    text-shadow: 0 2px 15px rgba(0,0,0,0.5);
  }

  .cta-sub {
    font-size: 20px;
    font-weight: 400;
    color: rgba(245,240,232,0.5);
    letter-spacing: 1px;
    margin-bottom: 25px;
  }

  .cta-action {
    font-size: 18px;
    font-weight: 600;
    color: rgba(212,175,55,0.8);
    letter-spacing: 3px;
    text-transform: uppercase;
  }

  /* Music overlay indicator */
  .music-tag {
    position: absolute;
    top: 50px;
    left: 60px;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 11px;
    color: rgba(245,240,232,0.3);
    letter-spacing: 2px;
    text-transform: uppercase;
    z-index: 10;
  }

  .music-tag .bars {
    display: flex;
    gap: 2px;
    align-items: flex-end;
    height: 14px;
  }

  .music-tag .bar {
    width: 3px;
    background: rgba(212,175,55,0.5);
    border-radius: 1px;
  }
  .music-tag .bar:nth-child(1) { height: 6px; }
  .music-tag .bar:nth-child(2) { height: 12px; }
  .music-tag .bar:nth-child(3) { height: 8px; }
  .music-tag .bar:nth-child(4) { height: 14px; }

  /* Slide separator (visual only, not captured in screenshots) */
  .slide-separator {
    height: 8px;
    background: #1a1a1a;
    width: 100%;
  }
"""


# ---------------------------------------------------------------------------
# HTML document builder
# ---------------------------------------------------------------------------

def generate_html(post: dict) -> str:
    """Build a full HTML document string for a post."""
    post_id = post["id"]
    title = post.get("title", "Untitled")
    bg_keyword = post.get("bg_keyword", "dark,cinematic")
    music = post.get("music", "")
    slides = post.get("slides", [])
    total = len(slides)

    slide_htmls: list[str] = []
    for idx, slide in enumerate(slides, start=1):
        slide_htmls.append(
            render_slide(
                slide,
                slide_index=idx,
                total_slides=total,
                bg_keyword=bg_keyword,
                music=music,
                is_first=(idx == 1),
            )
        )

    separator = '\n\n<div class="slide-separator"></div>\n\n'
    body = separator.join(slide_htmls)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080">
<title>Post {post_id} | {title}</title>
<style>{CSS}
</style>
</head>
<body>

{body}

</body>
</html>
"""
    return html


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate HTML carousel files from post_database.py"
    )
    parser.add_argument(
        "--post",
        type=str,
        default=None,
        help="Generate only a specific post by ID (e.g. L-01)",
    )
    args = parser.parse_args()

    # Ensure output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    posts_to_generate = POSTS
    if args.post:
        posts_to_generate = [p for p in POSTS if p["id"] == args.post]
        if not posts_to_generate:
            print(f"[ERROR] Post '{args.post}' not found in POSTS database.")
            sys.exit(1)

    print(f"[generate_html] Found {len(posts_to_generate)} post(s) to generate.")
    print(f"[generate_html] Output directory: {OUTPUT_DIR}\n")

    for i, post in enumerate(posts_to_generate, start=1):
        post_id = post["id"]
        title = post.get("title", "Untitled")
        slug = slugify(title)
        filename = f"{post_id}_{slug}.html"
        filepath = OUTPUT_DIR / filename

        html = generate_html(post)
        filepath.write_text(html, encoding="utf-8")

        slide_count = len(post.get("slides", []))
        print(f"  [{i}/{len(posts_to_generate)}] {filename}  ({slide_count} slides)")

    print(f"\n[generate_html] Done. {len(posts_to_generate)} file(s) written.")


if __name__ == "__main__":
    main()
