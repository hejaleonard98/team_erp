"""HR: the people, and how old they are.

This module reads and writes data/hr.csv and nothing else. It does not import another department,
and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_hr.py` says what
each of them has to do, and so does the shared layer they are built on.
"""

from pathlib import Path

import data_manager
import ui

TITLE = "HR"
PATH = Path("data/hr.csv")
FIELDS = ["id", "name", "year_of_birth"]


def load() -> list[dict]:
    """The people as they were left."""
    return []


def save(records: list[dict]) -> None:
    """Write the people back."""
    return None


def show(records: list[dict]) -> None:
    """The people as a table."""
    return None


def add(records: list[dict], record: dict) -> list[dict]:
    """Put one person into the people."""
    return records


def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the person with that id out of the people."""
    return records


def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the person with that id."""
    return records


def oldest(records: list[dict]) -> list[dict]:
    """Everyone born in the earliest year there is. A list, because two people can be level."""
    return []


def youngest(records: list[dict]) -> list[dict]:
    """Everyone born in the latest year there is. A list, because two people can be level."""
    return []


def average_age(records: list[dict], year: int) -> float:
    """How old the people are on average in that year. Nobody averages to 0.0."""
    return 0.0


def report(records: list[dict]) -> None:
    """Who is oldest, who is youngest, and the average age in a year somebody names."""
    return None
