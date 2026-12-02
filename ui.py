"""The shared layer: everything the person at the keyboard sees.

Nothing else in the project prints or asks. A department works out an answer and hands it to one
of these; that is why every table in the program looks the same.

Build this first, with data_manager.py. `tests/test_ui.py` says what each of these has to do.
"""


def print_table(rows: list[dict], fields: list[str]) -> None:
    # Claude help used
    """The records as a table, the field names across the top, the columns lined up."""
    widths = {}
    for field in fields:
        widths[field] = len(field)
        for row in rows:
            widths[field] = max(widths[field], len(str(row[field])))
    for field in fields:
        print(f"{field:{widths[field]}}", end=" ")
    print()
    for row in rows:
        for field in fields:
            print(f"{str(row[field]):{widths[field]}}", end=" ")
        print()
    return None


# print_table(
#     [
#         {"id": 1, "name": "Anna", "year": 2002},
#         {"id": 1, "name": "Marcell", "year": 1998},
#     ],
#     ["id", "name", "year"],
# )


def print_menu(title: str, options: list[str]) -> None:
    """A title and the things that can be chosen, numbered from 1, and 0 to go back."""
    print()
    print(title)
    print()
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")
    print("0. Go Back")
    return None


# print_menu("game_exp", ["start", "stop", "next"])


def get_choice(options: list[str]) -> str | None:
    """Which option was chosen, or None for 0. Asks again until the answer is on the menu."""
    while True:
        choice = ask("Choose an option: ")
        if not choice.isdigit():
            print("Please enter a digit")
            continue
        if choice == "0":
            return None
        if int(choice) > len(options) or int(choice) < 0:
            print(f"{choice} is not on the menu.")
            continue
        return options[int(choice) - 1]


# print(get_choice(["start", "stop", "next"]))


def print_message(text: str) -> None:
    """Something went as it should."""
    print(text)
    return None


def print_error(text: str) -> None:
    """Something did not."""
    print("Error: ", text)
    return None


def ask(question: str) -> str:
    """Ask one question and give back the answer, without the spaces round it."""
    ask = input(question).strip()
    return ask
