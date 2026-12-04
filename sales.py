"""Sales: what was sold, for how much, and when.

This module reads and writes data/sales.csv and nothing else. It does not import another
department, and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_sales.py` says what
each of them has to do, and so does the shared layer they are built on.
"""

from pathlib import Path

import data_manager
from ui import print_table
import ui

TITLE = "Sales"
PATH = Path("data/sales.csv")
FIELDS = ["id", "title", "price", "date"]


def load() -> list[dict]:
    """The sales as they were left."""
    sales = data_manager.read_table(PATH)
    if sales is not None:
        return sales
    return []


def save(records: list[dict]) -> None:
    """Write the sales back."""  #######itt kéne readelni is a csv?
    rows = data_manager.read_table(PATH)
    if rows is not None:
        for record in records:
            record["id"] = data_manager.next_id(rows)
            rows = add(rows, record)
        data_manager.write_table(PATH, rows, FIELDS)
    return None


def show(records: list[dict]) -> None:
    """The sales as a table."""
    ui.print_table(records, FIELDS)
    return None


def add(records: list[dict], record: dict) -> list[dict]:
    """Put one sale into the sales."""
    records = data_manager.add(records, record)
    return records


def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the sale with that id out of the sales."""
    records = data_manager.remove(records, record_id)
    return records


def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the sale with that id."""
    records = data_manager.update(records, record_id, changes)
    return records


def biggest_sale(records: list[dict]) -> dict | None:
    """The sale that brought the most. None when nothing has been sold."""

    if len(records) == 0:
        return None

    biggest = 0
    for record in records:
        if int(biggest) < int(record["price"]):
            biggest = int(record["price"])

    if biggest == 0:
        return None
    elif biggest > 0:
        for record in records:
            if int(biggest) == int(record["price"]):
                return record
    return None


def average_price(records: list[dict]) -> float:
    """What a sale brought on average. No sales average to 0.0."""
    if len(records) == 0:
        return 0.0

    total = 0
    for record in records:
        total += int(record["price"])
    average = total / len(records)
    if average == 0:
        return 0.0
    return average


def report(records: list[dict]) -> None:
    """The best sale, and what a sale is worth on average."""
    return print(
        f"Biggest sale: {biggest_sale(records)}; Average price: {average_price(records)}"
    )
