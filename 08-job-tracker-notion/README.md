# 08 · Job Tracker: Notion API

**Goal:** track job applications in a Notion database from your terminal: add jobs, list them by status and move them through your pipeline.

## Setup (5 minutes)

1. Go to https://www.notion.so/profile/integrations → **New integration** → name it "Job Tracker" → copy the **Internal Integration Secret**.
2. In Notion, create an empty page called "Job Search". Click **•••** → **Connections** → add your integration.
3. Copy the page ID: the 32-character code at the end of the page URL.
4. Copy `.env.example` to `.env` and paste `NOTION_TOKEN` and `NOTION_PARENT_PAGE_ID`.
5. Run `python tracker.py setup`. It creates the database and prints `NOTION_DATABASE_ID=...`. Paste that line into `.env`.

## Step-by-step build

1. **Write a `headers()` helper** with the Bearer token and `Notion-Version`.
2. **Write one `call()` helper** for every request, which stops with Notion's error message if something fails.
3. **`setup`**: `POST /databases` with the properties Company (title), Role, Status (select), Applied On (date), Link, Notes.
4. **`add`**: `POST /pages` with the database as parent.
5. **`list`**: `POST /databases/{id}/query` with an optional filter and a sort by date, then count jobs per status.
6. **`update`**: `PATCH /pages/{id}` to change the status.
7. **Wire it up with `argparse` sub-commands.**

## Run it

```bash
python tracker.py add "Microsoft" "Technical Trainer" --link https://careers.microsoft.com
python tracker.py add "Databricks" "Instructor" --status Wishlist
python tracker.py list
python tracker.py update <page_id> --status Interview
python tracker.py list --status Interview
```

```
Company             Role                        Status      Applied     Page id
Microsoft           Technical Trainer           Applied     2026-12-07  2b1c...
Pipeline: {'Applied': 1, 'Wishlist': 1}
```

The script uses Notion API version `2022-06-28`. If Notion retires it, update `NOTION_VERSION` and check the [API changelog](https://developers.notion.com/page/changelog).

## Level up

1. Add a `followup` command that lists jobs applied more than 7 days ago with no update.
2. Import jobs from a CSV in one go.
3. Combine with project 06: parse the job description and store a match score in the database.
