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
