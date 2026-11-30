"""Inventory: what the company owns, and which of it has not run out yet."""

from pathlib import Path

import inventory
from helpers import ROOT

ITEMS = [
    {"id": "1", "name": "Rivet gun", "manufacturer": "Bosch", "year_of_purchase": "2018", "durability": "8"},
    {"id": "2", "name": "Laser cutter", "manufacturer": "Trotec", "year_of_purchase": "2016", "durability": "5"},
    {"id": "3", "name": "Laptop", "manufacturer": "Lenovo", "year_of_purchase": "2021", "durability": "4"},
]


def test_the_fields_are_the_ones_the_company_asked_for() -> None:
    """Five fields, and id is the first of them."""
    assert inventory.FIELDS == ["id", "name", "manufacturer", "year_of_purchase", "durability"], (
        f"inventory.FIELDS is {inventory.FIELDS}."
    )


def test_load_reads_the_departments_own_file(monkeypatch, tmp_path: Path) -> None:
    """inventory.load() reads data/inventory.csv, and nothing else reads it."""
    monkeypatch.chdir(ROOT)
    records = inventory.load()
    assert records, "data/inventory.csv came back empty; it ships with three items in it."
    assert sorted(records[0]) == sorted(inventory.FIELDS), (
        f"the first item came back as {records[0]}, whose fields are not inventory.FIELDS."
    )


def test_not_expired_keeps_what_is_still_good() -> None:
    """An item bought in 2018 that lasts 8 years is still good in 2026."""
    good = inventory.not_expired(ITEMS, 2026)
    assert [record["id"] for record in good] == ["1"], (
        f"in 2026 the items still good are {[record.get('id') for record in good]}. The rivet gun "
        "was bought in 2018 and lasts 8 years, so it is good until 2026; the other two have gone."
    )


def test_not_expired_counts_the_last_year_as_still_good() -> None:
    """The year it runs out in is the last year it is good, not the first year it is not."""
    good = inventory.not_expired(ITEMS, 2025)
    assert [record["id"] for record in good] == ["1", "3"], (
        f"in 2025 the items still good are {[record.get('id') for record in good]}; the rivet gun "
        "(good to 2026) and the laptop (good to 2025) both are."
    )


def test_not_expired_gives_back_nothing_when_everything_has_gone() -> None:
    """Far enough into the future, nothing is left. That is an empty list, not an error."""
    assert inventory.not_expired(ITEMS, 2099) == [], (
        "by 2099 every one of these has run out, so the answer is an empty list."
    )
