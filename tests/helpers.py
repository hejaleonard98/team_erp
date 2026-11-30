"""Shared pieces the tests use, and which departments this team is building."""

from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"

ALL_DEPARTMENTS = ["inventory", "sales", "hr", "accounting", "crm"]

# every department offers these, whatever it keeps
OPERATIONS = ["load", "save", "show", "add", "remove", "update", "report"]

# and these, so the dispatch and the tests know what it is
CONSTANTS = ["TITLE", "PATH", "FIELDS"]


def team_size() -> int:
    """How many people are on this team. The file TEAM holds one whole number, 3 to 5."""
    return int((ROOT / "TEAM").read_text().strip())


# three people build the first three; a fourth brings accounting, a fifth brings CRM
DEPARTMENTS = ALL_DEPARTMENTS[: max(3, min(5, team_size()))]
