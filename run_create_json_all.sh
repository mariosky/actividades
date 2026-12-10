#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${1:-${SCRIPT_DIR}/exercism_spanish}"

for dir in "${TARGET_DIR}"/*/; do
  [ -f "${dir}/activity.yml" ] || continue
  echo "$(basename "$dir")"
  python3 "${SCRIPT_DIR}/create_json.py" program "$dir" --profile exercise_concept
done
