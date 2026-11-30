"""The one rule of this project, as a test.

No department's code may open another department's file, and no department may import another
department. Anything two departments both need belongs in the shared layer - data_manager.py for
the records, ui.py for the screen - where it is written once.

That is not a style preference. It is what lets five people work on five files at once without
waiting for each other, and what stops one department's change breaking another's.
"""

import ast
from pathlib import Path

import pytest

from helpers import CONSTANTS, DEPARTMENTS, OPERATIONS, ROOT

SHARED = ["data_manager", "ui"]


def imported_names(path: Path) -> list[str]:
    """Every module a file imports, by name."""
    names: list[str] = []
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            names.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.append(node.module.split(".")[0])
    return names


@pytest.mark.parametrize("name", DEPARTMENTS)
def test_a_department_does_not_import_another_department(name: str) -> None:
    """Five files, five people, no waiting."""
    others = [other for other in DEPARTMENTS if other != name]
    imported = imported_names(ROOT / f"{name}.py")
    clashes = [other for other in others if other in imported]
    assert not clashes, (
        f"{name}.py imports {clashes}. A department never reaches into another one. If both of "
        f"them need the same thing, it belongs in {' or '.join(SHARED)}.py, written once."
    )


@pytest.mark.parametrize("name", DEPARTMENTS)
def test_a_department_only_names_its_own_file(name: str) -> None:
    """One department, one CSV file. Nobody reads anybody else's."""
    source = (ROOT / f"{name}.py").read_text()
    for other in DEPARTMENTS:
        if other == name:
            continue
        assert f"data/{other}.csv" not in source, (
            f"{name}.py names data/{other}.csv. Ask that department for what you need through "
            "its own functions; do not open its file."
        )


@pytest.mark.parametrize("name", DEPARTMENTS)
def test_every_department_offers_the_same_operations(name: str) -> None:
    """The dispatch in main.py talks to all of them the same way, so all of them answer the same."""
    module = __import__(name)
    for operation in OPERATIONS:
        assert callable(getattr(module, operation, None)), (
            f"{name}.py has no {operation}(). Every department offers the same seven: "
            f"{', '.join(OPERATIONS)}. Only report() differs between them."
        )
    for constant in CONSTANTS:
        assert getattr(module, constant, None), (
            f"{name}.py has no {constant}. The dispatch reads it to know what the department is."
        )


def test_the_shared_layer_does_not_know_about_any_department() -> None:
    """data_manager.py and ui.py are underneath everything: they know nothing about what is above."""
    for shared in SHARED:
        imported = imported_names(ROOT / f"{shared}.py")
        clashes = [name for name in DEPARTMENTS if name in imported]
        assert not clashes, (
            f"{shared}.py imports {clashes}. The shared layer is what the departments are built "
            "on; it cannot be built on them as well."
        )


@pytest.mark.parametrize("name", DEPARTMENTS)
def test_a_department_lives_in_one_file_at_the_top(name: str) -> None:
    """Flat: one .py per department, beside main.py. No folders, no __init__.py, no sys.path."""
    assert (ROOT / f"{name}.py").exists(), f"{name}.py is not next to main.py."
    assert not (ROOT / "__init__.py").exists(), (
        "there is an __init__.py here. This project is flat on purpose: import inventory works "
        "from the project root, and nothing has to be packaged for it to."
    )
    assert "sys.path" not in (ROOT / f"{name}.py").read_text(), (
        f"{name}.py touches sys.path. Nothing here needs to: every module is already beside "
        "main.py."
    )


@pytest.mark.parametrize("name", DEPARTMENTS)
def test_a_department_never_opens_a_file_itself(name: str) -> None:
    """The only two open( in the program are in data_manager.py.

    A department says where its file is, with PATH, and what is in it, with FIELDS. Reading and
    writing is somebody else's job. That is what makes five departments one program rather than
    five programs that happen to share a folder.
    """
    source = (ROOT / f"{name}.py").read_text()
    assert "open(" not in source, (
        f"{name}.py calls open(). Hand PATH and FIELDS to data_manager.read_table and "
        "data_manager.write_table instead; they are written once and every department uses them."
    )
