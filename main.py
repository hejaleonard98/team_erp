"""The dispatch: which department, then which of its operations.

Every department offers the same seven operations under the same names, so this file does not know or
care which one it is talking to. It looks a department up by its name and hands it on. The one
operation that differs between them is "report", and that is the department's own business.
"""

from pathlib import Path

import accounting
import crm
import data_manager
import hr
import inventory
import sales
import ui

TEAM_FILE = Path("TEAM")
OPERATIONS = ["list", "add", "remove", "update", "report"]

#: Every department by name, in the order a team builds them.
DEPARTMENTS = {
    "inventory": inventory,
    "sales": sales,
    "hr": hr,
    "accounting": accounting,
    "crm": crm,
}


def team_size() -> int:
    """How many people are on this team. The file TEAM holds one whole number, 3 to 5."""
    text = TEAM_FILE.read_text().strip()
    if not text.isdigit():
        raise ValueError(f"TEAM must hold one whole number, like 3. It holds: {text!r}")
    return int(text)


def department_names() -> list[str]:
    """The departments this team builds. Three of them, and one more for each extra person."""
    return list(DEPARTMENTS)[: max(3, min(5, team_size()))]


def ask_for_record(department) -> dict:
    """Ask for every field of a record. The id is not asked for; it is given out."""
    record = {}
    for field in department.FIELDS:
        if field == "id":
            continue
        record[field] = ui.ask(f"{field}?")
    return record


def run_operation(department, records: list[dict], operation: str) -> list[dict]:
    """Do one thing to one department's records and give the records back."""
    if operation == "list":
        department.show(records)
    elif operation == "add":
        record = ask_for_record(department)
        record["id"] = data_manager.next_id(records)
        department.add(records, record)
        department.save(records)
        ui.print_message(f"added {record['id']}")
    elif operation == "remove":
        record_id = ui.ask("Which id?")
        if data_manager.find(records, record_id) is None:
            ui.print_error(f"there is no {record_id} here.")
        else:
            department.remove(records, record_id)
            department.save(records)
            ui.print_message(f"removed {record_id}")
    elif operation == "update":
        record_id = ui.ask("Which id?")
        if data_manager.find(records, record_id) is None:
            ui.print_error(f"there is no {record_id} here.")
        else:
            department.update(records, record_id, ask_for_record(department))
            department.save(records)
            ui.print_message(f"updated {record_id}")
    elif operation == "report":
        department.report(records)
    return records


def run_department(name: str) -> None:
    """One department's menu, until whoever is using it goes back."""
    department = DEPARTMENTS[name]
    records = department.load()
    while True:
        ui.print_menu(department.TITLE, OPERATIONS)
        operation = ui.get_choice(OPERATIONS)
        if operation is None:
            return
        records = run_operation(department, records, operation)


def main() -> None:
    """The top menu: which department."""
    names = department_names()
    while True:
        ui.print_menu("Company", names)
        name = ui.get_choice(names)
        if name is None:
            ui.print_message("bye")
            return
        run_department(name)


if __name__ == "__main__":
    main()
