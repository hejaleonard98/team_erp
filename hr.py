"""HR: the people, and how old they are.

This module reads and writes data/hr.csv and nothing else. It does not import another department,
and no other department imports it.

Every one of the functions below gives back nothing useful yet. `tests/test_hr.py` says what
each of them has to do, and so does the shared layer they are built on.
"""
import csv  # jeno
from pathlib import Path

import data_manager
import ui

TITLE = "HR"
PATH = Path("data/hr.csv")
FIELDS = ["id", "name", "year_of_birth"]

### ok ################################################################################
def load() -> list[dict]:
    """The people as they were left."""
    
    return data_manager.read_table(PATH)



    # try:
    #     with open(PATH, "r", encoding="utf-8", newline="") as file:
    #         reader = csv.DictReader(file)
    #         records = list(reader)
    #         return records
        
    # except FileNotFoundError:
    #     print(" the file not found! ")
    #     return []
    

# records = load()       # jeno
# for record in records:
#     print(f" {record["id"]} {record["name"]} {record["year_of_birth"]}")         # jeno



### ok ################################################################################
def save(records: list[dict]) -> None:
    """Write the people back."""

    data_manager.write_table(PATH, records, FIELDS)


    # with open(PATH, "w", encoding="utf-8", newline="") as file:
    #     writer = csv.DictWriter(file, fieldnames=FIELDS)
    #     writer.writeheader()
    #     writer.writerows(records)

    

### ok ################################################################################
def show(records: list[dict]) -> None:
    """The people as a table."""

    for record in records:                                                                    # jeno
        print(f" {record["id"]:<3} {record["name"]:<12} {record["year_of_birth"]:>10}")        # jeno
    
    
    return None

show(records)                                                                       # jeno

### ok ################################################################################
def add(records: list[dict], record: dict) -> list[dict]:
    """Put one person into the people."""
    
    records.append(record)
    return records

#add(records, record)

###################################################################################
def remove(records: list[dict], record_id: str) -> list[dict]:
    """Take the person with that id out of the people."""

    for record in records:
        if record["id"] == record_id:
            records.remove(record)
            break
    
    return records

###################################################################################
def update(records: list[dict], record_id: str, changes: dict) -> list[dict]:
    """Change some fields of the person with that id."""

    for record in records:
        if record["id"] == record_id:
            record.update(changes)
            break
            
    return records

###################################################################################
def oldest(records: list[dict]) -> list[dict]:
    """Everyone born in the earliest year there is. A list, because two people can be level."""

    if not records:
        return []
    
    oldest = int(records[0]["year_of_birth"])

    for record in records:
        if int(record["year_of_birth"]) < oldest:
            oldest = int(record["year_of_birth"])

    oldest_p = []

    for record in records:
        if int(record["year_of_birth"]) == oldest:
            oldest_p.append(record)
    
    return oldest_p

###################################################################################
def youngest(records: list[dict]) -> list[dict]:
    """Everyone born in the latest year there is. A list, because two people can be level."""

    if not records:
        return []

    youngest = int(records[0]["year_of_birth"])

    for record in records:
        if int(record["year_of_birth"]) > youngest:
            youngest = int(record["year_of_birth"])

    youngest_p = []
    
    for record in records:
        if int(record["year_of_birth"]) == youngest:
            youngest_p.append(record)
    
    return youngest_p



###################################################################################
def average_age(records: list[dict], year: int) -> float:
    """How old the people are on average in that year. Nobody averages to 0.0."""

    if not records:
        return 0.0

    total_age = 0

    for record in records:
        age = year - int(record["year_of_birth"])
        total_age += age

    average = total_age / len(records)

    return average
    
    



###################################################################################
def report(records: list[dict]) -> None:
    """Who is oldest, who is youngest, and the average age in a year somebody names."""

    print(youngest(records))
    print(oldest(records))

    
