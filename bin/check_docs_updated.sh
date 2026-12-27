#!/bin/bash
set -eu

REPO_DIR="$(git rev-parse --show-toplevel)"

cd "${REPO_DIR}"
python -m mkdocs build --strict --clean
