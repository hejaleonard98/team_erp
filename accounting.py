"""Accounting: money in and money out.

The type field is "in" or "out". This module reads and writes data/accounting.csv and nothing
else. It does not import another department, and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_accounting.py` says what
each of them has to do, and so does the shared layer they are built on.
"""

from pathlib import Path

import data_manager
import ui

TITLE = "Accounting"
PATH = Path("data/accounting.csv")
FIELDS = ["id", "date", "type", "amount"]


def load() -> list[dict]:
    """The entries as they were left."""
    return []


def save(records: list[dict]) -> None:
    """Write the entries back."""
    return None


def show(records: list[dict]) -> None:
    """The entries as a table."""
    return None


def add(records: list[dict], record: dict) -> list[dict]:
    """Put one entry into the entries."""
    return records


def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the entry with that id out of the entries."""
    return records


def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the entry with that id."""
    return records


def profit_by_year(records: list[dict]) -> dict:
    """Every year that has an entry, and what was left over in it: money in less money out."""
    return {}


def best_year(records: list[dict]) -> int | None:
    """The year that made the most. None when there are no entries."""
    return None


def average_profit(records: list[dict]) -> float:
    """What a year made on average, across the years that have entries."""
    return 0.0


def report(records: list[dict]) -> None:
    """The best year, and what a year makes on average."""
    return None
