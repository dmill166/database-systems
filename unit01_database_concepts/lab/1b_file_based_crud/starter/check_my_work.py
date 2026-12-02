# Purpose: Self-check students run on their Lab 1B file; builds a fresh
#   practice CSV, calls each CRUD function, and prints PASS or exactly
#   what to fix.
"""Lab 1B self-check.

Keep this file in the SAME folder as your lab_1b.py, then run it from a
terminal in that folder:

    python3 check_my_work.py      (Windows users type python instead)

It never touches your own items.csv: every check builds a fresh copy in
a temporary folder.

(Course staff note: the checks are plain test_ functions, so this same
file runs under pytest unchanged. It MUST fail on the untouched starter;
the course repo's integrity scan enforces that.)
"""
import csv
import tempfile
from pathlib import Path

STARTER = "lab_1b"

SEED = [
    {"item_id": "A1", "name": "Trekking poles", "category": "hiking"},
    {"item_id": "A2", "name": "Headlamp", "category": "lighting"},
    {"item_id": "A3", "name": "Day pack", "category": "hiking"},
    {"item_id": "A4", "name": "Lantern", "category": "lighting"},
]

_IMPORT_ERROR = None
try:
    student = __import__(STARTER)
except Exception as e:  # missing file, syntax error, crash while running
    student = None
    _IMPORT_ERROR = e


def _fresh_csv():
    """Write the seed rows to a new temporary CSV and return its path."""
    folder = Path(tempfile.mkdtemp())
    path = folder / "items.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item_id", "name",
                                               "category"])
        writer.writeheader()
        writer.writerows(SEED)
    return path


def _rows(path):
    """Read a CSV back as a list of dicts (independent of the student)."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _call(name, *args):
    """Call the student's function `name`, with friendly failures."""
    assert student is not None, (
        f"I couldn't load {STARTER}.py at all: {_IMPORT_ERROR!r}. Make "
        f"sure {STARTER}.py is in this same folder and runs on its own."
    )
    assert hasattr(student, name), (
        f"I couldn't find a function named {name}. Keep the names exactly "
        "as the starter file has them."
    )
    try:
        return getattr(student, name)(*args)
    except NotImplementedError:
        raise AssertionError(f"{name} isn't written yet.")
    except Exception as e:
        raise AssertionError(f"{name} crashed: {e!r}")


def test_find_item():
    """find_item returns the matching row, or None."""
    path = _fresh_csv()
    got = _call("find_item", path, "A2")
    assert isinstance(got, dict) and got.get("name") == "Headlamp", (
        f"find_item(path, 'A2') returned {got!r}; expected the Headlamp "
        "row as a dict."
    )
    missing = _call("find_item", path, "ZZ")
    assert missing is None, (
        f"find_item for an id that isn't there returned {missing!r}; it "
        "should return None."
    )


def test_add_item():
    """add_item appends a new row and refuses a duplicate id."""
    path = _fresh_csv()
    ok = _call("add_item", path, "A5", "Rain shell", "clothing")
    rows = _rows(path)
    assert ok is True and len(rows) == 5 and rows[-1]["item_id"] == "A5", (
        "Adding a new id should return True and put one new row at the "
        f"end of the file. Got return value {ok!r} and {len(rows)} rows."
    )
    dup = _call("add_item", path, "A1", "Another pole", "hiking")
    assert dup is False and len(_rows(path)) == 5, (
        "Adding an id that already exists (A1) should return False and "
        "leave the file unchanged; two items must never share an id."
    )


def test_update_item_name():
    """update_item_name renames one row and reports missing ids."""
    path = _fresh_csv()
    ok = _call("update_item_name", path, "A3", "Summit pack")
    rows = {r["item_id"]: r for r in _rows(path)}
    assert ok is True and rows["A3"]["name"] == "Summit pack", (
        "update_item_name(path, 'A3', 'Summit pack') should rename A3 "
        f"and return True. A3 is now {rows['A3']!r}; returned {ok!r}."
    )
    assert rows["A1"]["name"] == "Trekking poles", (
        "Renaming A3 changed another row too. Only the matching row "
        "should change."
    )
    missing = _call("update_item_name", path, "ZZ", "Nothing")
    assert missing is False, (
        "Renaming an id that isn't there should return False."
    )


def test_delete_item():
    """delete_item removes exactly one row and reports missing ids."""
    path = _fresh_csv()
    ok = _call("delete_item", path, "A2")
    ids = [r["item_id"] for r in _rows(path)]
    assert ok is True and ids == ["A1", "A3", "A4"], (
        "delete_item(path, 'A2') should remove only A2 and return True. "
        f"The ids left are {ids}; returned {ok!r}."
    )
    missing = _call("delete_item", path, "ZZ")
    assert missing is False and len(_rows(path)) == 3, (
        "Deleting an id that isn't there should return False and change "
        "nothing."
    )


def test_items_in_category():
    """items_in_category lists matching names in file order."""
    path = _fresh_csv()
    got = _call("items_in_category", path, "lighting")
    assert got == ["Headlamp", "Lantern"], (
        f"items_in_category(path, 'lighting') returned {got!r}; expected "
        "['Headlamp', 'Lantern'] (names, in file order)."
    )
    none = _call("items_in_category", path, "boating")
    assert none == [], (
        f"A category with no items should give an empty list, not {none!r}."
    )


def _main():
    """Run every check with friendly PASS/FAIL output.

    Returns:
        0 when every check passes, 1 otherwise (used as the exit code).
    """
    checks = [test_find_item, test_add_item, test_update_item_name,
              test_delete_item, test_items_in_category]
    passed = 0
    print("-" * 60)
    for check in checks:
        name = check.__name__.replace("test_", "").replace("_", " ")
        try:
            check()
        except AssertionError as e:
            print(f"FAIL  {name}\n      -> {e}")
        else:
            print(f"PASS  {name}")
            passed += 1
    print("-" * 60)
    if passed == len(checks):
        print(f"All {passed} checks pass. You're done with the code part!")
        return 0
    print(
        f"{passed} of {len(checks)} checks pass. Read the FAIL messages "
        "above, fix, and run me again."
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(_main())
