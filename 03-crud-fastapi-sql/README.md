# 03 · CRUD Web App: FastAPI + SQL

**Goal:** a REST API for a book list with Create, Read, Update and Delete, stored in SQLite, with automatic docs and tests.

## Step-by-step build

1. **Design the table** (`books`: id, title, author, year, read) and write `init_db()` with `CREATE TABLE IF NOT EXISTS`.
2. **Write Pydantic models**: `BookIn` (what clients send, with validation rules like `year >= 0`) and `Book` (adds `id`).
3. **Make a `get_db()` context manager** that opens a connection, commits, and always closes it.
4. **Add the endpoints one at a time** and test each in `/docs` before moving on:
   - `POST /books` → create (returns 201)
   - `GET /books` and `GET /books/{id}` → read (404 if missing)
   - `PUT /books/{id}` → update
   - `DELETE /books/{id}` → delete (returns 204)
5. **Always use `?` placeholders** in SQL. Never build SQL with f-strings (that's how SQL injection happens).
6. **Write tests** with FastAPI's `TestClient` (see `test_main.py`) that run a full create → read → update → delete cycle.

## Run it

```bash
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs and click **Try it out** on each endpoint.

```bash
pytest -q        # 2 passed
```

## Level up

1. Add pagination: `GET /books?limit=10&offset=0`.
2. Switch from raw `sqlite3` to SQLModel or SQLAlchemy.
3. Add a simple HTML front end, or deploy it free on Render.
