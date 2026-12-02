#!/usr/bin/env bash
# Purpose: One-time setup after the course environment is created: installs
#   the PostgreSQL command-line client and the course's Python packages,
#   then runs the environment check.
set -euo pipefail

echo "Installing the PostgreSQL client (psql)..."
sudo apt-get update -qq
sudo apt-get install -y -qq postgresql-client >/dev/null

echo "Installing the course's Python packages..."
python3 -m pip install --quiet --upgrade pip
python3 -m pip install --quiet -r .devcontainer/requirements.txt

echo "Checking the environment..."
python3 resources/environment/check_env.py || true
