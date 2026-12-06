"""
Project 03 - CRUD Web App with FastAPI + SQL
Learn: REST APIs, HTTP methods, Pydantic validation, SQL (SQLite), status codes.

Run:  uvicorn main:app --reload
Then open http://127.0.0.1:8000/docs to try every endpoint in the browser.
"""

import sqlite3
from contextlib import contextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# The database file is created automatically next to this script - rename it if you like
DB_PATH = "books.db"

app = FastAPI(title="Books CRUD API", version="1.0")


# ---------- Models (what the API accepts and returns) ----------
class BookIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=0, le=2100)
    read: bool = False


class Book(BookIn):
    id: int


# ---------- Database helpers ----------
@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_db() as db:
        db.execute(
            """CREATE TABLE IF NOT EXISTS books (
                   id     INTEGER PRIMARY KEY AUTOINCREMENT,
                   title  TEXT NOT NULL,
                   author TEXT NOT NULL,
                   year   INTEGER NOT NULL,
                   read   INTEGER NOT NULL DEFAULT 0
               )"""
        )


def row_to_book(row):
    return Book(id=row["id"], title=row["title"], author=row["author"],
                year=row["year"], read=bool(row["read"]))


init_db()


# ---------- CRUD endpoints ----------
@app.post("/books", response_model=Book, status_code=201)
def create_book(book: BookIn):
    """C - Create"""
    with get_db() as db:
        cur = db.execute(
            "INSERT INTO books (title, author, year, read) VALUES (?, ?, ?, ?)",
            (book.title, book.author, book.year, int(book.read)),
        )
        return Book(id=cur.lastrowid, **book.model_dump())


@app.get("/books", response_model=list[Book])
def list_books(author: str | None = None):
    """R - Read all (optionally filter by author)"""
    with get_db() as db:
        if author:
            rows = db.execute("SELECT * FROM books WHERE author LIKE ?", (f"%{author}%",)).fetchall()
        else:
            rows = db.execute("SELECT * FROM books").fetchall()
        return [row_to_book(r) for r in rows]


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    """R - Read one"""
    with get_db() as db:
        row = db.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Book not found")
        return row_to_book(row)


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookIn):
    """U - Update"""
    with get_db() as db:
        cur = db.execute(
            "UPDATE books SET title = ?, author = ?, year = ?, read = ? WHERE id = ?",
            (book.title, book.author, book.year, int(book.read), book_id),
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Book not found")
        return Book(id=book_id, **book.model_dump())


@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    """D - Delete"""
    with get_db() as db:
        cur = db.execute("DELETE FROM books WHERE id = ?", (book_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Book not found")
