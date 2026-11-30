"""HR: the people, and the ages. The answers are lists, because two people can be level."""

import hr
from helpers import ROOT

PEOPLE = [
    {"id": "1", "name": "Anna Kovacs", "year_of_birth": "1988"},
    {"id": "2", "name": "Bela Nagy", "year_of_birth": "1975"},
    {"id": "3", "name": "Cecilia Toth", "year_of_birth": "1993"},
    {"id": "4", "name": "Daniel Szabo", "year_of_birth": "1975"},
]


def test_the_fields_are_the_ones_the_company_asked_for() -> None:
    """Three fields, and id is the first of them."""
    assert hr.FIELDS == ["id", "name", "year_of_birth"], f"hr.FIELDS is {hr.FIELDS}."


def test_load_reads_the_departments_own_file(monkeypatch) -> None:
    """hr.load() reads data/hr.csv, and nothing else reads it."""
    monkeypatch.chdir(ROOT)
    assert hr.load(), "data/hr.csv came back empty; it ships with five people in it."


def test_the_oldest_is_everyone_born_in_the_earliest_year() -> None:
    """Two people were born in 1975. Both of them are the oldest."""
    oldest = hr.oldest(PEOPLE)
    assert [record["id"] for record in oldest] == ["2", "4"], (
        f"the oldest came back as {[record.get('id') for record in oldest]}. Two people were born "
        "in 1975 and neither of them is more oldest than the other, so both come back."
    )


def test_the_youngest_is_everyone_born_in_the_latest_year() -> None:
    """One person here, but still in a list: the same answer shape either way."""
    youngest = hr.youngest(PEOPLE)
    assert [record["id"] for record in youngest] == ["3"], (
        f"the youngest came back as {[record.get('id') for record in youngest]}."
    )
    assert isinstance(youngest, list), (
        "youngest gives back a list even when only one person is in it. Whoever calls it should "
        "not have to ask which of two shapes they got."
    )


def test_nobody_at_all_is_an_empty_list() -> None:
    """An empty department answers, it does not raise."""
    assert hr.oldest([]) == [], "with nobody here, the oldest is an empty list."
    assert hr.youngest([]) == [], "with nobody here, the youngest is an empty list."


def test_the_average_age_is_worked_out_in_a_year_somebody_names() -> None:
    """In 2026 they are 38, 51, 33 and 51: 173 over four people."""
    assert hr.average_age(PEOPLE, 2026) == 43.25, (
        f"average_age in 2026 gave {hr.average_age(PEOPLE, 2026)}. The ages are 38, 51, 33 and "
        "51, which come to 173, over 4 people: 43.25."
    )


def test_the_average_age_of_nobody_is_zero() -> None:
    """Again: no dividing by nobody."""
    assert hr.average_age([], 2026) == 0.0, (
        "with nobody here, average_age should give back 0.0 rather than divide by zero."
    )
