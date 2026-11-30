"""Runs only the tests of the departments this team builds.

The file TEAM holds one whole number: how many people are on the team. Three people build
inventory, sales and HR. A fourth brings accounting, a fifth brings CRM. The tests of a
department that has not joined yet are skipped, and the summary says why.
"""

from pathlib import Path

import pytest

ROOT = Path(__file__).parent

JOINS_AT = {"test_accounting": 4, "test_crm": 5}


def team_size() -> int:
    """Read the number in the TEAM file."""
    text = (ROOT / "TEAM").read_text().strip()
    if not text.isdigit():
        raise pytest.UsageError(f"TEAM must hold one whole number, like 3. It holds: {text!r}")
    return int(text)


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Skip every test of a department that joins a bigger team than this one."""
    size = team_size()
    for item in items:
        joins_at = JOINS_AT.get(item.path.stem)
        if joins_at is not None and joins_at > size:
            item.add_marker(
                pytest.mark.skip(
                    reason=f"{item.path.stem[5:]} joins at {joins_at} people. TEAM is {size}."
                )
            )
