# Purpose: Lab 1B starter file students fill in: create, read, update and
#   delete rows in a CSV file of gear-library items.
# Lab 1B: Data in Plain Files
# Full instructions: see the Lab 1B page on the course site.
#
# The gear library keeps its catalog in items.csv, one row per item:
#     item_id,name,category
# load_items() and save_items() are written for you. Fill in the other
# five functions. Keep the names and parameters exactly as they are
# (check_my_work.py calls them by name).
import csv

FIELDS = ["item_id", "name", "category"]


def load_items(path):
    """Read every item from the CSV file at `path`.

    Returns:
        A list of dicts, one per row, like
        {"item_id": "T01", "name": "Two-person tent", "category": "tent"}.
    """
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_items(path, items):
    """Overwrite the CSV file at `path` with `items` (a list of dicts)."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(items)


def find_item(path, item_id):
    """READ: return the item dict whose item_id matches, or None."""
    raise NotImplementedError("find_item isn't written yet")


def add_item(path, item_id, name, category):
    """CREATE: add a new item and return True.

    If an item with this item_id already exists, change nothing and
    return False (two items must never share an id).
    """
    raise NotImplementedError("add_item isn't written yet")


def update_item_name(path, item_id, new_name):
    """UPDATE: rename the matching item and return True.

    Return False (and change nothing) if no item has that id.
    """
    raise NotImplementedError("update_item_name isn't written yet")


def delete_item(path, item_id):
    """DELETE: remove the matching item and return True.

    Return False (and change nothing) if no item has that id.
    """
    raise NotImplementedError("delete_item isn't written yet")


def items_in_category(path, category):
    """Return the NAMES of every item in `category`, in file order."""
    raise NotImplementedError("items_in_category isn't written yet")


# Part C: say it in your own words. Replace this comment with two or
# three sentences: which of these five functions would break first if
# two volunteers ran this program on the same file at the same moment,
# and why?
