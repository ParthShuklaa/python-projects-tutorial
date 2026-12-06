"""
Automated tests for the CRUD API.
Run:  pytest -q
"""

import os

os.environ.setdefault("PYTEST_RUNNING", "1")

import main  # noqa: E402

# Use a separate database so tests never touch your real data
main.DB_PATH = "test_books.db"
main.init_db()

from fastapi.testclient import TestClient  # noqa: E402

client = TestClient(main.app)


def test_full_crud_cycle():
    # Create
    r = client.post("/books", json={"title": "Atomic Habits", "author": "James Clear", "year": 2018})
    assert r.status_code == 201
    book_id = r.json()["id"]

    # Read
    assert client.get(f"/books/{book_id}").json()["title"] == "Atomic Habits"
    assert any(b["id"] == book_id for b in client.get("/books").json())

    # Update
    r = client.put(f"/books/{book_id}", json={"title": "Atomic Habits", "author": "James Clear",
                                              "year": 2018, "read": True})
    assert r.json()["read"] is True

    # Delete
    assert client.delete(f"/books/{book_id}").status_code == 204
    assert client.get(f"/books/{book_id}").status_code == 404


def test_validation_rejects_bad_year():
    r = client.post("/books", json={"title": "X", "author": "Y", "year": -5})
    assert r.status_code == 422


def teardown_module():
    if os.path.exists("test_books.db"):
        os.remove("test_books.db")
