# Purpose: Homework 1 starter file students fill in: enforce a lending
#   library's rules by hand across three related CSV files.
# Homework 1: Rules by Hand
# Full instructions: see the Homework 1 page on the course site.
#
# The gear library now keeps three files in one folder (data_dir):
#     items.csv    item_id,name,category
#     members.csv  member_id,name,email
#     loans.csv    loan_id,item_id,member_id,checked_out,returned
# A loan is OPEN while its "returned" field is empty.
#
# read_rows() and write_rows() are written for you. Fill in the four
# functions below; keep their names and parameters exactly as they are.
import csv
from pathlib import Path

LOAN_FIELDS = ["loan_id", "item_id", "member_id", "checked_out",
               "returned"]
MEMBER_FIELDS = ["member_id", "name", "email"]


def read_rows(data_dir, filename):
    """Read data_dir/filename and return its rows as a list of dicts."""
    with open(Path(data_dir) / filename, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(data_dir, filename, rows, fields):
    """Overwrite data_dir/filename with `rows`, columns in `fields` order."""
    with open(Path(data_dir) / filename, "w", newline="",
              encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def checkout(data_dir, loan_id, item_id, member_id, day):
    """Record a new OPEN loan and return True, if every rule holds.

    Return False and change nothing if ANY of these is true:
      * no item has this item_id
      * no member has this member_id
      * a loan with this loan_id already exists
      * the item is already out on an open loan
    """
    raise NotImplementedError("checkout isn't written yet")


def return_item(data_dir, item_id, day):
    """Close the item's open loan by setting returned to `day`.

    Return True if an open loan was closed, False if the item had none.
    """
    raise NotImplementedError("return_item isn't written yet")


def items_on_loan_to(data_dir, member_id):
    """Return the NAMES of items the member has on open loans, A to Z."""
    raise NotImplementedError("items_on_loan_to isn't written yet")


def delete_member(data_dir, member_id):
    """Remove the member and return True.

    Return False and change nothing if the member doesn't exist or
    still has any open loan.
    """
    raise NotImplementedError("delete_member isn't written yet")
