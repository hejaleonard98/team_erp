"""CRM: the customers, who is subscribed, and who is behind an address.

This department joins the project at five people. With fewer, these tests are skipped.
"""

import crm
from helpers import ROOT

CUSTOMERS = [
    {"id": "1", "name": "Anna Kovacs", "email": "anna@example.com", "subscribed": "yes"},
    {"id": "2", "name": "Bela Nagy", "email": "bela@example.com", "subscribed": "no"},
    {"id": "3", "name": "Cecilia Toth", "email": "cecilia@example.com", "subscribed": "yes"},
]


def test_the_fields_are_the_ones_the_company_asked_for() -> None:
    """Four fields, and id is the first of them. The subscribed field is "yes" or "no"."""
    assert crm.FIELDS == ["id", "name", "email", "subscribed"], f"crm.FIELDS is {crm.FIELDS}."


def test_load_reads_the_departments_own_file(monkeypatch) -> None:
    """crm.load() reads data/crm.csv, and nothing else reads it."""
    monkeypatch.chdir(ROOT)
    assert crm.load(), "data/crm.csv came back empty; it ships with five customers in it."


def test_the_subscribed_are_counted_not_listed() -> None:
    """Two of these three said yes."""
    assert crm.subscribed_count(CUSTOMERS) == 2, (
        f"subscribed_count gave {crm.subscribed_count(CUSTOMERS)}. Two of the three have "
        '"yes" in the subscribed field, and the answer is how many, not which.'
    )
    assert crm.subscribed_count([]) == 0, "with no customers, nobody is subscribed: 0."


def test_an_address_gives_back_the_id_behind_it() -> None:
    """The id, as text, the way every other value in a record is text."""
    assert crm.id_for_email(CUSTOMERS, "cecilia@example.com") == "3", (
        f"id_for_email gave {crm.id_for_email(CUSTOMERS, 'cecilia@example.com')!r}; Cecilia is "
        "customer 3."
    )


def test_an_address_nobody_has_gives_back_nothing() -> None:
    """Not found is None: no error, no empty string, nothing invented."""
    assert crm.id_for_email(CUSTOMERS, "nobody@example.com") is None, (
        "nobody is at that address, so id_for_email should give back None."
    )
