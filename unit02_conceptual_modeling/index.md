---
title: "Modeling Data Before You Build It"
---

# Modeling Data Before You Build It

<!-- purpose: Unit 2 lesson: conceptual modeling with entity-relationship diagrams in crow's foot notation (entities, attributes, keys, relationships, cardinality, participation, weak and associative entities), plus reading Chen and UML diagrams. -->

<!-- author_status: assistant-mechanical | section: For instructors note (alignment pending the outcomes map) -->
??? note "For instructors: outcome alignment"
    [FILL: alignment line from the outcomes map once it exists (expected: CS2023 DM Data Modeling, conceptual models; ABET SO 1 and 2).] Notation policy: concepts are graded; crow's foot (Mermaid `erDiagram`) is the working notation; Chen and UML are taught to read. *(Alignment only; not an accreditation claim. See the [disclaimers](https://dakotalearns.com/disclaimers/).)*
<!-- /author_status -->

<!-- author_status: dakota-voice-draft | section: Frame | source: DBS-U2-1 -->
[FILL: The frame, in Dakota's voice (DBS-U2-1). Beats: connect to Unit 1 (a DBMS enforces rules, but someone has to decide what the rules are); a model is the blueprint you argue over before pouring concrete; where skipping the model bit him on the job; send the reader in.]
<!-- /author_status -->

---

## What's in this unit (and what's not)

<!-- author_status: assistant-mechanical | section: Scope (from the unit scaffold) -->
- **Goal:** read a plain-language description of a business and draw an entity-relationship (E/R) diagram that captures its data and rules.
- **Covered:** entities, attributes and keys; relationships, cardinality and participation; weak entities; associative entities for many-to-many relationships; crow's foot notation written as Mermaid text; reading Chen and UML diagrams.
- **Not covered (and where it lives):** turning the diagram into tables and foreign keys (Unit 3); judging whether a design is free of redundancy (Unit 5); document-database modeling (Unit 8).
- **Prerequisites:** Unit 1. No programming.
<!-- /author_status -->

---

## What you'll be able to do

<!-- author_status: assistant-mechanical | section: Objectives -->
By the end of this lesson, you'll be able to:

1. **Pick out entities, attributes and keys** from a written description of a business.
2. **State each relationship's cardinality and participation** (one or many; optional or required) and draw it in crow's foot notation.
3. **Recognize when you need a weak entity** (identified through its owner) **or an associative entity** (to resolve a many-to-many relationship, especially one with its own attributes).
4. **Write an E/R diagram as Mermaid text** that renders, diffs in Git, and can be checked automatically.
5. **Read the same model in Chen or UML notation** and translate it into crow's foot.
<!-- /author_status -->

---

## Why model first

<!-- author_status: dakota-voice-draft | section: Core explanation (why model) | source: DBS-U2-3 -->
[FILL: Core explanation in Dakota's voice (DBS-U2-2 analogy, DBS-U2-3). Beats: a conceptual model describes what the data IS, not how it's stored; it's the cheapest place to find a mistake (an eraser vs a jackhammer); it's a conversation tool with people who will never read SQL; one model, many possible databases. Bold takeaway.]
<!-- /author_status -->

---

## Entities, attributes and keys

<!-- author_status: dakota-voice-draft | section: Core explanation (entities, attributes, keys) | source: DBS-U2-3 -->
[FILL: Core explanation in Dakota's voice (DBS-U2-3). Beats: an entity is a kind of thing the business keeps track of (nouns are candidates, not answers); an attribute is a fact about one of them; a key is the attribute (or set of attributes) that tells one apart from every other; why "name" is almost never a good key; naming conventions used in this course (UPPER_SNAKE entities, lower_snake attributes). Bold takeaway.]

In this course, an entity is written as a Mermaid block. Each line is a type, a name, and an optional key marker:

```mermaid
erDiagram
    accTitle: One entity with a primary key
    accDescr: A BRANCH entity with three attributes. branch_id is marked PK, the primary key; branch_name and city are ordinary attributes.
    BRANCH {
        int branch_id PK
        string branch_name
        string city
    }
```
<!-- /author_status -->

---

## Relationships and cardinality

<!-- author_status: dakota-voice-draft | section: Core explanation (relationships, cardinality, participation) | source: DBS-U2-3 -->
[FILL: Core explanation in Dakota's voice (DBS-U2-3, DBS-U2-5). Beats: a relationship is a verb between entities; ask the two questions, once from each side ("for ONE branch, how many copies?" and "for ONE copy, how many branches?"); maximum = one or many (cardinality); minimum = zero or one (participation: optional or required); the symbol sits next to the entity it counts. Bold takeaway: always ask from both sides.]

The four crow's foot ends, as Mermaid writes them (left side / right side of the line):

| Symbol (left / right) | Reads as | Minimum, maximum |
|---|---|---|
| `\|o` / `o\|` | zero or one | 0, 1 |
| `\|\|` / `\|\|` | exactly one | 1, 1 |
| `}o` / `o{` | zero or more | 0, many |
| `}\|` / `\|{` | one or more | 1, many |

```mermaid
erDiagram
    accTitle: A one-to-many relationship in crow's foot notation
    accDescr: BRANCH and BOOK_COPY are joined by a line labeled holds. At the BRANCH end, two bars mean exactly one branch per copy. At the BOOK_COPY end, a circle and a crow's foot mean each branch holds zero or more copies.
    BRANCH ||--o{ BOOK_COPY : "holds"
```

Read it from each side: each book copy is held by **exactly one** branch; each branch holds **zero or more** copies.
<!-- /author_status -->

---

## Weak and associative entities

<!-- author_status: dakota-voice-draft | section: Core explanation (weak and associative entities) | source: DBS-U2-3 -->
[FILL: Core explanation in Dakota's voice (DBS-U2-3, DBS-U2-4). Beats: a weak entity can't be identified on its own (seat 12 means nothing without the flight); its key is partial and borrows its owner's key; drawn with a solid (identifying) line, while ordinary relationships here use a dashed line or a solid one by the course convention below. Many-to-many: a student takes many courses and a course has many students; facts about the pairing itself (a grade) belong to neither side, so the pairing becomes its own associative entity with two one-to-many relationships. Bold takeaway.]

```mermaid
erDiagram
    accTitle: A many-to-many relationship resolved by an associative entity
    accDescr: MEMBER and BOOK_COPY are not linked directly. Instead each links to LOAN with a one-to-many relationship. Each loan has exactly one member and exactly one copy; a member or a copy can have zero or more loans. LOAN carries its own attributes, the date out and the date due.
    MEMBER ||--o{ LOAN : "borrows"
    BOOK_COPY ||--o{ LOAN : "is lent as"
    LOAN {
        int loan_id PK
        date date_out
        date date_due
    }
```

!!! note "Course convention: solid and dashed lines"
    In Mermaid, `--` draws a solid line (an **identifying** relationship) and `..` a dashed one (non-identifying). Use a solid line whenever the entity on the many side is weak, that is, identified through the other entity. For other relationships either line is accepted in this course, because the checker grades the concept, not the pen.
<!-- /author_status -->

---

## The same model in other notations

<!-- author_status: dakota-voice-draft | section: Core explanation (Chen and UML, read only) | source: DBS-U2-6 -->
[FILL: Short segment in Dakota's voice (DBS-U2-6). Beats: Chen notation (rectangles, diamonds for relationships, ovals for attributes; common in textbooks); UML class diagrams (multiplicities like 1 and 0..*; common in software design); you'll read both and translate them, and write crow's foot because it's what industry tools default to. Why this course grades the concept, not the notation.]

The library model from above, as a UML class diagram:

```mermaid
classDiagram
    accTitle: The library model as a UML class diagram
    accDescr: Two classes, Branch and BookCopy, joined by an association labeled holds. The multiplicity is 1 at the Branch end and 0..* at the BookCopy end, the UML way of saying each copy has exactly one branch and a branch holds zero or more copies.
    class Branch {
        branch_id
        branch_name
    }
    class BookCopy {
        copy_id
        acquired_on
    }
    Branch "1" -- "0..*" BookCopy : holds
```
<!-- /author_status -->

---

## Let's model one together

<!-- author_status: dakota-voice-draft | section: Worked example | becomes: assistant-shared once Dakota reviews -->
[FILL: One line in Dakota's voice setting up the example, and his narration of the thinking at each step.]

The description: *"A dog-walking service has walkers and clients' dogs. Every walk is done by one walker and includes one or more dogs; a dog can go on many walks. The service records when each walk started and, for each dog on a walk, whether it was dropped off early."*

1. **Nouns:** walker, dog, walk, client. (Client is mentioned but nothing is recorded about clients here, so it stays out for now.)
2. **Relationships, asked from both sides:** a walk has exactly one walker; a walker does zero or more walks. A walk has one or more dogs; a dog goes on zero or more walks: many-to-many.
3. **A fact about the pairing:** "dropped off early" belongs to one dog *on one walk*, so the many-to-many becomes an associative entity, `WALK_DOG`.

```mermaid
erDiagram
    accTitle: The dog-walking model
    accDescr: WALKER relates to WALK one to zero-or-more. WALK and DOG are linked through the associative entity WALK_DOG. Each WALK_DOG row has exactly one walk and exactly one dog; a walk has one or more WALK_DOG rows and a dog has zero or more. WALK_DOG records whether the dog was dropped off early.
    WALKER ||--o{ WALK : "does"
    WALK ||--|{ WALK_DOG : "includes"
    DOG ||--o{ WALK_DOG : "goes on"
    WALKER {
        int walker_id PK
        string walker_name
    }
    WALK {
        int walk_id PK
        timestamp started_at
    }
    DOG {
        int dog_id PK
        string dog_name
    }
    WALK_DOG {
        int walk_id PK, FK
        int dog_id PK, FK
        boolean dropped_early
    }
```

Notice the "one or more" on the walk side: a walk with no dogs isn't a walk. That single symbol is a business rule, written down where everyone can see it.
<!-- /author_status -->

---

## Check yourself

<!-- author_status: assistant-mechanical | section: Retrieval checks (quiz/parsons data, rendered by the site) -->
No grade; just retrieval. These score themselves, so be honest with your first answer.

```quiz
{
  "questions": [
    {
      "prompt": "In Mermaid, what does DEPARTMENT ||--o{ EMPLOYEE mean?",
      "hint": "The symbol next to each entity counts that entity.",
      "options": ["Each employee is in exactly one department; a department has zero or more employees", "Each department has exactly one employee", "Each employee is in zero or more departments", "Every department must have at least one employee"],
      "answer": "Each employee is in exactly one department; a department has zero or more employees",
      "explain": "The two bars sit at DEPARTMENT (exactly one department per employee); the circle and crow's foot sit at EMPLOYEE (zero or more employees per department)."
    },
    {
      "prompt": "A hotel tracks rooms by number, but room 204 exists in every one of its buildings. What kind of entity is ROOM?",
      "hint": "Can you identify a room without saying which building?",
      "options": ["A weak entity, identified through BUILDING", "An associative entity", "An attribute of BUILDING", "A strong entity with room_number as its key"],
      "answer": "A weak entity, identified through BUILDING",
      "explain": "Room number is only a partial key; it's unique within a building. The full key borrows the building's key, which is what makes ROOM weak."
    },
    {
      "prompt": "Students enroll in many sections and sections have many students. Where does the student's final grade belong?",
      "hint": "Is the grade a fact about the student, the section, or the pairing of the two?",
      "options": ["On an associative entity such as ENROLLMENT", "On STUDENT", "On SECTION", "Nowhere; grades can't be modeled"],
      "answer": "On an associative entity such as ENROLLMENT",
      "explain": "A grade describes one student in one section. That pairing becomes its own entity with two one-to-many relationships."
    }
  ]
}
```

```parsons
{
  "title": "Reading a description into a model",
  "prompt": "Put the modeling steps in the order this lesson uses them.",
  "lines": [
    "Underline the nouns and decide which are entities",
    "List each entity's attributes and choose its key",
    "Find the relationships (the verbs) between entities",
    "Ask each relationship's cardinality from both sides",
    "Turn any many-to-many with its own facts into an associative entity",
    "Check every business rule in the description against the diagram"
  ]
}
```
<!-- /author_status -->

---

## Your turn (practice)

<!-- author_status: dakota-voice-draft | section: Independent practice | becomes: assistant-shared once Dakota reviews -->
[FILL: one line in Dakota's voice framing the practice.] Model a small coffee shop's loyalty program in Mermaid: customers, punch cards, and purchases. Decide: can a customer hold more than one card? Does a purchase always belong to a card? Write your answers as cardinalities, then paste your diagram into [mermaid.live](https://mermaid.live) to see it.

*(This is the warm-up for [**Homework 2**](checkpoint/2a_food_bank/index.md).)*
<!-- /author_status -->

---

## Things people get wrong (FAQ)

<!-- author_status: dakota-voice-draft | section: Misconceptions & FAQ (Dakota seeds) | source: DBS-U2-4 | becomes: assistant-shared once Dakota reviews -->
??? faq "Every noun in the description is an entity, right?"
    [FILL: Dakota's answer (DBS-U2-4). Beats: nouns are candidates; some are attributes (a phone number), some are out of scope, some are the system itself.]

??? faq "Which end of the line does the symbol describe?"
    [FILL: Dakota's answer (DBS-U2-4). Beats: the symbol counts the entity it touches; read it as "for one of the OTHER, how many of THIS?"]

??? faq "Why not just draw foreign keys now?"
    [FILL: Dakota's answer. Beats: foreign keys are how the relational model implements a relationship (Unit 3); the conceptual model stays about the business so non-programmers can check it.]
<!-- /author_status -->

---

## Say it in your own words (communicate)

<!-- author_status: dakota-voice-draft | section: Communicate | source: DBS-U2-6 -->
[FILL: The communication rep, in Dakota's voice: explain to a friend who manages a small business why a many-to-many relationship with its own facts becomes a separate entity, using an example from their business, not one from this lesson.]
<!-- /author_status -->

---

## Key terms

<!-- author_status: assistant-mechanical | section: Key terms (vocab convention P12) -->
| Term | Plain-language meaning |
|---|---|
| **Entity** | A kind of thing the business keeps track of (MEMBER, BOOK_COPY) |
| **Attribute** | One fact about an entity (a member's name) |
| **Primary key (PK)** | The attribute or attributes that tell one instance apart from every other |
| **Relationship** | How two entities are connected, named with a verb |
| **Cardinality** | The maximum on each side of a relationship: one or many |
| **Participation** | The minimum on each side: optional (zero) or required (one) |
| **Weak entity** | An entity identified only together with its owner entity |
| **Associative entity** | An entity that represents a many-to-many pairing and holds facts about it |
| **Crow's foot notation** | The diagram style where a three-pronged "foot" marks the many side |

*(Durable terms also live in the site-wide [Glossary](https://dakotalearns.com/glossary/).)*
<!-- /author_status -->

---

## Summary & what's next

<!-- author_status: assistant-mechanical | section: Summary + spaced hooks -->
- Model what the data *is* before deciding how to store it.
- Entities have attributes and a key; relationships have a cardinality and a participation on each side, asked from both directions.
- Weak entities borrow their owner's key (solid line); many-to-many relationships with their own facts become associative entities.
- Crow's foot is the working notation; Chen and UML say the same things in different shapes.

**Next unit:** every entity becomes a table, every relationship becomes a foreign key, and you'll meet the algebra that every SQL query is built on.

!!! info "Coming up"
    [**Homework 2**](checkpoint/2a_food_bank/index.md) (food bank network) and [**Homework 3**](checkpoint/2b_esports_league/index.md) (esports league): model a real-sized description on your own.
<!-- /author_status -->

<!-- author_status: dakota-authored | section: Sign-off (Dakota's standard skeleton; customize the day if you like) -->
Thanks for taking the time to read along. Until the next time we learn something together, have a wonderful day! 👋
<!-- /author_status -->
