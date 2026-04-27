#!/usr/bin/env bash

for dir in ~/csharp/exercises/concept/*/; do
  echo "$(basename "$dir")"
  python extract_exercism_concept_folder.py --output-root ~/actividades/exercism/ --force "$(basename "$dir")" 
done
