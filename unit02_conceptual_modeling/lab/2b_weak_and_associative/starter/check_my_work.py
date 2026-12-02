# Purpose: Self-check students run on their Lab 2B diagram; checks the
#   community-theater model's weak entity, associative entity and every
#   relationship's cardinality.
"""Lab 2B self-check.

Keep this file in the SAME folder as your lab_2b.mmd, then run it from a
terminal in that folder:

    python3 check_my_work.py      (Windows users type python instead)

Labs are practice, so this checker tells you whether each
relationship matches the story, not just whether the diagram is complete.

(Course staff note: the checks are plain test_ functions, so this same
file runs under pytest unchanged. It MUST fail on the untouched starter;
the course repo's integrity scan enforces that.)
"""
import re
from pathlib import Path

STUDENT_FILE = "lab_2b.mmd"

# Entity names and the attributes each must have (from the task page).
REQUIRED = {
    'PRODUCTION': ['production_id', 'title', 'season_year'],
    'PERFORMANCE': ['performance_date', 'curtain_time'],
    'ACTOR': ['actor_id', 'actor_name'],
    'CASTING': ['role_name'],
}

# What the requirements say about each relationship.
EXPECTED = [
    ('PRODUCTION', 'PERFORMANCE', {(1, 1)}, {(1, "N")},
     True,
     "a performance belongs to exactly one production and is "
     "identified by it (two productions can play on the same date); "
     "every production has at least one performance."),
    ('PRODUCTION', 'CASTING', {(1, 1)}, {(0, "N")},
     None,
     "each casting is for exactly one production; a production may "
     "not be cast yet."),
    ('ACTOR', 'CASTING', {(1, 1)}, {(0, "N")},
     None,
     "each casting is exactly one actor; an actor in the directory "
     "may not be cast in anything yet."),
]

# ---- Mermaid erDiagram reader (the same in every Unit 2 checker) ----
LEFT = {"|o": (0, 1), "||": (1, 1), "}o": (0, "N"), "}|": (1, "N")}
RIGHT = {"o|": (0, 1), "||": (1, 1), "o{": (0, "N"), "|{": (1, "N")}
_NAME = r'"[^"]+"|[A-Za-z][\w-]*'
_REL = re.compile(
    r"^\s*(" + _NAME + r")\s+(\|o|\|\||\}o|\}\|)(--|\.\.)"
    r"(o\||\|\||o\{|\|\{)\s+(" + _NAME + r")\s*:\s*(.+?)\s*$")
_OPEN = re.compile(r"^\s*(" + _NAME + r")\s*\{\s*$")
_ATTR = re.compile(
    r'^\s*([\w\[\](),-]+)\s+([\w-]+)'
    r'((?:\s+(?:PK|FK|UK)(?:\s*,\s*(?:PK|FK|UK))*)?)'
    r'\s*(?:"[^"]*")?\s*$')
_SKIP = re.compile(r"^\s*(%%.*|erDiagram\s*|direction\s+\w+\s*|"
                   r"accTitle\s*:.*|accDescr\s*:.*|title\s*:?.*)?$")


def _clean(name):
    """Strip optional quotes from an entity name."""
    return name.strip().strip('"')


def parse_er(text):
    """Read a Mermaid erDiagram into entities, relationships and problems.

    Args:
        text: The whole diagram file.

    Returns:
        A dict with "entities" (name -> list of attribute dicts with
        "type", "name" and "keys"), "rels" (list of dicts with "a",
        "b", "a_card", "b_card", "identifying", "label") and
        "problems" (lines the reader couldn't understand).
    """
    entities, rels, problems = {}, [], []
    lines = text.splitlines()
    if not any(line.strip() == "erDiagram" for line in lines):
        problems.append("the file has no 'erDiagram' line at the top")
    current = None
    for number, line in enumerate(lines, start=1):
        if current is not None:
            if line.strip() == "}":
                current = None
                continue
            m = _ATTR.match(line)
            if m:
                keys = set(re.findall(r"PK|FK|UK", m.group(3) or ""))
                entities[current].append(
                    {"type": m.group(1), "name": m.group(2), "keys": keys})
            elif line.strip() and not line.strip().startswith("%%"):
                problems.append(f"line {number}: {line.strip()!r} isn't "
                                "an attribute like 'int wall_id PK'")
            continue
        m = _OPEN.match(line)
        if m:
            current = _clean(m.group(1))
            entities.setdefault(current, [])
            continue
        m = _REL.match(line)
        if m:
            a, b = _clean(m.group(1)), _clean(m.group(5))
            entities.setdefault(a, [])
            entities.setdefault(b, [])
            rels.append({"a": a, "b": b, "a_card": LEFT[m.group(2)],
                         "b_card": RIGHT[m.group(4)],
                         "identifying": m.group(3) == "--",
                         "label": m.group(6).strip('"')})
            continue
        if not _SKIP.match(line):
            problems.append(f"line {number}: {line.strip()!r} isn't a "
                            "relationship or an entity block")
    if current is not None:
        problems.append(f"the {current} block is missing its closing }}")
    return {"entities": entities, "rels": rels, "problems": problems}


def between(er, x, y):
    """Relationships linking x and y, each as (card_x, card_y, rel).

    For a relationship from an entity to itself, the two cards are in
    the order they were written.
    """
    found = []
    for rel in er["rels"]:
        if (rel["a"], rel["b"]) == (x, y):
            found.append((rel["a_card"], rel["b_card"], rel))
        elif (rel["a"], rel["b"]) == (y, x):
            found.append((rel["b_card"], rel["a_card"], rel))
    return found


def say(card):
    """Plain words for a (min, max) cardinality."""
    return {(0, 1): "zero or one", (1, 1): "exactly one",
            (0, "N"): "zero or more", (1, "N"): "one or more"}[card]
# ---- end of the erDiagram reader ----


def check_expected(er, expected):
    """Compare relationships against an expected list.

    Args:
        er: The parsed diagram from parse_er.
        expected: Tuples (x, y, x_cards, y_cards, identifying, why).
            x_cards and y_cards are sets of acceptable (min, max)
            pairs; identifying is True (solid line), False (dashed) or
            None (either); why names the requirement in plain words.

    Returns:
        One plain-language message per mismatch; empty means all match.
    """
    messages = []
    pending = {}
    for x, y, x_cards, y_cards, identifying, why in expected:
        pending.setdefault((x, y), []).append(
            (x_cards, y_cards, identifying, why))
    for (x, y), wants in pending.items():
        found = between(er, x, y)
        if len(found) < len(wants):
            messages.append(
                f"I expected {len(wants)} relationship(s) between {x} and "
                f"{y} and found {len(found)}. Re-read: {wants[0][3]}")
            continue
        unmatched = list(found)
        for x_cards, y_cards, identifying, why in wants:
            hit = None
            for cand in unmatched:
                cx, cy, rel = cand
                if x == y and (cx, cy) not in [(a, b) for a in x_cards
                                               for b in y_cards]:
                    cx, cy = cy, cx
                if cx in x_cards and cy in y_cards and (
                        identifying is None
                        or rel["identifying"] == identifying):
                    hit = cand
                    break
            if hit is not None:
                unmatched.remove(hit)
                continue
            cx, cy, rel = unmatched[0]
            detail = (f"you drew {say(cx)} {x} per {y} and {say(cy)} {y} "
                      f"per {x}")
            if identifying is not None and rel["identifying"] != identifying:
                kind = "solid (--)" if identifying else "dashed (..)"
                detail += f"; this one should be a {kind} line"
            messages.append(f"{x} and {y}: {detail}. Re-read: {why}")
    return messages


def _diagram():
    """Read and parse the student's diagram, with friendly failures."""
    path = Path(STUDENT_FILE)
    assert path.is_file(), (
        f"I couldn't find {STUDENT_FILE}. Keep it in this same folder "
        "and keep its name exactly.")
    return parse_er(path.read_text(encoding="utf-8"))


def test_diagram_reads():
    """the diagram is valid erDiagram text."""
    er = _diagram()
    assert not er["problems"], (
        "Some lines didn't read as Mermaid erDiagram text:\n      - "
        + "\n      - ".join(er["problems"][:5])
        + "\n      Paste the file into https://mermaid.live to see the "
        "error highlighted.")


def test_required_entities():
    """every required entity is there, spelled exactly."""
    er = _diagram()
    missing = [name for name in REQUIRED if name not in er["entities"]]
    assert not missing, (
        f"Missing entities: {', '.join(missing)}. Names must match the "
        "task page exactly (capitals and underscores included).")


def test_keys_and_attributes():
    """each entity has a primary key and its required attributes."""
    er = _diagram()
    for name, attrs in REQUIRED.items():
        have = er["entities"].get(name, [])
        assert any("PK" in a["keys"] for a in have), (
            f"{name} has no attribute marked PK. Which attribute (or "
            "attributes) tells one row apart from every other?")
        names = {a["name"] for a in have}
        lacking = [a for a in attrs if a not in names]
        assert not lacking, (
            f"{name} is missing attribute(s): {', '.join(lacking)}.")


def test_everything_connected():
    """every entity takes part in at least one relationship."""
    er = _diagram()
    linked = {r["a"] for r in er["rels"]} | {r["b"] for r in er["rels"]}
    loose = [name for name in REQUIRED if name not in linked]
    assert not loose, (
        f"Not connected to anything: {', '.join(loose)}. Every entity in "
        "this scenario relates to at least one other.")


def test_relationships_match_the_story():
    """each relationship's cardinality matches the requirements."""
    er = _diagram()
    messages = check_expected(er, EXPECTED)
    assert not messages, "\n      - ".join([""] + messages).lstrip(
        "\n      ")


def _main():
    """Run every check with friendly PASS/FAIL output.

    Returns:
        0 when every check passes, 1 otherwise (used as the exit code).
    """
    checks = [test_diagram_reads, test_required_entities,
              test_keys_and_attributes,
              test_everything_connected,
              test_relationships_match_the_story]
    passed = 0
    print("-" * 60)
    for check in checks:
        name = check.__doc__.rstrip(".")
        try:
            check()
        except AssertionError as e:
            print(f"FAIL  {name}\n      -> {e}")
        else:
            print(f"PASS  {name}")
            passed += 1
    print("-" * 60)
    if passed == len(checks):
        print(f"All {passed} checks pass.")
        print("Now explain to a neighbor why PERFORMANCE needs a solid line.")
        return 0
    print(
        f"{passed} of {len(checks)} checks pass. Read the FAIL messages "
        "above, fix, and run me again."
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(_main())
