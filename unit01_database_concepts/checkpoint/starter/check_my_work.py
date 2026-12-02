# Purpose: Self-check students run on their Homework 1 file; builds a fresh
#   practice library in a temporary folder, exercises each rule, and
#   prints PASS or exactly what to fix.
"""Homework 1 self-check.

Keep this file in the SAME folder as your checkpoint_1.py, then run it
from a terminal in that folder:

    python3 check_my_work.py      (Windows users type python instead)

It never touches your own CSV files: every check builds a fresh library
in a temporary folder. Passing here means your code follows the rules on
this practice data; your submission is also checked against other data,
so handle the rules in general, not just these rows.

(Course staff note: the checks are plain test_ functions, so this same
file runs under pytest unchanged. It MUST fail on the untouched starter;
the course repo's integrity scan enforces that.)
"""
import csv
import tempfile
from pathlib import Path

STARTER = "checkpoint_1"

ITEMS = [
    ("C1", "Canoe", "boating"),
    ("C2", "Kayak", "boating"),
    ("H1", "Hammock", "camping"),
    ("H2", "Air mattress", "camping"),
]
MEMBERS = [
    ("N1", "Ada Brooks", "ada@example.org"),
    ("N2", "Luis Ortega", "luis@example.org"),
]
LOANS = [
    ("X1", "C1", "N1", "2027-02-01", "2027-02-03"),
    ("X2", "H1", "N1", "2027-02-02", ""),
]

_IMPORT_ERROR = None
try:
    student = __import__(STARTER)
except Exception as e:  # missing file, syntax error, crash while running
    student = None
    _IMPORT_ERROR = e


def _write(folder, name, header, rows):
    """Write one CSV file of the practice library."""
    with open(folder / name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def _fresh_library():
    """Build the three practice CSV files in a new temporary folder."""
    folder = Path(tempfile.mkdtemp())
    _write(folder, "items.csv", ["item_id", "name", "category"], ITEMS)
    _write(folder, "members.csv", ["member_id", "name", "email"], MEMBERS)
    _write(folder, "loans.csv", ["loan_id", "item_id", "member_id",
                                 "checked_out", "returned"], LOANS)
    return folder


def _rows(folder, name):
    """Read a practice CSV back (independent of the student's code)."""
    with open(folder / name, newline="", encoding="utf-8") as f:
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


def test_checkout_happy_path():
    """checkout records a new open loan."""
    lib = _fresh_library()
    ok = _call("checkout", lib, "X3", "C2", "N2", "2027-02-05")
    loans = _rows(lib, "loans.csv")
    assert ok is True and len(loans) == 3, (
        "Checking out an available item to a real member should return "
        f"True and add one loan row. Returned {ok!r}; loans.csv now has "
        f"{len(loans)} rows."
    )
    new = loans[-1]
    assert (new["item_id"], new["member_id"], new["returned"]) == (
        "C2", "N2", ""), (
        f"The new loan row is {new!r}; it should be for C2 and N2, with an "
        "empty returned field (the loan is open)."
    )


def test_checkout_rules():
    """checkout refuses every rule-breaking request and changes nothing."""
    cases = [
        (("X3", "ZZ", "N2", "2027-02-05"), "an item that doesn't exist"),
        (("X3", "C2", "ZZ", "2027-02-05"), "a member who doesn't exist"),
        (("X1", "C2", "N2", "2027-02-05"), "a loan_id that's already used"),
        (("X3", "H1", "N2", "2027-02-05"), "an item that's already out"),
    ]
    for args, why in cases:
        lib = _fresh_library()
        ok = _call("checkout", lib, *args)
        assert ok is False and len(_rows(lib, "loans.csv")) == 2, (
            f"checkout{args} uses {why}: it should return False and leave "
            f"loans.csv unchanged. It returned {ok!r}."
        )


def test_returned_items_can_go_out_again():
    """An item whose loan was returned is available again."""
    lib = _fresh_library()
    ok = _call("checkout", lib, "X3", "C1", "N2", "2027-02-05")
    assert ok is True, (
        "C1's only loan was returned, so it's available; checkout should "
        "return True. Only an OPEN loan (empty returned) blocks an item."
    )


def test_return_item():
    """return_item closes the open loan, and only that one."""
    lib = _fresh_library()
    ok = _call("return_item", lib, "H1", "2027-02-06")
    loans = {r["loan_id"]: r for r in _rows(lib, "loans.csv")}
    assert ok is True and loans["X2"]["returned"] == "2027-02-06", (
        "return_item(lib, 'H1', '2027-02-06') should set loan X2's "
        f"returned field and return True. X2 is now {loans['X2']!r}."
    )
    again = _call("return_item", lib, "C2", "2027-02-06")
    assert again is False, (
        "C2 has no open loan, so return_item should return False."
    )


def test_items_on_loan_to():
    """items_on_loan_to lists open loans only, as names, A to Z."""
    lib = _fresh_library()
    _call("checkout", lib, "X3", "C2", "N1", "2027-02-05")
    got = _call("items_on_loan_to", lib, "N1")
    assert got == ["Hammock", "Kayak"], (
        f"items_on_loan_to(lib, 'N1') returned {got!r}; expected "
        "['Hammock', 'Kayak']: item NAMES (not ids), open loans only "
        "(the returned canoe doesn't count), sorted A to Z."
    )


def test_delete_member():
    """delete_member refuses members with open loans."""
    lib = _fresh_library()
    blocked = _call("delete_member", lib, "N1")
    assert blocked is False and len(_rows(lib, "members.csv")) == 2, (
        "N1 still has the hammock out, so delete_member should return "
        "False and leave members.csv unchanged."
    )
    ok = _call("delete_member", lib, "N2")
    ids = [r["member_id"] for r in _rows(lib, "members.csv")]
    assert ok is True and ids == ["N1"], (
        "N2 has no open loans, so delete_member should remove N2 and "
        f"return True. members left: {ids}; returned {ok!r}."
    )


def _main():
    """Run every check with friendly PASS/FAIL output.

    Returns:
        0 when every check passes, 1 otherwise (used as the exit code).
    """
    checks = [test_checkout_happy_path, test_checkout_rules,
              test_returned_items_can_go_out_again, test_return_item,
              test_items_on_loan_to, test_delete_member]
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
        print(f"All {passed} checks pass. Now answer the reflection "
              "questions, then submit.")
        return 0
    print(
        f"{passed} of {len(checks)} checks pass. Read the FAIL messages "
        "above, fix, and run me again."
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(_main())
