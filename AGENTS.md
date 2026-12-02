---
title: "database-systems: Repo Rules for Agents"
scope: "repo-local: adds to (and inside this repo, overrides) ~/agents/AGENTS.md"
---

<!-- author_status: assistant-shared | section: full page (agent instructions written to Dakota's rules; pending his read) -->

# database-systems: Repo Rules for Agents

<!-- purpose: Repo rules for AI agents: the privacy firewall with the solutions repo, the originality rule, the authorship rule, and where standards live. -->

**PUBLIC** canonical materials for Database Systems (PostgreSQL, relational design, SQL,
database programming in Python), part of the
[`cs-teaching`](https://github.com/dmill166/cs-teaching) initiative. The private sibling
`database-systems-solutions` holds everything that would compromise assessment.

Standards live in `cs-teaching`: `COPYRIGHT_POLICY.md`, `MODULE_STANDARD.md`,
`COURSE_STRUCTURE.md`, `STYLE.md`, `voice_provenance.md`. Read them there rather than
restating them here.

## Hazards

- **Academic-integrity firewall.** Solution keys, hidden tests, exams, rubrics and grading
  scripts NEVER appear in this repo. They belong in `database-systems-solutions`. A leak here
  is not recoverable by deleting the file; assume anything committed is public forever.
- **Public checks prove completeness, not correctness, where the answer is a shape.** For
  modeling work (E/R diagrams, normalization answers) the public `check_my_work.py` checks
  structure and required names only; correctness lives in the private hidden check. Never
  move an expected cardinality, key set or result set into a public check.
- **Everything original.** Exercises, scenarios, datasets and diagrams are written from
  scratch. No other instructor's materials, textbook exercises or slides are reproduced or
  closely paraphrased, ever. The course aligns to open textbooks by reference only.
- **Affiliation disclaimer is load-bearing.** Independent materials, NOT affiliated with or
  endorsed by MSU Denver; CS 3810 objectives are referenced for alignment only.
- **No student data, ever.** No rosters, grades, usernames or submissions in any file.
  Seed data is synthetic.
- **Voice and provenance.** Prose carries `author_status` HTML comments marking who wrote what.
  Preserve and update them. Dakota is the author; see `~/agents/rules/voice.md`. No em-dashes
  (the integrity scan fails on them).
- **Module READMEs** follow the `MODULE_STANDARD.md` shape: what's in it and why, Core,
  Advanced (optional), FAQs / design decisions.
- **Course naming.** The course is named by subject ("Database Systems"); university course
  codes appear only in reviewed alignment contexts counted in `tools/integrity_config.json`.
