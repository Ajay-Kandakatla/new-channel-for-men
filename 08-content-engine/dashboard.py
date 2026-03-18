#!/usr/bin/env python3
"""
CLI Dashboard for @mensrise.in Instagram Content Engine.

Displays a terminal-friendly overview of the content pipeline:
progress, today's schedule, recent uploads, failures, and upcoming posts.

Usage:
    python dashboard.py
"""

import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import content_tracker  # noqa: E402


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _bar(current, total, width=40):
    """Return an ASCII progress bar string."""
    if total == 0:
        return "[" + " " * width + "]  0/0"
    filled = int(width * current / total)
    bar = "#" * filled + "-" * (width - filled)
    pct = (current / total) * 100
    return f"[{bar}] {current}/{total} ({pct:.1f}%)"


def _header(title):
    """Return a section header."""
    return f"\n{'=' * 60}\n  {title}\n{'=' * 60}"


def _subheader(title):
    """Return a sub-section header."""
    return f"\n  --- {title} ---"


# ---------------------------------------------------------------------------
# Dashboard sections
# ---------------------------------------------------------------------------
def section_progress(data):
    """Overall progress bar."""
    stats = data.get("stats", {})
    total = stats.get("total_posts", 0)
    uploaded = stats.get("uploaded", 0)
    pending = stats.get("pending", 0)
    scheduled = stats.get("scheduled", 0)
    failed = stats.get("failed", 0)

    lines = [_header("@mensrise.in Content Dashboard")]
    lines.append("")
    lines.append(f"  Overall Progress:  {_bar(uploaded, total)}")
    lines.append("")
    lines.append(f"    Pending:    {pending:>4}     Scheduled:  {scheduled:>4}")
    lines.append(f"    Uploaded:   {uploaded:>4}     Failed:     {failed:>4}")
    return "\n".join(lines)


def section_today(data):
    """Today's schedule."""
    today = datetime.now().strftime("%Y-%m-%d")
    posts = data.get("posts", {})

    today_posts = [
        p for p in posts.values()
        if p.get("scheduled_date") == today
    ]

    lines = [_subheader(f"Today's Schedule ({today})")]

    if not today_posts:
        lines.append("    No posts scheduled for today.")
    else:
        for p in today_posts:
            status_icon = {
                "scheduled": "[ ]",
                "uploaded": "[x]",
                "failed": "[!]",
                "pending": "[.]",
            }.get(p["status"], "[?]")
            lines.append(f"    {status_icon} {p['id']}  {p['title'][:40]}")

    return "\n".join(lines)


def section_recent_uploads(data, limit=5):
    """Recent uploads."""
    posts = data.get("posts", {})

    uploaded = [
        p for p in posts.values()
        if p["status"] == "uploaded" and p.get("uploaded_date")
    ]
    uploaded.sort(key=lambda p: p["uploaded_date"], reverse=True)
    uploaded = uploaded[:limit]

    lines = [_subheader(f"Recent Uploads (last {limit})")]

    if not uploaded:
        lines.append("    No uploads yet.")
    else:
        for p in uploaded:
            url = p.get("instagram_url") or ""
            url_short = url[-30:] if len(url) > 30 else url
            lines.append(
                f"    [x] {p['id']}  {p['uploaded_date']}  {p['title'][:25]}"
            )
            if url_short:
                lines.append(f"         {url_short}")

    return "\n".join(lines)


def section_failed(data):
    """Failed uploads needing attention."""
    posts = data.get("posts", {})

    failed = [p for p in posts.values() if p["status"] == "failed"]

    lines = [_subheader("Failed Uploads (need attention)")]

    if not failed:
        lines.append("    None! All clear.")
    else:
        for p in failed:
            error = (p.get("upload_error") or "unknown error")[:50]
            lines.append(f"    [!] {p['id']}  {p['title'][:30]}")
            lines.append(f"         Error: {error}")

    return "\n".join(lines)


def section_upcoming(data, days=7):
    """Upcoming posts for the next N days."""
    today = datetime.now().date()
    end_date = today + timedelta(days=days)

    posts = data.get("posts", {})
    by_date = defaultdict(list)

    for p in posts.values():
        sd = p.get("scheduled_date")
        if sd and p["status"] == "scheduled":
            try:
                d = datetime.strptime(sd, "%Y-%m-%d").date()
                if today <= d <= end_date:
                    by_date[sd].append(p)
            except ValueError:
                pass

    lines = [_subheader(f"Upcoming Posts (next {days} days)")]

    if not by_date:
        lines.append("    No posts scheduled in the upcoming week.")
    else:
        for date_str in sorted(by_date.keys()):
            d = datetime.strptime(date_str, "%Y-%m-%d").date()
            day_name = d.strftime("%a")
            marker = " <-- TODAY" if date_str == today.strftime("%Y-%m-%d") else ""
            lines.append(f"    {date_str} ({day_name}){marker}")
            for p in by_date[date_str]:
                lines.append(f"      [ ] {p['id']}  {p['title'][:35]}")

    return "\n".join(lines)


def section_series_breakdown(data):
    """Series-by-series breakdown."""
    posts = data.get("posts", {})

    series_stats = defaultdict(lambda: {"total": 0, "uploaded": 0, "pending": 0, "scheduled": 0, "failed": 0})

    for p in posts.values():
        series = p.get("series", "Unknown")
        series_stats[series]["total"] += 1
        status = p.get("status", "pending")
        if status in series_stats[series]:
            series_stats[series][status] += 1

    lines = [_subheader("Series Breakdown")]

    if not series_stats:
        lines.append("    No posts in tracker.")
    else:
        # Header
        lines.append(f"    {'Series':<25} {'Done':>5} {'Total':>5}  Progress")
        lines.append(f"    {'-' * 25} {'-' * 5} {'-' * 5}  {'-' * 22}")

        for series in sorted(series_stats.keys()):
            s = series_stats[series]
            done = s["uploaded"]
            total = s["total"]
            bar = _bar(done, total, width=15)
            name = series[:25]
            lines.append(f"    {name:<25} {done:>5} {total:>5}  {bar}")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def render_dashboard():
    """Render the full dashboard to stdout."""
    data = content_tracker._load_tracker()

    if not data.get("posts"):
        print("Tracker is empty. Run 'python content_tracker.py init' first.")
        return

    sections = [
        section_progress(data),
        section_today(data),
        section_recent_uploads(data),
        section_failed(data),
        section_upcoming(data),
        section_series_breakdown(data),
    ]

    output = "\n".join(sections)
    output += "\n\n" + "=" * 60
    output += f"\n  Last refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    output += "\n" + "=" * 60
    print(output)


if __name__ == "__main__":
    render_dashboard()
