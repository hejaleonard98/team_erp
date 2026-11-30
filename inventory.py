"""Inventory: the things the company owns, and how long each of them lasts.

This module reads and writes data/inventory.csv and nothing else. It does not import another
department, and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_inventory.py` says what
each of them has to do, and so does the shared layer they are built on.
"""

from pathlib import Path

import data_manager
import ui

TITLE = "Inventory"
PATH = Path("data/inventory.csv")
FIELDS = ["id", "name", "manufacturer", "year_of_purchase", "durability"]


def load() -> list[dict]:
    """The inventory as it was left."""
    return []


def save(records: list[dict]) -> None:
    """Write the inventory back."""
    return None


def show(records: list[dict]) -> None:
    """The inventory as a table."""
    return None


def add(records: list[dict], record: dict) -> list[dict]:
    """Put one item into the inventory."""
    return records


def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the item with that id out of the inventory."""
    return records


def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the item with that id."""
    return records


def not_expired(records: list[dict], year: int) -> list[dict]:
    """The items that have not run out by that year.

    An item bought in 2018 that lasts 8 years is still good in 2026, and gone in 2027.
    """
    return []


def report(records: list[dict]) -> None:
    """What is still good in a year somebody names."""
    return None
