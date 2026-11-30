"""The shared layer: how a record is kept, and how a department's file is read and written.

A record is a dict. A department's data is a list of dicts. Every value in a record is text,
because that is what a CSV file holds; a department turns the pieces it needs into numbers itself.

Every department passes in its own PATH and FIELDS. This module never names a department, and no
department opens a file of its own: the only `open(` in the program are the two in here.

Build this first. Nothing else in the program works until it does, and `tests/test_data_manager.py`
says exactly what each of these has to do.
"""
import csv

from pathlib import Path

def read_table(path: Path) -> list[dict[str, str]]:
    """The records in the file at path. No file yet means no records, which is not an error.

    A row that does not have every column the header names is not a record, and is skipped.
    """
    data = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for line in reader:
            data.append(line)
    return data

fields = ["id", "title", "price", "date"]
rows = [{"id":1, "title": "Starter kit","price":120,"date":"2026-01-14"}]

def write_table(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    """Write the records to the file at path: a header row of the field names, then every row.

    The whole file is written again each time, so what is on disk is what is in memory.
    """
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return None


def find(rows: list[dict], record_id: str) -> dict | None:
    """The record with that id, or None when there is none."""
    for row in rows:
        if row["id"] == record_id:
            return row
    return None


def add(rows: list[dict], record: dict) -> list[dict]:
    """Put one record into the rows and give the rows back."""
    id = 0
    for row in rows:
        if row["id"] > id:
            id = row["id"]
            #################################################### TBD
    return rows


def remove(rows: list[dict], record_id: str) -> list[dict]:
    """Take the record with that id out of the rows. An id that is not there changes nothing."""
    return rows


def update(rows: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Put the changed fields into the record with that id. Fields not in changes stay as they were."""
    return rows


def next_id(rows: list[dict]) -> str:
    """An id nothing has yet: one more than the biggest number in use, as text."""
    return ""
