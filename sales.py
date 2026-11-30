"""Sales: what was sold, for how much, and when.

This module reads and writes data/sales.csv and nothing else. It does not import another
department, and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_sales.py` says what
each of them has to do, and so does the shared layer they are built on.
"""

from pathlib import Path

import data_manager
import ui

TITLE = "Sales"
PATH = Path("data/sales.csv")
FIELDS = ["id", "title", "price", "date"]


def load() -> list[dict]:
    """The sales as they were left."""
    return []


def save(records: list[dict]) -> None:
    """Write the sales back."""
    return None


def show(records: list[dict]) -> None:
    """The sales as a table."""
    return None


def add(records: list[dict], record: dict) -> list[dict]:
    """Put one sale into the sales."""
    return records


def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the sale with that id out of the sales."""
    return records


def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the sale with that id."""
    return records


def biggest_sale(records: list[dict]) -> dict | None:
    """The sale that brought the most. None when nothing has been sold."""
    return None


def average_price(records: list[dict]) -> float:
    """What a sale brought on average. No sales average to 0.0."""
    return 0.0


def report(records: list[dict]) -> None:
    """The best sale, and what a sale is worth on average."""
    return None
