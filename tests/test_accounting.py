"""Accounting: money in, money out, and which year was the good one.

This department joins the project at four people. With three, these tests are skipped.
"""

import accounting
from helpers import ROOT

ENTRIES = [
    {"id": "1", "date": "2024-03-04", "type": "in", "amount": "4200"},
    {"id": "2", "date": "2024-07-19", "type": "out", "amount": "1500"},
    {"id": "3", "date": "2025-02-11", "type": "in", "amount": "3100"},
    {"id": "4", "date": "2025-05-30", "type": "out", "amount": "900"},
    {"id": "5", "date": "2025-11-02", "type": "in", "amount": "2400"},
]


def test_the_fields_are_the_ones_the_company_asked_for() -> None:
    """Four fields, and id is the first of them. The type field is "in" or "out"."""
    assert accounting.FIELDS == ["id", "date", "type", "amount"], (
        f"accounting.FIELDS is {accounting.FIELDS}."
    )


def test_load_reads_the_departments_own_file(monkeypatch) -> None:
    """accounting.load() reads data/accounting.csv, and nothing else reads it."""
    monkeypatch.chdir(ROOT)
    assert accounting.load(), "data/accounting.csv came back empty; it ships with six entries."


def test_the_profit_of_a_year_is_what_came_in_less_what_went_out() -> None:
    """2024 took 4200 and paid out 1500, so it made 2700."""
    profits = accounting.profit_by_year(ENTRIES)
    assert profits == {2024: 2700, 2025: 4600}, (
        f"the years came out as {profits}. An entry's year is the first four characters of its "
        'date; an entry of type "out" takes away rather than adds.'
    )


def test_the_best_year_is_the_one_that_made_the_most() -> None:
    """2025 made 4600 and 2024 made 2700."""
    assert accounting.best_year(ENTRIES) == 2025, (
        f"best_year gave {accounting.best_year(ENTRIES)!r}. 2025 made 4600 and 2024 made 2700, "
        "so the answer is the year 2025, as a number."
    )


def test_there_is_no_best_year_when_there_are_no_entries() -> None:
    """Nothing to go on is None, not a guess."""
    assert accounting.best_year([]) is None, "with no entries, best_year should give back None."


def test_the_average_is_across_the_years_that_have_entries() -> None:
    """2700 and 4600 over two years is 3650.0. A year nobody wrote anything in is not a year."""
    assert accounting.average_profit(ENTRIES) == 3650.0, (
        f"average_profit gave {accounting.average_profit(ENTRIES)}. 2700 and 4600 come to 7300, "
        "over the 2 years that have entries: 3650.0."
    )
    assert accounting.average_profit([]) == 0.0, (
        "with no entries, average_profit should give back 0.0 rather than divide by zero."
    )
