---
title: "Homework 2: Food Bank Network"
---

# Homework 2: Food Bank Network

<!-- purpose: Homework 2 (graded): model a regional food bank network (donations, warehouses, deliveries, volunteer shifts, warehouse managers) as a Mermaid crow's foot E/R diagram. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + homework prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and grading"
    The public self-check proves completeness only (entities, keys, attributes, everything connected). Each relationship's cardinality, participation and line style is graded by a hidden check after submission. [FILL: alignment line from the outcomes map.]

Your first real-sized model: seven entities, an associative entity, and two different relationships between the same pair of entities. Dates live on the [schedule](../../../syllabus/schedule.md), never on this page.

Everything you need comes from [the Unit 2 lesson](../../index.md) and Labs 2A to 2C.

## The requirements

The Front Range Food Network moves donated food from warehouses to partner agencies.

1. Donors give donations. Donors are only recorded when they first give, so every donor has at least one donation, and each donation comes from exactly one donor. Record each donor's id and name, and each donation's id, the date it was received, and its weight in kilograms.
2. Each donation is received at exactly one warehouse. A newly opened warehouse may not have received any donations yet. Record each warehouse's id and city.
3. A delivery carries food from exactly one warehouse to exactly one partner agency. A warehouse may not have shipped any deliveries yet, and an agency may not have received any yet. Record each delivery's id and date delivered, and each agency's id and name.
4. Volunteers work shifts. A shift is one volunteer working at one warehouse on one date, and records the hours worked. Volunteers can sign up before working any shift, and a warehouse may have no shifts recorded yet. Record each volunteer's id and name.
5. Every warehouse is managed by exactly one volunteer. A volunteer manages at most one warehouse, and most manage none.

## The task

Start from [`checkpoint_2a.mmd`](starter/checkpoint_2a.mmd) and draw the model as a Mermaid `erDiagram`, using **exactly** these entity and attribute names (add more attributes if you like):

| Entity | Required attributes |
|---|---|
| `DONOR` | `donor_id`, `donor_name` |
| `DONATION` | `donation_id`, `received_on`, `weight_kg` |
| `WAREHOUSE` | `warehouse_id`, `city` |
| `PARTNER_AGENCY` | `agency_id`, `agency_name` |
| `DELIVERY` | `delivery_id`, `delivered_on` |
| `VOLUNTEER` | `volunteer_id`, `volunteer_name` |
| `SHIFT` | `shift_date`, `hours` |

- Mark every entity's key with `PK`. A weak entity's partial key gets `PK`; an associative entity may use its parents' ids as a composite key (each marked `PK, FK`).
- Draw every relationship the requirements describe, with both ends' symbols chosen from the requirements, not from habit.
- Use a solid line (`--`) for any identifying relationship; elsewhere either line style is fine.

!!! note "AI and this homework"
    Use AI to study modeling. The diagram you submit is entirely your own work. See the syllabus for the full policy.

## Check your own work first

Keep [`check_my_work.py`](starter/check_my_work.py) in the same folder as your `checkpoint_2a.mmd` and run it:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`. **This checker only proves your diagram is complete and readable.** Whether each relationship's cardinality is right is graded after you submit; reading the requirements closely is the homework. Paste your file into [mermaid.live](https://mermaid.live) to see it drawn.

## Getting the files & turning it in

- **Enrolled in a section?** Submit `checkpoint_2a.mmd` through your section's learning platform.
- **Self-learning?** When the checker says **PASS** and you've checked every numbered requirement against your diagram, you've completed Homework 2.

## FAQ

??? faq "The checker passes. Does that mean I'll get full credit?"
    No: it means your diagram is complete. Go requirement by requirement and ask each relationship's two questions from both sides. Every requirement maps to at least one symbol in your diagram.

??? faq "VOLUNTEER and WAREHOUSE are already connected through SHIFT. Do I need another line?"
    Read requirement 5 again. Working a shift and managing a warehouse are different facts with different rules, so they're different relationships.

<!-- /author_status -->
