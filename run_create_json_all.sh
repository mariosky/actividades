#!/usr/bin/env bash

for dir in ~/actividades/exercism_spanish/*/; do
  echo "$(basename "$dir")"
  python3 create_json.py program "$dir" --profile exercise_concept
done
