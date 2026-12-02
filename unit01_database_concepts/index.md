---
title: "Why Databases Exist"
---

# Why Databases Exist

<!-- purpose: Unit 1 lesson: why files stop scaling as a data store, what a database management system adds (abstraction, integrity, concurrency, querying), the main kinds of databases, and where they run. -->

<!-- author_status: assistant-mechanical | section: For instructors note (alignment pending the outcomes map) -->
??? note "For instructors: outcome alignment"
    [FILL: alignment line from the outcomes map once it exists: course objectives, ABET SO numbers, CS2023 Data Management topics (expected: DM Foundations, the role of a DBMS and data independence).] *(Alignment only; not an accreditation claim. See the [disclaimers](https://dakotalearns.com/disclaimers/).)*
<!-- /author_status -->

<!-- author_status: dakota-voice-draft | section: Frame | source: DBS-U1-1 -->
[FILL: The frame, in Dakota's voice (input sheet DBS-U1-1). Beats: welcome to the course and the two entry paths; the idea that every app you use is a thin layer over a database; his "databases abstract so much" insight as the promise of the course; one line sending the reader in.]
<!-- /author_status -->

---

## What's in this unit (and what's not)

<!-- author_status: assistant-mechanical | section: Scope (from the unit scaffold) -->
- **Goal:** explain what a database management system (DBMS) gives you that a folder of files doesn't, and get your course environment running.
- **Covered:** the problems with file-based data, what a DBMS adds, levels of abstraction and data independence, the main kinds of databases and data models, and where databases run (on your hardware, in the cloud, or both).
- **Not covered (and where it lives):** SQL syntax (Unit 4); designing a database (Units 2, 3 and 5); how NoSQL systems work inside (Unit 8).
- **Prerequisites:** Path A needs nothing beyond comfort with a computer. The in-class file activity uses beginner Python (Path B and university sections); Path A readers get a no-code version of the same activity.
<!-- /author_status -->

---

## What you'll be able to do

<!-- author_status: assistant-mechanical | section: Objectives -->
By the end of this lesson, you'll be able to:

1. **Name at least four problems** that appear when an application keeps its data in plain files (duplicated data, inconsistent copies, lost updates, rules nobody enforces, slow searching).
2. **Explain what a DBMS adds** on top of storage: a query language, enforced rules, safe concurrent access, recovery, and security.
3. **Describe the three levels of abstraction** (physical, logical, view) and what data independence buys you.
4. **Tell apart the main kinds of databases** (relational, document, key-value, graph) and the two big workloads (transactions vs analytics).
5. **Connect to the course database** and run your first query.

!!! note "Before you start"
    Set up the course environment first: [environment setup](https://github.com/dmill166/database-systems/blob/main/resources/environment/README.md). Lab 1A walks through it in class.
<!-- /author_status -->

---

## Data outlives the program

<!-- author_status: dakota-voice-draft | section: Core explanation (file-based data) | source: DBS-U1-3 -->
[FILL: Core explanation in Dakota's voice (DBS-U1-3, DBS-U1-5). Beats: programs come and go, data stays; the first instinct is "just save it to a file"; walk the gear-library example from Lab 1B; the five problems as they show up (two copies of a member's email disagree; two volunteers save at once and one change vanishes; nothing stops a loan for an item that doesn't exist; finding every tent means reading the whole file; anyone who can open the file can read everything). Bold takeaway: files store data; they don't protect it. His Java CRUD console memory fits here.]

```mermaid
flowchart LR
    accTitle: Three programs sharing one set of files
    accDescr: A checkout app, a reporting script and a website each open the same items and loans files directly. Each program carries its own copy of the rules, so the rules can drift apart.
    A["Checkout app"] --> F[("items.csv<br/>loans.csv")]
    B["Monthly report script"] --> F
    C["Website"] --> F
```
<!-- /author_status -->

---

## What a database management system adds

<!-- author_status: dakota-voice-draft | section: Core explanation (DBMS and abstraction) | source: DBS-U1-2 -->
[FILL: Core explanation in Dakota's voice (DBS-U1-2 analogy, DBS-U1-3). Beats: a DBMS is the one program every other program asks for data; you say WHAT you want, it decides HOW (declarative querying); it enforces the rules once for everyone (constraints); it lets many users work at once without stepping on each other (concurrency); it survives crashes (recovery); it decides who sees what (security). Then the abstraction spine: physical level (how bytes sit on disk), logical level (tables and relationships), view level (what one user or app sees); data independence means the lower level can change without breaking the level above. Bold takeaway in his words about abstraction.]

```mermaid
flowchart TB
    accTitle: The three levels of abstraction in a DBMS
    accDescr: Views sit on top and show each user or application only what it needs. The logical level in the middle describes all the tables and how they relate. The physical level at the bottom decides how data is stored on disk. Each level can change without breaking the level above it.
    V["View level<br/>what one app or user sees"] --> L["Logical level<br/>tables, columns, relationships"]
    L --> P["Physical level<br/>files, pages, indexes on disk"]
```
<!-- /author_status -->

---

## Kinds of databases

<!-- author_status: dakota-voice-draft | section: Core explanation (database categories and data models) | source: DBS-U1-3 -->
[FILL: Core explanation in Dakota's voice (DBS-U1-3, DBS-U1-6). Beats: a data model is the shape a database thinks in; relational (tables; this course's home base, PostgreSQL); document (JSON-like records; Unit 8 survey); key-value (a giant dictionary; caches and sessions); graph (things and the connections between them). Workloads: transactions (many small reads and writes, like checkouts) vs analytics (few huge reads, like a year of sales); his data-engineering vantage point on both. Bold takeaway: pick the model that fits the questions you'll ask.]

| Kind | Thinks in | You'd reach for it when |
|---|---|---|
| Relational | Tables of rows, linked by keys | The data has clear structure and rules, and you'll ask many different questions of it |
| Document | Self-contained records (JSON-like) | Each record is read and written as one unit and the shape varies |
| Key-value | One value per key | You need the fastest possible lookup by a single key |
| Graph | Nodes and the edges between them | The connections are the point (who knows whom, what links to what) |
<!-- /author_status -->

---

## Where databases run

<!-- author_status: dakota-voice-draft | section: Core explanation (deployment models) | source: DBS-U1-6 -->
[FILL: Short segment in Dakota's voice (DBS-U1-6). Beats: on-premises (your own servers), cloud managed services (someone else runs the server; you pay for it), hybrid (both, common in large companies); one current, sourced data point on how organizations split across the three (verify before publishing and cite); where this course sits (a container on your machine or in Codespaces; a cloud demo late in the course).]
<!-- /author_status -->

---

## Let's run your first query

<!-- author_status: dakota-voice-draft | section: Worked example | becomes: assistant-shared once Dakota reviews -->
[FILL: One line setting up the example, then paste REAL output from a run in the course environment for each block below.]

Open a terminal in the course environment and start `psql`, the PostgreSQL command-line client:

```bash
psql
```

Then type these one at a time:

```sql
SELECT version();
SELECT current_database(), current_user;
SELECT 6 * 7 AS answer;
```

```text
[FILL: paste the real psql output from the course environment]
```

What to notice: you never told PostgreSQL *how* to find anything. You asked a question and it answered with a small table (rows and columns), even for plain arithmetic. That "ask for what, not how" habit is the whole course in miniature.

Type `\q` to leave `psql`.
<!-- /author_status -->

---

## Check yourself

<!-- author_status: assistant-mechanical | section: Retrieval checks (quiz/parsons data, rendered by the site) -->
No grade; just retrieval. These score themselves, so be honest with your first answer.

```quiz
{
  "questions": [
    {
      "prompt": "Two volunteers open the same loans file, each records a different checkout, and each saves. Afterward only one checkout is in the file. Which file-based problem is this?",
      "hint": "Nothing was typed wrong. Think about what happens when two people work at the same time.",
      "options": ["A lost update from concurrent access", "Data redundancy", "Weak security", "A slow search"],
      "answer": "A lost update from concurrent access",
      "explain": "Both saved a full copy of the file; the second save overwrote the first. A DBMS coordinates concurrent writers so neither change is lost."
    },
    {
      "prompt": "A company moves its tables to faster disks and adds indexes, and none of its applications need to change. What made that possible?",
      "hint": "Which level changed, and which levels didn't notice?",
      "options": ["Physical data independence", "Logical data independence", "Redundancy", "A document data model"],
      "answer": "Physical data independence",
      "explain": "The physical level (storage) changed while the logical level (tables) stayed the same, so programs written against the tables kept working."
    },
    {
      "prompt": "Which workload is a checkout system at a gear library?",
      "hint": "Is it many small reads and writes, or a few huge reads?",
      "options": ["Transactions", "Analytics", "Neither; it's a key-value cache", "Both equally"],
      "answer": "Transactions",
      "explain": "Each checkout reads and writes a few rows, and many happen all day: a transactional workload."
    }
  ]
}
```

```parsons
{
  "title": "From question to answer",
  "prompt": "Put the steps in order: what happens when an app asks a DBMS for every tent that's available?",
  "lines": [
    "The app sends a query describing WHAT it wants",
    "The DBMS checks the app is allowed to read that data",
    "The DBMS plans HOW to find the rows (scan or use an index)",
    "The DBMS reads the rows from storage",
    "The DBMS returns the matching rows as a table"
  ]
}
```
<!-- /author_status -->

---

## Your turn (practice)

<!-- author_status: dakota-voice-draft | section: Independent practice | becomes: assistant-shared once Dakota reviews -->
[FILL: one line in Dakota's voice framing the practice.] Pick an app you use every week. List three things it stores, one question it must answer quickly, and one rule it must never break (for example, "a seat can't be sold twice"). Which of the five file-based problems would hit it first if it kept everything in files?

*(This is the warm-up for [**Homework 1**](checkpoint/index.md).)*
<!-- /author_status -->

---

## Things people get wrong (FAQ)

<!-- author_status: dakota-voice-draft | section: Misconceptions & FAQ (Dakota seeds) | source: DBS-U1-4 | becomes: assistant-shared once Dakota reviews -->
??? faq "Isn't a spreadsheet a database?"
    [FILL: Dakota's answer (DBS-U1-4). Beats: a spreadsheet stores a table, but enforces almost nothing, handles one editor well, and mixes data with presentation.]

??? faq "If the cloud runs the database for me, why learn any of this?"
    [FILL: Dakota's answer (DBS-U1-4). Beats: managed services run the server, not your design or your queries; a bad schema is slow and expensive anywhere.]

??? faq "Why aren't we writing SQL yet?"
    [FILL: Dakota's answer. Beats: design comes first (Units 2 and 3); SQL in Unit 4 is far easier once you know what the tables should be.]
<!-- /author_status -->

---

## Say it in your own words (communicate)

<!-- author_status: dakota-voice-draft | section: Communicate | source: DBS-U1-6 -->
[FILL: The communication rep, in Dakota's voice: explain to a friend, in two or three sentences, why a busy app shouldn't keep its data in plain files, using an everyday example that isn't the gear library.]
<!-- /author_status -->

---

## Key terms

<!-- author_status: assistant-mechanical | section: Key terms (vocab convention P12) -->
| Term | Plain-language meaning |
|---|---|
| **Database** | An organized collection of related data |
| **DBMS** | The software that stores a database and answers every program's requests for it (PostgreSQL is one) |
| **Data model** | The shape a database thinks in: tables, documents, key-value pairs, or graphs |
| **Schema** | The description of a database's structure: its tables, columns and rules |
| **Query** | A request for data, stated as what you want rather than how to find it |
| **Data independence** | Changing one level of storage or structure without breaking the level above it |
| **Concurrency** | Many users or programs working with the same data at the same time |
| **Transaction** | A group of changes that succeeds or fails as one unit |

*(Durable terms also live in the site-wide [Glossary](https://dakotalearns.com/glossary/).)*
<!-- /author_status -->

---

## Summary & what's next

<!-- author_status: assistant-mechanical | section: Summary + spaced hooks -->
- Files store data but enforce nothing: duplicates drift, concurrent saves collide, rules live in every program separately.
- A DBMS answers declarative queries and enforces rules, concurrency, recovery and security once, for every program.
- Three levels of abstraction (view, logical, physical) give data independence.
- Relational, document, key-value and graph databases fit different questions; transactions and analytics are different workloads.

**Next unit:** before building tables, you'll learn to draw what the data *is*: entities, relationships and the rules between them (E/R diagrams).

!!! info "Coming up"
    [**Homework 1**](checkpoint/index.md): enforce a library's rules by hand in Python, then name which ones a DBMS would enforce for you.
<!-- /author_status -->

<!-- author_status: dakota-authored | section: Sign-off (Dakota's standard skeleton; customize the day if you like) -->
Thanks for taking the time to read along. Until the next time we learn something together, have a wonderful day! 👋
<!-- /author_status -->
