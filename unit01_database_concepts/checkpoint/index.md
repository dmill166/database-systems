---
title: "Homework 1: Rules by Hand"
---

# Homework 1: Rules by Hand

<!-- purpose: Homework 1 (graded): enforce a lending library's rules by hand across three related CSV files, then reflect on which rules a DBMS would enforce instead. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + homework prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and grading"
    Code part autograded (public self-check here; a hidden check runs the same rules on different data). Reflection graded by rubric. [FILL: alignment line from the outcomes map.]

In Lab 1B you kept one file. Real systems keep related data, and the rules that matter span files: a loan must point at a real item and a real member, and an item can't be out twice. This homework has you enforce those rules yourself, so that in Unit 3 you'll recognize exactly what a database's constraints do for you. Dates live on the [schedule](../../syllabus/schedule.md), never on this page.

Everything you need comes from [the Unit 1 lesson](../index.md) and [Lab 1B](../lab/1b_file_based_crud/index.md).

## The data

Three files in one folder ([`items.csv`](starter/items.csv), [`members.csv`](starter/members.csv), [`loans.csv`](starter/loans.csv)). A loan is **open** while its `returned` field is empty.

```text
loan_id,item_id,member_id,checked_out,returned
L1,T01,M1,2027-01-04,2027-01-11
L2,S02,M2,2027-01-09,
```

## The task

Start from [`checkpoint_1.py`](starter/checkpoint_1.py) and fill in four functions, keeping their names and parameters exactly:

| Function | Returns | The rules |
|---|---|---|
| `checkout(data_dir, loan_id, item_id, member_id, day)` | `True` or `False` | Refuse (and change nothing) if the item or member doesn't exist, the `loan_id` is taken, or the item is on an open loan |
| `return_item(data_dir, item_id, day)` | `True` or `False` | Close the item's open loan; `False` if it has none |
| `items_on_loan_to(data_dir, member_id)` | list of names | Open loans only; item **names**, sorted A to Z |
| `delete_member(data_dir, member_id)` | `True` or `False` | Refuse if the member doesn't exist or has an open loan |

Then answer the three questions in [`reflection.md`](starter/reflection.md).

!!! note "AI and this homework"
    Use AI to study the ideas. The code and the reflection you submit are entirely your own work. See the syllabus for the full policy.

## Check your own work first

Download the checker too: **[`check_my_work.py`](starter/check_my_work.py)**. Keep it in the same folder as your `checkpoint_1.py` and run it:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`. **Every line should say PASS before you submit.** Your code is also checked against different practice data after you submit, so make each rule work in general, not just for these rows.

## Getting the files & turning it in

- Save all six starter files in one folder.
- **Enrolled in a section?** Submit `checkpoint_1.py` and `reflection.md` through your section's learning platform.
- **Self-learning?** When every line says **PASS** and your reflection is written, you've completed Homework 1.

## FAQ

??? faq "A check says my checkout returned True for an item that's already out. But I check for that!"
    Check *which* loans count. Only an **open** loan (an empty `returned` field) blocks an item; a returned loan doesn't. Print the loans you're comparing against and look at their `returned` values.

??? faq "Why do my functions have to reload the files every time?"
    Because another volunteer might have changed them since you last looked. Hold that thought: it's exactly the problem a DBMS solves in Unit 7.

<!-- /author_status -->
