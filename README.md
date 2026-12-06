# The company

Five departments, one program. Every department is one file at the top of this repository, beside
`main.py`, `ui.py`, `data_manager.py` and the `data/` folder its CSV lives in. There are no packages
and no `__init__.py`: `import inventory` works because `inventory.py` is right there.

`main.py` and the data files came with the project. `data_manager.py`, `ui.py` and the five
departments have the right names and give back nothing. `tests/` came with the project too: it
says what each of them has to do, and it fails until they do it.

## The rule

**No department's code opens another department's file, and no department imports another
department.** Anything two departments both need lives in the shared layer — `data_manager.py` for
the records, `ui.py` for the screen — where it is written once. `tests/test_the_rule.py` checks it.

## Run it

```
uv sync
uv run main.py
```

## Run the tests

```
uv run pytest
```

`TEAM` holds one whole number: how many people are on the team. Three build inventory, sales and
HR; a fourth brings accounting, a fifth brings CRM. The tests of a department that has not joined
yet are skipped, and the summary says so.

The first `uv sync` downloads Python and pytest. You only need it once per project.

## The team

Three people built this.

| Who   | Files                              |
| ----- | ---------------------------------- |
| Leo   | `ui.py`, `inventory.py`            |
| Viki  | `data_manager.py`, `sales.py`      |
| Jenö  | `hr.py`                            |

Each person stays inside their own files and the shared layer (see the rule above).

## What each file does

Every department file has the same shape: `TITLE`, `PATH` (its CSV), `FIELDS` (its columns), and
the functions `load`, `save`, `show`, `add`, `remove`, `update` and `report`. `main.py` calls
them by those names. A record is a dict, and every value in it is text, because that is what a
CSV holds.

### `data_manager.py` (Viki), the shared layer for records

The only file that opens a CSV. The departments call it.

- `read_table(path)`: reads a CSV into a list of dicts with `csv.DictReader`. A missing file
  gives `[]`. A row with an empty value is skipped, and a message says which line.
- `write_table(path, rows, fields)`: writes the header, then every row, with `csv.DictWriter`.
  The whole file is rewritten each time.
- `find`, `add`, `remove`, `update`: look up, append, delete or change a record by id. They
  compare ids as numbers (`int(...)`), so `"3"` and `"03"` are the same id.
- `next_id(rows)`: the biggest id in use plus one, as text.

### `ui.py` (Leo), the shared layer for the screen

The only file that prints menus or asks questions.

- `print_table(rows, fields)`: works out the widest value in each column, then prints the
  header and rows lined up.
- `print_menu(title, options)`: prints the options numbered from 1, and `0. Go Back`.
- `get_choice(options)`: asks until the answer is a number on the menu. Gives back the option,
  or `None` for 0.
- `ask(question)`: `input()` with the spaces trimmed off.
- `print_message(text)` and `print_error(text)`: a normal line, and a line that starts with
  `Error:`.

### `inventory.py` (Leo): things the company owns

Fields: `id, name, manufacturer, year_of_purchase, durability`.

- `load`, `save`, `show` hand the work to `data_manager` and `ui`. `add`, `remove` and `update`
  change the list by id.
- `not_expired(records, year)`: keeps an item when `year_of_purchase + durability >= year`.
  An item bought in 2018 that lasts 8 years is still good in 2026. A row with a bad number
  prints an error and is skipped.
- `report`: asks for a year and prints the items that are still good then.

### `sales.py` (Viki): what was sold

Fields: `id, title, price, date`. `add`, `remove` and `update` pass straight on to
`data_manager`.

- `biggest_sale(records)`: the record with the highest price, or `None` when there are no sales.
- `average_price(records)`: the sum of the prices divided by the number of sales, or `0.0`.
- `report`: prints both.

### `hr.py` (Jenö): the people

Fields: `id, name, year_of_birth`. `show` prints its own aligned rows.

- `oldest(records)` and `youngest(records)`: everyone with the earliest or latest birth year.
  They give a list, because two people can share a year.
- `average_age(records, year)`: the average of `year - year_of_birth`, or `0.0` for nobody.
- `report`: prints the youngest and the oldest. It does not call `average_age` yet, although
  its docstring says it should.

## Type checking with mypy

Python does not check types when it runs. If a function says it gives back a `list` and it
really gives back `None`, Python only finds out when the program crashes. `mypy` reads the code
without running it and tells you about those mismatches before they happen. The type hints in
the code (`def load() -> list[dict]:`) are what it checks against.

Run it:

```
uv run mypy .
```

The last line is the summary: `Success: no issues found`, or `Found N errors in M files`. Each
error above it names a file, a line, and what does not match, for example:

```
hr.py:25: error: Incompatible return value type (got "list[dict[str, str]] | None", expected "list[dict[Any, Any]]")
```

That means: on line 25 of `hr.py` the function promises a list, but the value it returns might
be `None`.

**Where we are now:** the tests pass (`54 passed, 11 skipped`), but `mypy .` still reports 13
errors in `data_manager.py`, `sales.py`, `inventory.py`, `hr.py` and `tests/test_data_manager.py`.
Most of them come from one place: `data_manager.read_table` is typed as possibly returning
`None`, and the departments pass that on. Fixing that in the shared layer (Viki's file) will
clear most of them. Each person fixes the rest in their own file. The `tests/` folder is
read-only: if mypy complains there, fix the program, not the test.

mypy is not part of the GitHub check yet; only `pytest` runs there. Run it yourself before you
open a pull request.
