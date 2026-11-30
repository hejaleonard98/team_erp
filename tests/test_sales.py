"""Sales: what was sold, which sale brought the most, and what a sale is worth on average."""

from pathlib import Path

import sales
from helpers import ROOT

SALES = [
    {"id": "1", "title": "Starter kit", "price": "120", "date": "2026-01-14"},
    {"id": "2", "title": "Service plan", "price": "450", "date": "2026-02-03"},
    {"id": "3", "title": "Spare blade", "price": "60", "date": "2026-02-27"},
]


def test_the_fields_are_the_ones_the_company_asked_for() -> None:
    """Four fields, and id is the first of them."""
    assert sales.FIELDS == ["id", "title", "price", "date"], f"sales.FIELDS is {sales.FIELDS}."


def test_load_reads_the_departments_own_file(monkeypatch) -> None:
    """sales.load() reads data/sales.csv, and nothing else reads it."""
    monkeypatch.chdir(ROOT)
    records = sales.load()
    assert records, "data/sales.csv came back empty; it ships with five sales in it."


def test_the_biggest_sale_is_the_one_that_brought_the_most() -> None:
    """The whole record comes back, not the price on its own: somebody wants to know which it was."""
    biggest = sales.biggest_sale(SALES)
    assert biggest == SALES[1], (
        f"the biggest sale came back as {biggest}. The service plan at 450 is the most of the "
        "three, and the answer is that whole record, so its title can be printed."
    )


def test_there_is_no_biggest_sale_when_nothing_has_been_sold() -> None:
    """Nothing sold is not an error, and it is not a made up record either."""
    assert sales.biggest_sale([]) is None, (
        "with no sales, biggest_sale should give back None. Something has to say 'there is no "
        "answer', and None is how Python says it."
    )


def test_the_average_price_is_the_takings_over_the_sales() -> None:
    """120, 450 and 60 come to 630, over three sales."""
    assert sales.average_price(SALES) == 210.0, (
        f"average_price gave {sales.average_price(SALES)}. 120 + 450 + 60 is 630, over 3 sales, "
        "which is 210.0. The prices are text in the records; turn them into numbers first."
    )


def test_the_average_price_of_no_sales_is_zero() -> None:
    """Dividing by no sales at all would stop the program, and nobody wants that from a menu."""
    assert sales.average_price([]) == 0.0, (
        "with no sales, average_price should give back 0.0 rather than divide by zero."
    )
