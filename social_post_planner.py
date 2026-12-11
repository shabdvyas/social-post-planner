#!/usr/bin/env python3
"""Social Post Planner - plan, save and review your posts offline (stdlib only).

Usage:
    python3 social_post_planner.py add --date 2026-12-10 --platform instagram --caption "New AI reel!"
    python3 social_post_planner.py list
    python3 social_post_planner.py week --from 2026-12-07
    python3 social_post_planner.py export --out plan.md
"""
import argparse
import datetime
import json
import os
import sys

DEFAULT_FILE = "posts.json"
PLATFORMS = ["instagram", "x", "twitter", "tiktok", "youtube", "linkedin", "facebook"]
STATUSES = ["idea", "draft", "scheduled", "posted"]


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, posts):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)


def valid_date(s):
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def cmd_add(args):
    if valid_date(args.date) is None:
        print("Error: date must be YYYY-MM-DD, e.g. 2026-12-10", file=sys.stderr)
        return 1
    if args.platform.lower() not in PLATFORMS:
        print("Error: platform must be one of:", ", ".join(PLATFORMS), file=sys.stderr)
        return 1
    posts = load(args.file)
    post = {"id": len(posts) + 1, "date": args.date,
            "platform": args.platform.lower(), "caption": args.caption,
            "status": args.status}
    posts.append(post)
    save(args.file, posts)
    print("Added post #%d: [%s] %s on %s (%s)" % (
        post["id"], post["platform"], post["date"], post["status"], post["caption"][:60]))
    return 0


def cmd_list(args):
    posts = load(args.file)
    if args.status:
        posts = [p for p in posts if p["status"] == args.status]
    if args.platform:
        posts = [p for p in posts if p["platform"] == args.platform.lower()]
    if not posts:
        print("No posts planned yet. Add one with: python3 social_post_planner.py add --help")
        return 0
    posts.sort(key=lambda p: (p["date"], p["id"]))
    print("%-4s %-12s %-11s %-11s %s" % ("ID", "DATE", "PLATFORM", "STATUS", "CAPTION"))
    for p in posts:
        print("%-4d %-12s %-11s %-11s %s" % (
            p["id"], p["date"], p["platform"], p["status"], p["caption"][:70]))
    print("\nTotal: %d post(s)" % len(posts))
    return 0


def cmd_week(args):
    start = valid_date(args.from_)
    if start is None:
        print("Error: --from must be YYYY-MM-DD", file=sys.stderr)
        return 1
    posts = load(args.file)
    print("Week plan from %s:" % start.isoformat())
    for offset in range(7):
        day = start + datetime.timedelta(days=offset)
        day_posts = [p for p in posts if p["date"] == day.isoformat()]
        label = day.strftime("%a %Y-%m-%d")
        if not day_posts:
            print("  %s  —  (no posts, rest day)" % label)
        for p in day_posts:
            print("  %s  —  [%s] %s (%s)" % (label, p["platform"], p["caption"][:60], p["status"]))
    return 0


def cmd_export(args):
    posts = sorted(load(args.file), key=lambda p: (p["date"], p["id"]))
    lines = ["# Social Media Post Plan", ""]
    if not posts:
        lines.append("_No posts planned yet._")
    for p in posts:
        lines.append("- **%s** [%s] (%s): %s" % (p["date"], p["platform"], p["status"], p["caption"]))
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("Exported %d post(s) to %s" % (len(posts), args.out))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Plan your social media posts offline.")
    p.add_argument("--file", default=DEFAULT_FILE, help="JSON file to store posts (default posts.json)")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="Add a post")
    a.add_argument("--date", required=True, help="YYYY-MM-DD")
    a.add_argument("--platform", required=True, choices=PLATFORMS)
    a.add_argument("--caption", required=True)
    a.add_argument("--status", default="idea", choices=STATUSES)
    a.set_defaults(func=cmd_add)

    l = sub.add_parser("list", help="List planned posts")
    l.add_argument("--status", choices=STATUSES)
    l.add_argument("--platform", choices=PLATFORMS)
    l.set_defaults(func=cmd_list)

    w = sub.add_parser("week", help="Show a 7-day plan")
    w.add_argument("--from", dest="from_", required=True, help="Start date YYYY-MM-DD")
    w.set_defaults(func=cmd_week)

    e = sub.add_parser("export", help="Export the plan as Markdown")
    e.add_argument("--out", default="plan.md")
    e.set_defaults(func=cmd_export)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
