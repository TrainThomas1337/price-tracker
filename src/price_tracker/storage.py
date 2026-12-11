import csv
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


def save_to_csv(record: dict, csv_path: str) -> None:
    path = Path(csv_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists()

    fieldnames = ["timestamp", "url", "title", "price"]
    row = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "url": record["url"],
        "title": record["title"],
        "price": record["price"],
    }

    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)


def save_to_sqlite(record: dict, db_path: str) -> None:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS prices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                url TEXT NOT NULL,
                title TEXT NOT NULL,
                price REAL NOT NULL
            )
            """
        )
        conn.execute(
            "INSERT INTO prices (timestamp, url, title, price) VALUES (?, ?, ?, ?)",
            (
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                record["url"],
                record["title"],
                record["price"],
            ),
        )
