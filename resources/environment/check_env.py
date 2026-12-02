#!/usr/bin/env python3
# Purpose: Checks that the course environment is ready: Python, the psql
#   client, a working connection to the course database, and Git with a
#   name and email set. Prints PASS or exactly what to fix.
"""Course environment check.

Run it from anywhere inside the course environment:

    python3 resources/environment/check_env.py

Windows users running natively type ``python`` instead of ``python3``.
It uses only the Python standard library, so it runs before anything
else is installed.
"""
import shutil
import subprocess
import sys


def _run(cmd):
    """Run a command and return (exit code, combined output).

    Args:
        cmd: The command and its arguments, as a list of strings.

    Returns:
        A (returncode, output) tuple; returncode is 127 when the
        program isn't installed at all.
    """
    if shutil.which(cmd[0]) is None:
        return 127, f"{cmd[0]} is not installed or not on your PATH"
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, (result.stdout + result.stderr).strip()


def check_python():
    """Python is 3.10 or newer."""
    major, minor = sys.version_info[:2]
    assert (major, minor) >= (3, 10), (
        f"You're running Python {major}.{minor}; this course needs 3.10 "
        "or newer. Inside the course environment this is already right, "
        "so check that you opened the folder in the container."
    )


def check_psql_installed():
    """The psql client is installed."""
    code, out = _run(["psql", "--version"])
    assert code == 0, (
        f"{out}. Inside the course environment it installs on first "
        "start; rebuild the container. Running natively? See the "
        "native-install section of resources/environment/README.md."
    )


def check_database_connection():
    """psql can reach the course database and run a query."""
    code, out = _run(["psql", "-tAc", "SELECT 'connected'"])
    assert code == 0 and "connected" in out, (
        f"psql couldn't run a query. It said: {out!r}. The database "
        "container may still be starting; wait ten seconds and run me "
        "again. Still failing? See Troubleshooting in "
        "resources/environment/README.md."
    )


def check_git_identity():
    """Git is installed and has your name and email."""
    code, name = _run(["git", "config", "--global", "user.name"])
    _, email = _run(["git", "config", "--global", "user.email"])
    assert code != 127, name
    assert name and email and code == 0, (
        "Git doesn't know who you are yet. Run these two lines with "
        'your own details:\n      git config --global user.name "Your '
        'Name"\n      git config --global user.email "you@example.com"'
    )


def main():
    """Run every check with friendly PASS/FAIL output.

    Returns:
        0 when every check passes, 1 otherwise (used as the exit code).
    """
    checks = [check_python, check_psql_installed,
              check_database_connection, check_git_identity]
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
        print("Your environment is ready.")
        return 0
    print(f"{passed} of {len(checks)} checks pass. Fix the FAIL lines "
          "above and run me again.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
