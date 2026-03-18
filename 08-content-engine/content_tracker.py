#!/usr/bin/env python3
"""
Content Tracker for @mensrise.in Instagram Content Engine.

Manages a JSON-based tracker (tracker.json) that tracks the status of every
post through the pipeline: pending -> scheduled -> uploaded (or failed).
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path

TRACKER_PATH = Path(__file__).parent / "tracker.json"


def _load_tracker():
    """Load tracker.json. Returns empty structure if file doesn't exist."""
    if not TRACKER_PATH.exists():
        return {"posts": {}, "schedule": {}, "stats": {}}
    with open(TRACKER_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_tracker(data):
    """Save tracker data to tracker.json."""
    _recalculate_stats(data)
    with open(TRACKER_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _recalculate_stats(data):
    """Recalculate the stats block from the current posts data."""
    posts = data.get("posts", {})
    total = len(posts)
    counts = {"pending": 0, "scheduled": 0, "uploaded": 0, "failed": 0}
    for post in posts.values():
        status = post.get("status", "pending")
        if status in counts:
            counts[status] += 1
    data["stats"] = {
        "total_posts": total,
        "pending": counts["pending"],
        "scheduled": counts["scheduled"],
        "uploaded": counts["uploaded"],
        "failed": counts["failed"],
    }


def init_tracker(posts_list):
    """
    Create tracker.json from a list of post dicts.

    Each dict in posts_list must have at least: id, series, title.
    Optional keys: caption, hashtags.
    """
    data = {
        "posts": {},
        "schedule": {
            "posts_per_day": 3,
            "upload_time": "10:00",
            "timezone": "Asia/Kolkata",
        },
        "stats": {},
    }

    for post in posts_list:
        post_id = post["id"]
        data["posts"][post_id] = {
            "id": post_id,
            "series": post.get("series", ""),
            "title": post.get("title", ""),
            "status": "pending",
            "html_generated": False,
            "images_rendered": False,
            "scheduled_date": None,
            "uploaded_date": None,
            "upload_error": None,
            "instagram_url": None,
        }

    _save_tracker(data)
    print(f"Tracker initialized with {len(posts_list)} posts at {TRACKER_PATH}")
    return data


def get_next_batch(n=3):
    """
    Return the next n posts that are ready to upload.

    Priority: scheduled posts with today's date first, then pending posts.
    """
    data = _load_tracker()
    today = datetime.now().strftime("%Y-%m-%d")
    batch = []

    # First: scheduled posts for today
    for post in data["posts"].values():
        if post["status"] == "scheduled" and post.get("scheduled_date") == today:
            batch.append(post)
            if len(batch) >= n:
                return batch

    # Then: any other scheduled posts (past due)
    for post in data["posts"].values():
        if post["status"] == "scheduled" and post.get("scheduled_date", "") <= today:
            if post not in batch:
                batch.append(post)
                if len(batch) >= n:
                    return batch

    # Then: pending posts (in order of ID)
    for post_id in sorted(data["posts"].keys()):
        post = data["posts"][post_id]
        if post["status"] == "pending":
            if post not in batch:
                batch.append(post)
                if len(batch) >= n:
                    return batch

    return batch


def mark_uploaded(post_id, instagram_url=None):
    """Mark a post as successfully uploaded."""
    data = _load_tracker()
    if post_id not in data["posts"]:
        print(f"Post {post_id} not found in tracker.")
        return False
    data["posts"][post_id]["status"] = "uploaded"
    data["posts"][post_id]["uploaded_date"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    data["posts"][post_id]["upload_error"] = None
    if instagram_url:
        data["posts"][post_id]["instagram_url"] = instagram_url
    _save_tracker(data)
    print(f"Post {post_id} marked as uploaded.")
    return True


def mark_failed(post_id, error_message):
    """Mark a post as failed with an error message."""
    data = _load_tracker()
    if post_id not in data["posts"]:
        print(f"Post {post_id} not found in tracker.")
        return False
    data["posts"][post_id]["status"] = "failed"
    data["posts"][post_id]["upload_error"] = error_message
    _save_tracker(data)
    print(f"Post {post_id} marked as failed: {error_message}")
    return True


def mark_scheduled(post_id, date):
    """
    Mark a post as scheduled for a specific date.

    Args:
        post_id: The post identifier (e.g., "L-01").
        date: Date string in YYYY-MM-DD format, or a datetime/date object.
    """
    data = _load_tracker()
    if post_id not in data["posts"]:
        print(f"Post {post_id} not found in tracker.")
        return False
    if hasattr(date, "strftime"):
        date = date.strftime("%Y-%m-%d")
    data["posts"][post_id]["status"] = "scheduled"
    data["posts"][post_id]["scheduled_date"] = date
    _save_tracker(data)
    return True


def mark_html_generated(post_id):
    """Update the html_generated flag for a post."""
    data = _load_tracker()
    if post_id not in data["posts"]:
        print(f"Post {post_id} not found in tracker.")
        return False
    data["posts"][post_id]["html_generated"] = True
    _save_tracker(data)
    return True


def mark_images_rendered(post_id):
    """Update the images_rendered flag for a post."""
    data = _load_tracker()
    if post_id not in data["posts"]:
        print(f"Post {post_id} not found in tracker.")
        return False
    data["posts"][post_id]["images_rendered"] = True
    _save_tracker(data)
    return True


def get_status_report():
    """Return a formatted string with post counts by status."""
    data = _load_tracker()
    stats = data.get("stats", {})
    total = stats.get("total_posts", 0)
    pending = stats.get("pending", 0)
    scheduled = stats.get("scheduled", 0)
    uploaded = stats.get("uploaded", 0)
    failed = stats.get("failed", 0)

    lines = [
        "=" * 50,
        "  @mensrise.in Content Tracker Status",
        "=" * 50,
        f"  Total Posts:     {total}",
        f"  Pending:         {pending}",
        f"  Scheduled:       {scheduled}",
        f"  Uploaded:        {uploaded}",
        f"  Failed:          {failed}",
        "-" * 50,
    ]

    if total > 0:
        pct = (uploaded / total) * 100
        bar_len = 30
        filled = int(bar_len * uploaded / total)
        bar = "#" * filled + "-" * (bar_len - filled)
        lines.append(f"  Progress: [{bar}] {pct:.1f}%")
    else:
        lines.append("  Progress: [no posts]")

    lines.append("=" * 50)
    return "\n".join(lines)


def get_all_by_status(status):
    """Return a list of posts with the given status."""
    data = _load_tracker()
    return [
        post for post in data["posts"].values()
        if post.get("status") == status
    ]


def auto_schedule(start_date, posts_per_day=3):
    """
    Auto-assign dates to all pending posts.

    Args:
        start_date: A date string (YYYY-MM-DD) or datetime/date object.
        posts_per_day: Number of posts per day (default 3).
    """
    data = _load_tracker()

    if isinstance(start_date, str):
        current_date = datetime.strptime(start_date, "%Y-%m-%d").date()
    elif hasattr(start_date, "date"):
        current_date = start_date.date()
    else:
        current_date = start_date

    pending_ids = sorted(
        pid for pid, post in data["posts"].items()
        if post["status"] == "pending"
    )

    count_on_day = 0
    scheduled_count = 0

    for post_id in pending_ids:
        if count_on_day >= posts_per_day:
            current_date += timedelta(days=1)
            count_on_day = 0

        data["posts"][post_id]["status"] = "scheduled"
        data["posts"][post_id]["scheduled_date"] = current_date.strftime("%Y-%m-%d")
        count_on_day += 1
        scheduled_count += 1

    _save_tracker(data)
    end_date = current_date.strftime("%Y-%m-%d")
    print(f"Scheduled {scheduled_count} posts from {start_date} to {end_date} ({posts_per_day}/day).")
    return scheduled_count


def print_calendar():
    """Print a visual calendar of scheduled posts grouped by date."""
    data = _load_tracker()
    by_date = {}

    for post in data["posts"].values():
        date = post.get("scheduled_date")
        if date and post["status"] in ("scheduled", "uploaded", "failed"):
            by_date.setdefault(date, []).append(post)

    if not by_date:
        print("No scheduled posts found.")
        return

    print("=" * 60)
    print("  Upload Calendar — @mensrise.in")
    print("=" * 60)

    for date in sorted(by_date.keys()):
        posts = by_date[date]
        today = datetime.now().strftime("%Y-%m-%d")
        marker = " <-- TODAY" if date == today else ""
        print(f"\n  {date}{marker}")
        print("  " + "-" * 40)
        for post in posts:
            status_icon = {
                "scheduled": "[ ]",
                "uploaded": "[x]",
                "failed": "[!]",
            }.get(post["status"], "[?]")
            print(f"    {status_icon} {post['id']} — {post['title'][:35]}")

    print("\n" + "=" * 60)
    print("  Legend: [ ] scheduled  [x] uploaded  [!] failed")
    print("=" * 60)


# ---------------------------------------------------------------------------
# CLI interface
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python content_tracker.py <command> [args]")
        print("Commands: init, status, calendar, schedule <start_date> [per_day]")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "status":
        print(get_status_report())

    elif cmd == "calendar":
        print_calendar()

    elif cmd == "schedule":
        if len(sys.argv) < 3:
            print("Usage: python content_tracker.py schedule <start_date> [posts_per_day]")
            sys.exit(1)
        start = sys.argv[2]
        ppd = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        auto_schedule(start, ppd)

    elif cmd == "init":
        # Attempt to import POSTS from post_database if it exists
        try:
            sys.path.insert(0, str(Path(__file__).parent.parent))
            from post_database import POSTS  # type: ignore
            init_tracker(POSTS)
        except ImportError:
            print("Could not import POSTS from post_database.py.")
            print("Place post_database.py in the project root or pass posts programmatically.")
            sys.exit(1)

    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)
