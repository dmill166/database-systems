---
title: "Lab 2C: Reading Other Notations"
---

# Lab 2C: Reading Other Notations

<!-- purpose: Lab 2C (in class): translate a bike shop's UML class diagram into crow's foot notation, practicing the read-only notations the course teaches. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + lab prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and credit"
    Notation literacy: the same model read in UML, written in crow's foot. Chen is read in class from the lesson's examples. Completion credit; pairs welcome. [FILL: alignment line from the outcomes map.]

By the end, you've translated a model from UML into crow's foot without changing what it says.

Nothing here is graded on correctness; labs are practice. Getting stuck is normal, and it's what the room (and office hours) are for.

## The UML diagram

Spoke and Sprocket repairs bicycles. Its software designer drew this UML class diagram:

```mermaid
classDiagram
    accTitle: The bike shop as a UML class diagram
    accDescr: Four classes. Customer to Bike is 1 to 0..*, labeled owns. Bike to RepairOrder is 1 to 0..*, labeled needs. Mechanic to RepairOrder is 0..1 to 0..*, labeled works on, because an order can wait unassigned.
    class Customer {
        customer_id
        customer_name
        phone
    }
    class Bike {
        serial_number
        make
        model
    }
    class RepairOrder {
        order_id
        opened_on
        status
    }
    class Mechanic {
        mechanic_id
        mechanic_name
    }
    Customer "1" -- "0..*" Bike : owns
    Bike "1" -- "0..*" RepairOrder : needs
    Mechanic "0..1" -- "0..*" RepairOrder : works on
```

## Part A: Translate it

Download [`lab_2c.mmd`](starter/lab_2c.mmd) and write the same model in crow's foot, using **exactly** these names (UML's CamelCase becomes UPPER_SNAKE):

| Entity | Required attributes |
|---|---|
| `CUSTOMER` | `customer_id`, `customer_name`, `phone` |
| `BIKE` | `serial_number`, `make`, `model` |
| `REPAIR_ORDER` | `order_id`, `opened_on`, `status` |
| `MECHANIC` | `mechanic_id`, `mechanic_name` |

UML doesn't mark keys; choose each entity's `PK` yourself.

## Part B: Multiplicity to crow's feet

UML writes the multiplicity at the far end of the line: `"1" -- "0..*"` means one of the left class relates to zero or more of the right. Make a four-row table matching `0..1`, `1`, `0..*` and `1..*` to their crow's foot symbols before you translate.

## Part C: Say it in your own words

Add a `%%` comment at the bottom: which notation do you find easier to read, and what does the other one make clearer?


## Check your diagram

Keep [`check_my_work.py`](starter/check_my_work.py) in the same folder as your `lab_2c.mmd` and run it:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`. Labs are practice, so this checker tells you whether each relationship matches the story. Paste your file into [mermaid.live](https://mermaid.live) any time to see it drawn.

## Done looks like

- [ ] Every line of `check_my_work.py` says **PASS**.
- [ ] You can say, for each relationship, the question you asked from each side.
- [ ] Enrolled in a section? Turn in per your section's instructions. Self-learning? All the boxes above checked *is* done.

<!-- /author_status -->
