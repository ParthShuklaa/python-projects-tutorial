"""
Project 08 - Job Tracker using the Notion API
Learn: REST APIs with authentication, JSON payloads, environment variables, CLI sub-commands.

Setup (5 minutes) - see README.md in this folder:
  1. Create a Notion integration and copy its secret
  2. Create a page in Notion and share it with the integration
  3. Put NOTION_TOKEN and NOTION_PARENT_PAGE_ID in .env
  4. python tracker.py setup          -> creates the "Job Tracker" database, prints its ID
  5. Put NOTION_DATABASE_ID in .env

Use:
  python tracker.py add "Microsoft" "Technical Trainer" --link https://careers.microsoft.com --status Applied
  python tracker.py list
  python tracker.py list --status Interview
  python tracker.py update <page_id> --status Interview
"""

import argparse
import datetime as dt
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_TOKEN")
PARENT_PAGE_ID = os.getenv("NOTION_PARENT_PAGE_ID")
DATABASE_ID = os.getenv("NOTION_DATABASE_ID")

API = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"  # API version this script was written for

# Edit these to match your own job-search stages
STATUSES = ["Wishlist", "Applied", "Interview", "Offer", "Rejected"]


def headers():
    if not NOTION_TOKEN:
        sys.exit("NOTION_TOKEN missing. Copy .env.example to .env and fill it in.")
    return {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Notion-Version": NOTION_VERSION,
        "Content-Type": "application/json",
    }


def call(method, path, payload=None):
    resp = requests.request(method, f"{API}{path}", headers=headers(), json=payload, timeout=15)
    if not resp.ok:
        sys.exit(f"Notion API error {resp.status_code}: {resp.json().get('message', resp.text)}")
    return resp.json()


def setup():
    """Create the Job Tracker database under your parent page."""
    if not PARENT_PAGE_ID:
        sys.exit("NOTION_PARENT_PAGE_ID missing in .env")
    payload = {
        "parent": {"type": "page_id", "page_id": PARENT_PAGE_ID},
        "title": [{"type": "text", "text": {"content": "Job Tracker"}}],
        "properties": {
            "Company": {"title": {}},
            "Role": {"rich_text": {}},
            "Status": {"select": {"options": [{"name": s} for s in STATUSES]}},
            "Applied On": {"date": {}},
            "Link": {"url": {}},
            "Notes": {"rich_text": {}},
        },
    }
    db = call("POST", "/databases", payload)
    print("Database created! Add this line to your .env file:")
    print(f"NOTION_DATABASE_ID={db['id']}")


def require_db():
    if not DATABASE_ID:
        sys.exit("NOTION_DATABASE_ID missing. Run 'python tracker.py setup' first.")


def add(company, role, status, link, notes):
    require_db()
    props = {
        "Company": {"title": [{"text": {"content": company}}]},
        "Role": {"rich_text": [{"text": {"content": role}}]},
        "Status": {"select": {"name": status}},
        "Applied On": {"date": {"start": dt.date.today().isoformat()}},
    }
    if link:
        props["Link"] = {"url": link}
    if notes:
        props["Notes"] = {"rich_text": [{"text": {"content": notes}}]}
    page = call("POST", "/pages", {"parent": {"database_id": DATABASE_ID}, "properties": props})
    print(f"Added {company} – {role} ({status}). Page id: {page['id']}")


def text_of(prop):
    items = prop.get("title") or prop.get("rich_text") or []
    return "".join(i["plain_text"] for i in items)


def list_jobs(status=None):
    require_db()
    payload = {"sorts": [{"property": "Applied On", "direction": "descending"}]}
    if status:
        payload["filter"] = {"property": "Status", "select": {"equals": status}}
    rows = call("POST", f"/databases/{DATABASE_ID}/query", payload)["results"]
    if not rows:
        print("No jobs found.")
        return
    print(f"{'Company':<20}{'Role':<28}{'Status':<12}{'Applied':<12}Page id")
    for r in rows:
        p = r["properties"]
        st = (p["Status"]["select"] or {}).get("name", "")
        date = (p["Applied On"]["date"] or {}).get("start", "")
        print(f"{text_of(p['Company'])[:19]:<20}{text_of(p['Role'])[:27]:<28}{st:<12}{date:<12}{r['id']}")

    counts = {}
    for r in rows:
        st = (r["properties"]["Status"]["select"] or {}).get("name", "None")
        counts[st] = counts.get(st, 0) + 1
    print("\nPipeline:", counts)


def update(page_id, status):
    call("PATCH", f"/pages/{page_id}", {"properties": {"Status": {"select": {"name": status}}}})
    print(f"Updated {page_id} -> {status}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Job tracker backed by a Notion database")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("setup")
    a = sub.add_parser("add")
    a.add_argument("company")
    a.add_argument("role")
    a.add_argument("--status", default="Applied", choices=STATUSES)
    a.add_argument("--link")
    a.add_argument("--notes")
    l = sub.add_parser("list")
    l.add_argument("--status", choices=STATUSES)
    u = sub.add_parser("update")
    u.add_argument("page_id")
    u.add_argument("--status", required=True, choices=STATUSES)
    args = ap.parse_args()

    if args.cmd == "setup":
        setup()
    elif args.cmd == "add":
        add(args.company, args.role, args.status, args.link, args.notes)
    elif args.cmd == "list":
        list_jobs(args.status)
    elif args.cmd == "update":
        update(args.page_id, args.status)
