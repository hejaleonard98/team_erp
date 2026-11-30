"""CRM: the customers, and whether they want to hear from us.

The subscribed field is "yes" or "no". This module reads and writes data/crm.csv and nothing else.
It does not import another department, and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_crm.py` says what
each of them has to do, and so does the shared layer they are built on.
"""

from pathlib import Path

import data_manager
import ui

TITLE = "CRM"
PATH = Path("data/crm.csv")
FIELDS = ["id", "name", "email", "subscribed"]
YES = "yes"


def load() -> list[dict]:
    """The customers as they were left."""
    return []


def save(records: list[dict]) -> None:
    """Write the customers back."""
    return None


def show(records: list[dict]) -> None:
    """The customers as a table."""
    return None


def add(records: list[dict], record: dict) -> list[dict]:
    """Put one customer into the customers."""
    return records


def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the customer with that id out of the customers."""
    return records


def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the customer with that id."""
    return records


def subscribed_count(records: list[dict]) -> int:
    """How many customers said yes to hearing from us."""
    return 0


def id_for_email(records: list[dict], email: str) -> str | None:
    """The id of the customer at that address, or None when nobody is."""
    return None


def report(records: list[dict]) -> None:
    """How many are subscribed, and who is behind an address somebody names."""
    return None
