#!/usr/bin/env python3
"""Extract a C# Exercism practice exercise into an intermediate JSON record."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_TRACK_ROOT = Path.home() / "csharp"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract an Exercism C# practice exercise into a normalized JSON record.",
    )
    parser.add_argument("slug", help="Exercise slug, for example 'acronym'.")
    parser.add_argument(
        "--track-root",
        type=Path,
        default=DEFAULT_TRACK_ROOT,
        help="Path to the local Exercism C# track checkout.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional path to write the resulting JSON. Defaults to stdout.",
    )
    return parser.parse_args()


def title_from_slug(slug: str) -> str:
    return slug.replace("-", " ").title()


def find_required_file(exercise_dir: Path, pattern: str, label: str) -> Path:
    matches = sorted(exercise_dir.glob(pattern))
    if not matches:
        raise FileNotFoundError(f"Missing {label} in {exercise_dir}")
    return matches[0]


def find_optional_file(exercise_dir: Path, pattern: str) -> Path | None:
    matches = sorted(exercise_dir.glob(pattern))
    if not matches:
        return None
    return matches[0]


def find_stub_file(exercise_dir: Path) -> Path:
    matches = sorted(
        path
        for path in exercise_dir.glob("*.cs")
        if not path.name.endswith("Tests.cs")
    )
    if not matches:
        raise FileNotFoundError(f"Missing starter code file in {exercise_dir}")
    return matches[0]


def read_track_license(track_root: Path) -> str | None:
    license_path = track_root / "LICENSE"
    if not license_path.exists():
        return None

    for line in license_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped:
            return stripped
    return None


def extract_exercise(slug: str, track_root: Path) -> dict:
    exercise_dir = track_root / "exercises" / "practice" / slug
    if not exercise_dir.exists():
        raise FileNotFoundError(f"Exercise directory not found: {exercise_dir}")

    instructions_file = find_required_file(exercise_dir, ".docs/instructions.md", "instructions")

    starter_file = find_stub_file(exercise_dir)
    tests_file = find_required_file(exercise_dir, "*Tests.cs", "tests")
    example_file = find_required_file(exercise_dir, ".meta/Example.cs", "example solution")
    config_file = find_required_file(exercise_dir, ".meta/config.json", "exercise metadata")

    config = load_json(config_file)
    title = config.get("title") or title_from_slug(slug)

    result = {
        "slug": slug,
        "title": title,
        "blurb": config.get("blurb"),
        "instructions_markdown": read_text(instructions_file),
        "starter_code": read_text(starter_file),
        "example_solution": read_text(example_file),
        "tests": read_text(tests_file),
        "source": config.get("source"),
        "source_url": config.get("source_url"),
        "authors": config.get("authors", []),
        "contributors": config.get("contributors", []),
        "files": config.get("files", {}),
        "license": read_track_license(track_root),
        "upstream_repo": "https://github.com/exercism/csharp",
        "track_root": str(track_root),
        "exercise_dir": str(exercise_dir),
        "artifact_paths": {
            "instructions": str(instructions_file),
            "starter_code": str(starter_file),
            "example_solution": str(example_file),
            "tests": str(tests_file),
            "config": str(config_file),
        },
        "raw_config": config,
    }
    return result


def main() -> int:
    args = parse_args()
    record = extract_exercise(args.slug, args.track_root.expanduser())
    payload = json.dumps(record, ensure_ascii=False, indent=2)

    if args.output:
        args.output.expanduser().write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
