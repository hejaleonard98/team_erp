"""The shared layer: one record is a dict, one department's data is a list of dicts.

Build this first. Every department is a thin layer over it, so nothing else works until it does.
"""

import csv
from pathlib import Path

import data_manager

FIELDS = ["id", "name", "price"]
A = {"id": "1", "name": "hammer", "price": "900"}
B = {"id": "2", "name": "saw", "price": "1200"}


def test_save_writes_a_header_row_and_one_row_per_record(tmp_path: Path) -> None:
    """The file says what its columns are, and then holds the records under them."""
    path = tmp_path / "things.csv"
    data_manager.write_table(path, [A, B], FIELDS)
    assert path.exists(), (
        f"save() left no file at {path.name}. Open the path for writing and write the records "
        "into it; csv.DictWriter does the writing."
    )
    lines = path.read_text().splitlines()
    assert lines[0].split(",") == FIELDS, (
        f"the first line of the file is {lines[0]!r}; it should name the fields: "
        f"{','.join(FIELDS)}. csv.DictWriter writes it with writer.writeheader()."
    )
    assert len(lines) == 3, f"two records and a header should be three lines; the file has {len(lines)}."


def test_load_gives_back_what_save_wrote(tmp_path: Path) -> None:
    """Round trip: write two records, read them back, get the same two records."""
    path = tmp_path / "things.csv"
    data_manager.write_table(path, [A, B], FIELDS)
    assert data_manager.read_table(path) == [A, B], (
        f"the records came back as {data_manager.read_table(path)}. Every value in a record is "
        "text, because a CSV file holds text: csv.DictReader gives you that already."
    )


def test_load_of_a_file_that_is_not_there_is_no_records(tmp_path: Path) -> None:
    """A department nobody has saved yet has no file, and that is not an error."""
    assert data_manager.read_table(tmp_path / "nothing.csv") == [], (
        "loading a file that does not exist should give back an empty list, not raise."
    )


def test_load_skips_a_row_that_is_missing_a_field(tmp_path: Path) -> None:
    """A half written row is not a record. The rows around it still are."""
    path = tmp_path / "things.csv"
    path.write_text("id,name,price\n1,hammer,900\n2,saw\n3,drill,4500\n")
    records = data_manager.read_table(path)
    assert [record["id"] for record in records] == ["1", "3"], (
        f"the records came back as {[record.get('id') for record in records]}. The middle row has "
        "no price, so it is not a record; the two around it are."
    )


def test_find_gives_back_the_record_with_that_id() -> None:
    """Looking something up by id is done in one place, not in five."""
    records = [dict(A), dict(B)]
    assert data_manager.find(records, "2") == B, "find should give back the record whose id is 2."
    assert data_manager.find(records, "9") is None, (
        "find should give back None when no record has that id, not raise and not an empty dict."
    )


def test_add_puts_a_record_in_and_gives_the_records_back() -> None:
    """add grows the list it was given, and hands it back so it can be used straight away."""
    records: list[dict] = []
    given_back = data_manager.add(records, dict(A))
    assert given_back == [A], f"add gave back {given_back}; it should hold the record that went in."
    assert records == [A], "add should put the record into the list it was given, not into a copy."


def test_remove_takes_one_record_out_and_leaves_the_rest() -> None:
    """Removing by id takes exactly one record out."""
    records = [dict(A), dict(B)]
    data_manager.remove(records, "1")
    assert records == [B], f"after removing 1 the records are {records}; only 2 should be left."


def test_remove_of_an_id_that_is_not_there_changes_nothing() -> None:
    """A typo at the menu is not a reason to lose data or to crash."""
    records = [dict(A), dict(B)]
    data_manager.remove(records, "9")
    assert records == [A, B], "removing an id that is not there should leave the records alone."


def test_update_changes_the_fields_it_is_given_and_no_others() -> None:
    """An update is a change to some fields, not a new record."""
    records = [dict(A), dict(B)]
    data_manager.update(records, "1", {"price": "950"})
    assert records[0] == {"id": "1", "name": "hammer", "price": "950"}, (
        f"after updating the price the record is {records[0]}; the name and the id should be as "
        "they were."
    )


def test_update_of_an_id_that_is_not_there_changes_nothing() -> None:
    """The same again: an id nobody has is not an error."""
    records = [dict(A), dict(B)]
    data_manager.update(records, "9", {"price": "1"})
    assert records == [A, B], "updating an id that is not there should leave the records alone."


def test_next_id_is_one_more_than_the_biggest_in_use() -> None:
    """Two records must never have the same id, so the program hands them out."""
    assert data_manager.next_id([]) == "1", "the first record of an empty department gets the id 1."
    assert data_manager.next_id([dict(A), dict(B)]) == "3", (
        f"with ids 1 and 2 in use, next_id gave {data_manager.next_id([dict(A), dict(B)])!r}; 3 is free."
    )
    assert isinstance(data_manager.next_id([]), str), (
        "next_id gives back text, like every other value in a record."
    )


def test_a_saved_file_can_be_read_by_anything_that_reads_csv(tmp_path: Path) -> None:
    """The file is a real CSV file, not something only this program understands."""
    path = tmp_path / "things.csv"
    data_manager.write_table(path, [A, B], FIELDS)
    assert path.exists(), f"save() left no file at {path.name}."
    with path.open(newline="") as file:
        rows = list(csv.DictReader(file))
    assert rows == [A, B], f"csv.DictReader read the saved file as {rows}."
