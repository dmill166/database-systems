# Database Systems (PostgreSQL)

<!-- purpose: Front page of the course repo: what Database Systems is, who it's for, how the repo is organized, and its licenses. -->

<!-- author_status: dakota-voice-draft | section: full page (adapted from the Computer Science 1 README Dakota approved; pending his review) -->

Open course materials for **Database Systems**: how data is modeled, stored, queried and protected, taught with **PostgreSQL** and **Python**. Designed to be portable (a database course you'd recognize anywhere) and aligned to recognized outcomes (ABET CAC, ACM/IEEE-CS CS2023 Data Management) and, for alignment only, MSU Denver's CS 3810 objectives.

I'm building this in the open, one unit at a time. If you can already write a little code and you want to understand what actually happens to your data after you hit save, you're who it's for. Part of the [`cs-teaching`](https://github.com/dmill166/cs-teaching) initiative.

> **Affiliation:** Independent materials by Dakota Hollmann. **Not affiliated with, endorsed by, or sponsored by Metropolitan State University of Denver.** MSU Denver course codes and objectives are referenced for curriculum alignment only.

> **Status:** building in public. The course hub on [dakotalearns.com](https://dakotalearns.com) always shows what's live.

> **Where to read this:** This public repo is the **single source of truth** for the course; prose *and* code, authored once here. The readable lessons render on **[dakotalearns.com](https://dakotalearns.com)**, pulled from this repo at build time.

## Two ways in

| Path | Units | You need |
|---|---|---|
| **A: SQL and design** | 1 to 5 | No programming. A browser, or the course environment. |
| **B: Programming with databases** | 6 to 8 | Path A, plus beginner Python (variables, functions, loops, files). |

## What's here

| Folder | Contents |
|---|---|
| [`syllabus/`](syllabus/) | Course syllabus, sample schedule, design rationale, outcomes map |
| `unitNN_topic/` | One folder per unit at the repo root: the lecture (`index.md`), `lab/` (in-class activities), `checkpoint/` (homework), and `assignment/` (projects, in the last unit they cover) |
| [`resources/`](resources/) | Course-wide reference: the environment setup guide |
| [`.devcontainer/`](.devcontainer/) | The course environment: Python plus PostgreSQL, one click in GitHub Codespaces or Docker Desktop |

## Unit folder convention

- One folder per unit at the repo root: `unitNN_topic/`, numbered by teaching order (not by week; pacing lives in [`syllabus/schedule.md`](syllabus/schedule.md)).
- Inside each unit, in learner order: `index.md` (the lecture), `lab/` (practice activities), `checkpoint/` (the graded homework; its `starter/` self-check **fails on the untouched starter**), `assignment/` (projects), and `.nav.yml` (the on-site title).
- A unit with more than one lab or checkpoint gives each its own lettered folder (`lab/1a_environment_and_git/`, `lab/1b_file_based_crud/`).
- Solutions, rubrics, hidden tests and exams live in the **private** `database-systems-solutions` repo, mirroring these paths, never here.

## What's *not* here

Solution keys, hidden tests, exams, rubrics, and grading scripts live in a **private** sibling repository (`database-systems-solutions`) to preserve academic integrity. **Instructors:** solutions are available on request.

## Licensing

- **Course content** (text, assignment prompts, diagrams): [CC BY-NC-ND 4.0](LICENSE-CONTENT.md), free to read and share for noncommercial use with attribution; no derivatives.
- **Code and data** (starter code, seed scripts, checkers): [PolyForm Noncommercial 1.0.0](LICENSE), free for noncommercial use.

Read it, learn from it, share it (with credit), for free. **For commercial use or to create and share an adaptation, email me at hello@dakotalearns.com for permission;** it may well be welcome.

## Attribution & copyright

This repository contains only original work: every scenario, dataset and exercise was written for this course. It teaches *from* open textbooks by reference and reproduces none of them. See the initiative's [copyright policy](https://github.com/dmill166/cs-teaching/blob/main/COPYRIGHT_POLICY.md).

## Contributing / corrections

Spotted an error or have a suggestion? Open an issue. (Note the NoDerivatives terms: suggestions are welcome via issues; please don't publish modified copies.)

---

*How I use AI in my work: see [my profile](https://github.com/dmill166/dmill166#how-i-work-with-ai).*
<!-- /author_status -->
