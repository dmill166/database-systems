---
title: "Lab 2B: Weak & Associative Entities"
---

# Lab 2B: Weak & Associative Entities

<!-- purpose: Lab 2B (in class): model a community theater with a weak entity (performances) and an associative entity (castings) in Mermaid crow's foot notation. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + lab prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and credit"
    Weak entity with an identifying relationship; many-to-many resolved by an associative entity with its own attribute. Completion credit; pairs welcome. [FILL: alignment line from the outcomes map.]

By the end, you've modeled an entity that can't stand on its own and a many-to-many relationship that carries its own facts.

Nothing here is graded on correctness; labs are practice. Getting stuck is normal, and it's what the room (and office hours) are for.

## The description

The Larkspur Players are a community theater.

- Each production has an id, a title, and the season year.
- A production is staged as one or more performances. A performance is identified by its production *and* its date: two different productions can both play on March 3. Record each performance's date and curtain time.
- Actors are kept in a directory with an id and a name. Some actors in the directory haven't been cast in anything yet.
- A casting records that one actor plays one named role in one production. A production still in auditions may have no castings yet. Record the role's name.

## Part A: Entities

Download [`lab_2b.mmd`](starter/lab_2b.mmd) and use **exactly** these names:

| Entity | Required attributes |
|---|---|
| `PRODUCTION` | `production_id`, `title`, `season_year` |
| `PERFORMANCE` | `performance_date`, `curtain_time` |
| `ACTOR` | `actor_id`, `actor_name` |
| `CASTING` | `role_name` |

Every entity needs a `PK`. For `PERFORMANCE`, the date is only a *partial* key (unique within one production); mark it `PK` anyway. For `CASTING`, mark `role_name` `PK`, or use the parents' ids as a composite key (each marked `PK, FK`).

## Part B: The tricky relationships

1. `PERFORMANCE` can't be identified without its production. Which line style does that call for? (See the lesson's course convention.)
2. Actors and productions are many-to-many. Why can't `role_name` live on `ACTOR` or on `PRODUCTION`?

## Part C: Say it in your own words

Add a `%%` comment at the bottom: in one sentence, why is `CASTING` an entity and not just a line between `ACTOR` and `PRODUCTION`?


## Check your diagram

Keep [`check_my_work.py`](starter/check_my_work.py) in the same folder as your `lab_2b.mmd` and run it:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`. Labs are practice, so this checker tells you whether each relationship matches the story. Paste your file into [mermaid.live](https://mermaid.live) any time to see it drawn.

## Done looks like

- [ ] Every line of `check_my_work.py` says **PASS**.
- [ ] You can say, for each relationship, the question you asked from each side.
- [ ] Enrolled in a section? Turn in per your section's instructions. Self-learning? All the boxes above checked *is* done.

<!-- /author_status -->
