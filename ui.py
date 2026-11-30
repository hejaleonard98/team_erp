"""The shared layer: everything the person at the keyboard sees.

Nothing else in the project prints or asks. A department works out an answer and hands it to one
of these; that is why every table in the program looks the same.

Build this first, with data_manager.py. `tests/test_ui.py` says what each of these has to do.
"""


def print_table(rows: list[dict], fields: list[str]) -> None:
    """The records as a table, the field names across the top, the columns lined up."""
    return None


def print_menu(title: str, options: list[str]) -> None:
    """A title and the things that can be chosen, numbered from 1, and 0 to go back."""
    return None


def get_choice(options: list[str]) -> str | None:
    """Which option was chosen, or None for 0. Asks again until the answer is on the menu."""
    return None


def print_message(text: str) -> None:
    """Something went as it should."""
    return None


def print_error(text: str) -> None:
    """Something did not."""
    return None


def ask(question: str) -> str:
    """Ask one question and give back the answer, without the spaces round it."""
    return ""
