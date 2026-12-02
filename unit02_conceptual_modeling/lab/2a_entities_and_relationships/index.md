---
title: "Lab 2A: Entities & Relationships"
---

# Lab 2A: Entities & Relationships

<!-- purpose: Lab 2A (in class): model a bouldering gym's walls, routes and setters as a crow's foot E/R diagram in Mermaid, with a checker that grades each relationship. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + lab prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and credit"
    First full model: entities, keys, two one-to-many relationships, one with required participation. Completion credit; pairs welcome. [FILL: alignment line from the outcomes map.]

By the end, you've turned a short description into an E/R diagram, written as text, that a checker can read.

Nothing here is graded on correctness; labs are practice. Getting stuck is normal, and it's what the room (and office hours) are for.

## The description

Summit Hall is a bouldering gym that keeps track of its routes.

- The gym has several walls. For each wall it records an id, a name (like "The Cave"), and its height in meters.
- Each route is set on exactly one wall. Walls get stripped and reset, so for a few days a wall can hold no routes at all.
- For each route, the gym records an id, a difficulty grade, the hold color, and the date it was set.
- Every route is set by exactly one setter. The gym only lists someone as a setter once they've set at least one route.
- For each setter, it records an id and a name.

## Part A: Entities, attributes, keys

Download [`lab_2a.mmd`](starter/lab_2a.mmd) and complete the three entity blocks, using **exactly** these names:

| Entity | Required attributes |
|---|---|
| `WALL` | `wall_id`, `wall_name`, `height_m` |
| `ROUTE` | `route_id`, `grade`, `color`, `date_set` |
| `SETTER` | `setter_id`, `setter_name` |

Mark each entity's key with `PK`.

## Part B: Relationships, from both sides

For each pair that's related, write down both questions and both answers before you draw anything: "For ONE wall, how many routes?" and "For ONE route, how many walls?" Then add the relationship lines.

## Part C: Say it in your own words

Add a comment line (starting with `%%`) at the bottom of your file: which symbol in your diagram records the rule "someone only counts as a setter once they've set a route"?


## Check your diagram

Keep [`check_my_work.py`](starter/check_my_work.py) in the same folder as your `lab_2a.mmd` and run it:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`. Labs are practice, so this checker tells you whether each relationship matches the story. Paste your file into [mermaid.live](https://mermaid.live) any time to see it drawn.

## Done looks like

- [ ] Every line of `check_my_work.py` says **PASS**.
- [ ] You can say, for each relationship, the question you asked from each side.
- [ ] Enrolled in a section? Turn in per your section's instructions. Self-learning? All the boxes above checked *is* done.

<!-- /author_status -->
