---
title: "Lab 1B: Data in Plain Files"
---

# Lab 1B: Data in Plain Files

<!-- purpose: Lab 1B (week 1, in class): build create/read/update/delete over a CSV file for a gear-lending library, then feel where plain files break; no-code variant for Path A. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + lab prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and credit"
    Motivates the DBMS by building one badly on purpose. Completion credit; pairs welcome. The self-check fails on the untouched starter. [FILL: alignment line from the outcomes map.]

By the end, you've built the four basic data operations (**c**reate, **r**ead, **u**pdate, **d**elete: CRUD) on a plain file, and you've seen with your own eyes which problems a database exists to solve.

Nothing here is graded on correctness; labs are practice. Getting stuck is normal, and it's what the room (and office hours) are for.

## The scenario

A community gear library lends tents, sleeping bags and stoves to members, free. Its catalog lives in one file, [`items.csv`](starter/items.csv):

```text
item_id,name,category
T01,Two-person tent,tent
T02,Four-person tent,tent
...
```

Two volunteers run the front desk, and both use the same program on the same file.

## Part A: Build CRUD on a file

Download the starter files into one folder: [`lab_1b.py`](starter/lab_1b.py), [`items.csv`](starter/items.csv) and the checker [`check_my_work.py`](starter/check_my_work.py).

1. Read `load_items` and `save_items`; they're written for you. Every function you write will load the whole file, change the list, and save the whole file back.
2. Fill in `find_item`, `add_item`, `update_item_name`, `delete_item` and `items_in_category`. Each one's docstring says exactly what it returns.
3. Run the checker after each function, not just at the end:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`.

## Part B: Break it on purpose

With a partner (or two terminals):

1. Both of you load the catalog at the same moment (run `python3 -i lab_1b.py`, then `items = load_items("items.csv")`).
2. Person 1 adds an item to their list and saves. Person 2 renames a different item in *their* list and saves.
3. Open `items.csv`. Whose change survived? Whose vanished?
4. Now try `items_in_category("items.csv", "Tent")` with a capital T. What came back, and is that what a person at the desk would expect?

## Part C: Say it in your own words

Replace the comment at the bottom of `lab_1b.py` with two or three sentences: which function broke first when two people used the file at once, and why?

## No-code version (Path A)

Not programming yet? Do the same experiment by hand. Open `items.csv` in a text editor (not a spreadsheet app, which may reformat it) and perform each operation following the rules in the starter's docstrings: find T02, add a new item, try to add a second `T01`, rename S01, delete P02. Then do Part B with a partner using two copies of the file that you each edit and then merge back into one. Write down every rule you had to remember yourself; that list is exactly what Unit 1 says a DBMS enforces for you.

## Done looks like

- [ ] Code path: every line of `check_my_work.py` says **PASS**. No-code path: all five operations done by hand, with your list of rules.
- [ ] You ran the two-person experiment and know whose change vanished.
- [ ] Your two or three sentences are in `lab_1b.py` (or your notes).
- [ ] Enrolled in a section? Turn in per your section's instructions. Self-learning? All the boxes above checked *is* done.

<!-- /author_status -->
