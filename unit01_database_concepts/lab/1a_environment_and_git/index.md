---
title: "Lab 1A: Environment & Git"
---

# Lab 1A: Environment & Git

<!-- purpose: Lab 1A (week 1, in class): start the course environment, run a first psql session, and make a first Git commit; replaces any platform-specific onboarding. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + lab prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: what this lab replaces and how it's credited"
    Week-1 onboarding: environment up, first query, first commit. Completion credit (submitted by the end of class). Platform-neutral on purpose: it works the same in Codespaces, Docker Desktop, or a native install, and needs no classroom tool. [FILL: alignment line from the outcomes map.]

By the end of this lab, you have a running database you can talk to, and a Git repository with your first commit in it. Everything else in the course builds on those two.

Nothing here is graded on correctness; labs are practice. Getting stuck is normal, and it's what the room (and office hours) are for.

## Part A: Start the environment

1. Follow [the environment setup guide](https://github.com/dmill166/database-systems/blob/main/resources/environment/README.md) and pick one option. Codespaces is the fastest if you've never used Docker.
2. In the environment's terminal, run the check:

```bash
python3 resources/environment/check_env.py
```

3. If any line says **FAIL**, read its message and fix that one thing, then run the check again. The usual one on day one is Git not knowing your name yet; the message tells you the two lines to type.

## Part B: Talk to the database

1. Start `psql`:

```bash
psql
```

2. Ask three questions, one at a time, and read each answer before typing the next:

```sql
SELECT current_database(), current_user;
SELECT now();
SELECT 'hello, database' AS greeting;
```

3. Try two `psql` commands (they start with a backslash and aren't SQL): `\dn` lists schemas, and `\conninfo` says how you're connected. One of the schemas is `sandbox`: that's yours to break things in, any time.
4. Break something on purpose: type `SELEC 1;` (misspelled) and read the error. Errors in this course are information, not judgment.
5. Leave with `\q`.

## Part C: Your first commit

Git keeps the history of your work, the same way a database keeps a log of its changes. You'll use it for every homework and project.

1. Make a folder for your coursework and turn it into a repository:

```bash
mkdir -p ~/db-work && cd ~/db-work
git init
```

2. Create a file named `about_me.md` with three lines: your name (or a nickname), one app you use every day, and one thing you hope to get out of this course.
3. Save it in Git:

```bash
git add about_me.md
git commit -m "Add about-me notes for Lab 1A"
git log --oneline
```

4. **Optional:** put it on GitHub. In Codespaces (or anywhere the GitHub CLI is signed in), run `gh repo create db-work --private --source . --push`. A private repository is the right default for coursework.

## Part D: Say it in your own words

Add a fourth line to `about_me.md`, then commit again: in one sentence, what did the database give back when you asked `SELECT 6 * 7;`, and why is that shape (rows and columns) interesting? (Try it in `psql` first if you skipped it in the lesson.)

## Done looks like

- [ ] Every line of `check_env.py` says **PASS**.
- [ ] You ran at least three queries in `psql`, including one that failed on purpose.
- [ ] `git log --oneline` in `~/db-work` shows two commits.
- [ ] Enrolled in a section? Turn in per your section's instructions. Self-learning? All the boxes above checked *is* done.

<!-- /author_status -->
