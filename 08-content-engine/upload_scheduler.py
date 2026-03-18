#!/usr/bin/env python3
"""
Upload Scheduler for @mensrise.in Instagram Content Engine.

Reads from tracker.json, finds posts due for upload, and publishes
carousel posts to Instagram via the instagrapi library.

Usage:
    python upload_scheduler.py                  # Upload today's scheduled batch
    python upload_scheduler.py --dry-run        # Preview without uploading
    python upload_scheduler.py --post L-01      # Upload a single post
    python upload_scheduler.py --count 1        # Upload only 1 post
    python upload_scheduler.py --status         # Print tracker status report
"""

import argparse
import logging
import os
import sys
import time
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent          # mens-channel/
ENGINE_DIR = BASE_DIR / "08-content-engine"
RENDERED_DIR = BASE_DIR / "09-rendered-posts"
LOG_FILE = ENGINE_DIR / "upload.log"
ENV_FILE = ENGINE_DIR / "config.env"

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger("upload_scheduler")

# ---------------------------------------------------------------------------
# Load environment
# ---------------------------------------------------------------------------
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)
else:
    # Also try .env in the same directory
    alt_env = ENGINE_DIR / ".env"
    if alt_env.exists():
        load_dotenv(alt_env)

IG_USERNAME = os.getenv("IG_USERNAME", "")
IG_PASSWORD = os.getenv("IG_PASSWORD", "")
IG_2FA_SEED = os.getenv("IG_2FA_SEED", "")
RATE_LIMIT_SECONDS = int(os.getenv("RATE_LIMIT_SECONDS", "1800"))  # 30 min

# ---------------------------------------------------------------------------
# Import content tracker (same directory)
# ---------------------------------------------------------------------------
sys.path.insert(0, str(ENGINE_DIR))
import content_tracker  # noqa: E402


# ---------------------------------------------------------------------------
# Post database helper
# ---------------------------------------------------------------------------
def _load_post_data(post_id):
    """
    Try to load caption and hashtags for a post from post_database.py.
    Returns (caption, hashtags) or defaults.
    """
    try:
        sys.path.insert(0, str(BASE_DIR))
        from post_database import POSTS  # type: ignore

        for p in POSTS:
            if p["id"] == post_id:
                return p.get("caption", ""), p.get("hashtags", "")
    except (ImportError, Exception) as exc:
        logger.warning("Could not load post_database.py: %s", exc)

    return "", ""


# ---------------------------------------------------------------------------
# Image discovery
# ---------------------------------------------------------------------------
def _get_image_paths(post_id):
    """
    Return sorted list of slide image paths for a post.
    Looks in 09-rendered-posts/{post_id}/ for slide_01.png ... slide_NN.png
    or any .png/.jpg files sorted alphabetically.
    """
    post_dir = RENDERED_DIR / post_id
    if not post_dir.exists():
        return []

    # Prefer slide_XX.png naming
    slides = sorted(post_dir.glob("slide_*.png"))
    if slides:
        return [str(p) for p in slides]

    # Fallback: any png/jpg
    images = sorted(
        list(post_dir.glob("*.png")) + list(post_dir.glob("*.jpg"))
    )
    return [str(p) for p in images]


# ---------------------------------------------------------------------------
# Instagram upload
# ---------------------------------------------------------------------------
def _login_instagram():
    """Create and return an authenticated instagrapi Client."""
    if not IG_USERNAME or not IG_PASSWORD:
        raise RuntimeError(
            "Instagram credentials not set. "
            "Create config.env from config.env.template and fill in IG_USERNAME / IG_PASSWORD."
        )

    from instagrapi import Client  # type: ignore

    cl = Client()
    cl.delay_range = [1, 3]

    if IG_2FA_SEED:
        from instagrapi.mixins.totp import TOTPMixin  # type: ignore
        code = TOTPMixin.generate_totp(IG_2FA_SEED)
        cl.login(IG_USERNAME, IG_PASSWORD, verification_code=code)
    else:
        cl.login(IG_USERNAME, IG_PASSWORD)

    logger.info("Logged into Instagram as @%s", IG_USERNAME)
    return cl


def _upload_carousel(cl, post_id, image_paths, caption):
    """Upload a carousel post. Returns the Instagram media object or None."""
    from pathlib import Path as P

    paths = [P(p) for p in image_paths]

    if len(paths) == 1:
        media = cl.photo_upload(paths[0], caption=caption)
    else:
        media = cl.album_upload(paths, caption=caption)

    return media


# ---------------------------------------------------------------------------
# Core upload logic
# ---------------------------------------------------------------------------
def upload_post(cl, post, dry_run=False):
    """
    Upload a single post. Returns True on success, False on failure.

    Implements retry logic: up to 3 attempts with exponential backoff.
    """
    post_id = post["id"]
    logger.info("--- Processing %s: %s ---", post_id, post.get("title", ""))

    # 1. Check images exist
    image_paths = _get_image_paths(post_id)
    if not image_paths:
        msg = f"No images found in {RENDERED_DIR / post_id}/"
        logger.error(msg)
        content_tracker.mark_failed(post_id, msg)
        return False

    logger.info("Found %d images for %s", len(image_paths), post_id)

    # 2. Build caption
    caption_text, hashtags = _load_post_data(post_id)
    if not caption_text:
        caption_text = post.get("title", "")
    full_caption = caption_text
    if hashtags:
        full_caption += "\n\n" + hashtags

    # 3. Dry run
    if dry_run:
        logger.info("[DRY RUN] Would upload %s with %d images", post_id, len(image_paths))
        logger.info("[DRY RUN] Caption preview: %s", full_caption[:120])
        for p in image_paths:
            logger.info("[DRY RUN]   Image: %s", p)
        return True

    # 4. Upload with retries
    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            logger.info("Upload attempt %d/%d for %s", attempt, max_retries, post_id)
            media = _upload_carousel(cl, post_id, image_paths, full_caption)

            instagram_url = None
            if media and hasattr(media, "code") and media.code:
                instagram_url = f"https://www.instagram.com/p/{media.code}/"

            content_tracker.mark_uploaded(post_id, instagram_url=instagram_url)
            logger.info("Successfully uploaded %s -> %s", post_id, instagram_url or "(no URL)")
            return True

        except Exception as exc:
            logger.warning("Attempt %d failed for %s: %s", attempt, post_id, exc)
            if attempt < max_retries:
                wait = 30 * attempt  # 30s, 60s backoff
                logger.info("Waiting %ds before retry...", wait)
                time.sleep(wait)
            else:
                error_msg = f"Failed after {max_retries} attempts: {exc}"
                logger.error(error_msg)
                content_tracker.mark_failed(post_id, error_msg)
                return False

    return False


def run_upload(posts, dry_run=False):
    """
    Upload a batch of posts with rate limiting between each.

    Args:
        posts: List of post dicts from the tracker.
        dry_run: If True, simulate uploads without actually posting.

    Returns:
        Tuple of (success_count, fail_count).
    """
    if not posts:
        logger.info("No posts to upload.")
        return 0, 0

    cl = None
    if not dry_run:
        try:
            cl = _login_instagram()
        except Exception as exc:
            logger.error("Instagram login failed: %s", exc)
            return 0, len(posts)

    success = 0
    fail = 0

    for i, post in enumerate(posts):
        ok = upload_post(cl, post, dry_run=dry_run)
        if ok:
            success += 1
        else:
            fail += 1

        # Rate limiting between posts (skip after last post)
        if i < len(posts) - 1 and not dry_run:
            logger.info(
                "Rate limit: waiting %d minutes before next upload...",
                RATE_LIMIT_SECONDS // 60,
            )
            time.sleep(RATE_LIMIT_SECONDS)

    logger.info(
        "Upload batch complete: %d succeeded, %d failed out of %d.",
        success, fail, len(posts),
    )
    return success, fail


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="@mensrise.in Instagram Upload Scheduler"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview uploads without actually posting to Instagram",
    )
    parser.add_argument(
        "--post",
        type=str,
        default=None,
        help="Upload a single post by ID (e.g., --post L-01)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=None,
        help="Number of posts to upload (default: schedule.posts_per_day from tracker)",
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="Print the tracker status report and exit",
    )

    args = parser.parse_args()

    # Status mode
    if args.status:
        print(content_tracker.get_status_report())
        sys.exit(0)

    logger.info("=" * 60)
    logger.info("Upload Scheduler started at %s", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    logger.info("Dry run: %s", args.dry_run)

    # Single post mode
    if args.post:
        tracker_data = content_tracker._load_tracker()
        post = tracker_data.get("posts", {}).get(args.post)
        if not post:
            logger.error("Post %s not found in tracker.", args.post)
            sys.exit(1)
        posts = [post]
    else:
        # Batch mode
        n = args.count
        if n is None:
            tracker_data = content_tracker._load_tracker()
            n = tracker_data.get("schedule", {}).get("posts_per_day", 3)
        posts = content_tracker.get_next_batch(n)

    if not posts:
        logger.info("No posts pending for upload.")
        sys.exit(0)

    logger.info("Posts to process: %s", [p["id"] for p in posts])

    success, fail = run_upload(posts, dry_run=args.dry_run)

    logger.info("Session complete. Success: %d | Failed: %d", success, fail)
    logger.info("=" * 60)

    # Exit with non-zero if any failures
    if fail > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
