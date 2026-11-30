"""The shared layer: everything the person at the keyboard sees goes through ui.py."""

import builtins

import pytest

import ui

FIELDS = ["id", "name", "price"]
RECORDS = [
    {"id": "1", "name": "hammer", "price": "900"},
    {"id": "2", "name": "circular saw", "price": "12000"},
]


def test_print_table_shows_the_field_names_and_every_value(capsys: pytest.CaptureFixture) -> None:
    """A table names its columns across the top and holds every value underneath."""
    ui.print_table(RECORDS, FIELDS)
    printed = capsys.readouterr().out
    for field in FIELDS:
        assert field in printed, f"the table has no {field!r} column:\n{printed}"
    for record in RECORDS:
        for value in record.values():
            assert value in printed, f"the table does not show {value!r}:\n{printed}"


def test_print_table_lines_the_columns_up(capsys: pytest.CaptureFixture) -> None:
    """A table is a table because the columns line up, whatever is in them."""
    ui.print_table(RECORDS, FIELDS)
    lines = capsys.readouterr().out.splitlines()
    widths = {len(line) for line in lines}
    assert len(widths) == 1, (
        f"the table's lines are {sorted(widths)} characters long, so the columns do not line up. "
        "Work out how wide each column has to be first: it is the longest thing in it, which may "
        "be the field name.\n" + "\n".join(lines)
    )


def test_print_table_of_no_records_still_shows_the_columns(capsys: pytest.CaptureFixture) -> None:
    """An empty department shows an empty table, not nothing at all."""
    ui.print_table([], FIELDS)
    printed = capsys.readouterr().out
    for field in FIELDS:
        assert field in printed, f"an empty table should still name its columns:\n{printed}"


def test_print_menu_numbers_the_options(capsys: pytest.CaptureFixture) -> None:
    """Whoever is at the keyboard types a number, so the numbers have to be on the screen."""
    ui.print_menu("Inventory", ["list", "add"])
    printed = capsys.readouterr().out
    assert "Inventory" in printed, f"the menu does not say what it is a menu of:\n{printed}"
    assert "1" in printed and "list" in printed, f"the first option is not numbered 1:\n{printed}"
    assert "2" in printed and "add" in printed, f"the second option is not numbered 2:\n{printed}"


def test_print_message_and_print_error_both_show_the_text(capsys: pytest.CaptureFixture) -> None:
    """Both say what happened."""
    ui.print_message("saved")
    ui.print_error("saved")
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 2, (
        f"print_message and print_error printed {len(lines)} line(s) between them; each of them "
        "prints the text it was given, on one line."
    )
    assert all("saved" in line for line in lines), f"the text did not come through:\n{lines}"
    assert lines[0] != lines[1], (
        "print_message and print_error printed exactly the same line. Something has to tell the "
        "two apart, or nobody can see that anything went wrong."
    )


def test_ask_gives_back_the_answer_without_the_spaces(monkeypatch: pytest.MonkeyPatch) -> None:
    """Everybody hits the space bar sometimes; that is not part of the answer."""
    monkeypatch.setattr(builtins, "input", lambda prompt="": "  2  ")
    assert ui.ask("Which one?") == "2", (
        f"ask gave back {ui.ask('Which one?')!r}. Take the spaces off the ends with .strip()."
    )


def test_get_choice_gives_back_the_option_chosen_and_none_for_zero(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A number picks the option at that place on the menu; 0 means go back."""
    answers = iter(["2", "0"])
    monkeypatch.setattr(builtins, "input", lambda prompt="": next(answers))
    options = ["list", "add", "remove"]
    assert ui.get_choice(options) == "add", (
        "typing 2 should give back the second option on the menu, as a string, not the number. "
        "The menu is numbered from 1; the list is counted from 0."
    )
    assert ui.get_choice(options) is None, (
        "typing 0 should give back None: there is nothing to do, go back up a menu."
    )


def test_get_choice_asks_again_when_the_answer_is_not_on_the_menu(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """Typing 9 on a menu of two is a slip, not a reason to stop or to crash."""
    answers = iter(["9", "banana", "1"])
    monkeypatch.setattr(builtins, "input", lambda prompt="": next(answers))
    assert ui.get_choice(["list", "add"]) == "list", (
        "get_choice should say the answer is not on the menu and ask again, until it gets one "
        "that is."
    )
    printed = capsys.readouterr().out
    assert "9" in printed, f"nothing told the user that 9 was not on the menu:\n{printed}"
