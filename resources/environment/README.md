# Setting up the course environment

<!-- purpose: Step-by-step setup for the course environment (Python + PostgreSQL in a dev container) via GitHub Codespaces, Docker Desktop, or a native install, with a check script and troubleshooting. -->

<!-- author_status: dakota-voice-draft | section: full page | becomes: assistant-shared once Dakota reviews -->

## What's in this guide (and what's not)

- **Goal:** a working PostgreSQL database you can query, plus Python and Git, in about 20 minutes.
- **Covered:** three ways to get the same environment, how to check it works, and the fixes for the usual failures.
- **Not covered:** how containers work inside (the optional Docker crash course covers that), and SQL itself (Unit 4).
- **Prerequisites:** a GitHub account for option 1; a computer that can run Docker Desktop for option 2.

## Core instructions

Every option ends in the same place: a terminal where `psql` talks to a database named `course`. Pick one.

### Option 1: GitHub Codespaces (nothing to install)

1. Sign in to GitHub and open this course's repository page.
2. Select **Code**, then the **Codespaces** tab, then **Create codespace on main**.
3. Wait for setup to finish (the first start takes a few minutes; later starts take seconds). A terminal opens at the bottom.
4. Run the check:

```bash
python3 resources/environment/check_env.py
```

Codespaces has a free monthly allowance for personal accounts. Stop your codespace when you're done for the day (it also stops itself after a period of inactivity) so the allowance lasts.

### Option 2: Docker Desktop on your own machine (the primary option)

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and start it.
2. Install [VS Code](https://code.visualstudio.com/) and its **Dev Containers** extension.
3. Get the course files: clone this repository, or download it as a ZIP and unzip it.
4. Open the folder in VS Code. When it offers **Reopen in Container**, accept. (Or open the command palette and run *Dev Containers: Reopen in Container*.)
5. When setup finishes, open a terminal in VS Code and run the check:

```bash
python3 resources/environment/check_env.py
```

### Option 3: Native install (no containers)

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/).
2. Install PostgreSQL from [postgresql.org/download](https://www.postgresql.org/download/). Remember the password you set for the `postgres` user.
3. Create the course user and database. In a terminal, run `psql -U postgres` and then:

```sql
CREATE ROLE student LOGIN PASSWORD 'student';
CREATE DATABASE course OWNER student;
```

4. Tell your tools how to connect by setting these environment variables (`PGHOST=localhost`, `PGUSER=student`, `PGPASSWORD=student`, `PGDATABASE=course`), or pass the same values to `psql` each time.
5. Install the course's Python packages and run the check:

```bash
python3 -m pip install -r .devcontainer/requirements.txt
python3 resources/environment/check_env.py
```

Windows users type `python` instead of `python3`.

## Verify / check your work

Every line of `check_env.py` should say **PASS**. Then try the database yourself:

```bash
psql -c "SELECT version();"
```

You should see one row naming a PostgreSQL version. That's a real database server answering a real query.

## Troubleshooting

??? faq "The database connection check fails right after the container starts"
    The database container can take a few seconds longer than your terminal to be ready. Wait ten seconds and run the check again.

??? faq "Reopen in Container fails with an error about Docker"
    Docker Desktop isn't running, or hasn't finished starting. Start it, wait for it to say it's running, and try again.

??? faq "I want a fresh database (I broke something)"
    Unit seed scripts re-create their own tables, so rerunning the unit's seed script is usually enough. For a completely empty database, rebuild the container *and* delete its data volume (*Dev Containers: Rebuild Container Without Cache*, then remove the volume ending in `pgdata` in Docker Desktop).

## Advanced instructions (optional)

> Optional. You do **not** need any of this to pass the course.

- Connect a desktop database client (DBeaver, pgAdmin, TablePlus) to `localhost:5432` with user `student`, password `student`, database `course`. Option 1 and 2 forward the port for you.
- Peek at the environment's definition in `.devcontainer/`: two containers, one network, one data volume.

## FAQs & design decisions

??? faq "Why PostgreSQL and not MySQL or SQLite?"
    [FILL: Dakota's answer: why PostgreSQL is the course database, and a line for students who arrive with MySQL habits.]

??? faq "Why a container instead of just installing PostgreSQL?"
    Everyone gets the identical setup, so a problem on your machine is a problem I can reproduce. It also comes apart cleanly: delete the container and nothing is left behind on your computer.

<!-- /author_status -->
