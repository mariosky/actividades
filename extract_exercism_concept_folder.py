#!/usr/bin/env python3
"""Create a standard Protoboard source folder from an Exercism C# concept exercise."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path
from uuid import uuid4


DEFAULT_TRACK_ROOT = Path.home() / "csharp"
DEFAULT_OUTPUT_ROOT = Path.home() / "actividades" / "exercism"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a standard source folder from an Exercism C# concept exercise.",
    )
    parser.add_argument("slug", help="Exercise slug, for example 'annalyns-infiltration'.")
    parser.add_argument(
        "--track-root",
        type=Path,
        default=DEFAULT_TRACK_ROOT,
        help="Path to the local Exercism C# track checkout.",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        default=DEFAULT_OUTPUT_ROOT,
        help="Directory where the standard folder will be created.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace the destination folder if it already exists.",
    )
    return parser.parse_args()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip() + "\n"


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def title_from_slug(slug: str) -> str:
    return slug.replace("-", " ").title()


def require_file(path: Path, label: str) -> Path:
    if not path.exists():
        raise FileNotFoundError(f"Missing {label}: {path}")
    return path


def optional_file(path: Path) -> Path | None:
    return path if path.exists() else None


def find_stub_file(exercise_dir: Path) -> Path:
    matches = sorted(
        path
        for path in exercise_dir.glob("*.cs")
        if not path.name.endswith("Tests.cs")
    )
    if not matches:
        raise FileNotFoundError(f"Missing starter code file in {exercise_dir}")
    return matches[0]


def find_tests_file(exercise_dir: Path) -> Path:
    matches = sorted(exercise_dir.glob("*Tests.cs"))
    if not matches:
        raise FileNotFoundError(f"Missing tests file in {exercise_dir}")
    return matches[0]


def read_track_license(track_root: Path) -> str:
    license_path = require_file(track_root / "LICENSE", "track license")
    for line in license_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped:
            return stripped
    raise ValueError(f"Track license is empty: {license_path}")


def scalar_to_yaml(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)

    text = str(value)
    if text == "":
        return '\"\"'
    if any(ch in text for ch in [":", "#", "{", "}", "[", "]", ",", "\n", '"', "'"]):
        return json.dumps(text, ensure_ascii=False)
    return text


def yaml_lines(data, indent: int = 0) -> list[str]:
    prefix = " " * indent
    lines: list[str] = []

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                lines.append(f"{prefix}{key}:")
                lines.extend(yaml_lines(value, indent + 2))
            else:
                lines.append(f"{prefix}{key}: {scalar_to_yaml(value)}")
        return lines

    if isinstance(data, list):
        for item in data:
            if isinstance(item, dict):
                lines.append(f"{prefix}-")
                lines.extend(yaml_lines(item, indent + 2))
            elif isinstance(item, list):
                lines.append(f"{prefix}-")
                lines.extend(yaml_lines(item, indent + 2))
            else:
                lines.append(f"{prefix}- {scalar_to_yaml(item)}")
        return lines

    lines.append(f"{prefix}{scalar_to_yaml(data)}")
    return lines


def build_activity_metadata(slug: str, config: dict, license_name: str) -> dict:
    activity_uri = f"/program/{uuid4()}"
    authors = config.get("authors") or []
    author_name = ", ".join(authors) if authors else "Exercism / autor original"
    contributors = [{"name": author_name, "role": "source-author"}]

    metadata = {
        "_id": activity_uri,
        "uri": activity_uri,
        "title": config.get("title") or title_from_slug(slug),
        "description": config.get("blurb") or "",
        "type": "prog",
        "lang": "csharp",
        "level": "principiante",
        "tags": ["csharp", "exercism", "concept"],
        "exercise_kind": "concept",
        "source": "Exercism C# Track",
        "source_url": "https://github.com/exercism/csharp",
        "license": license_name,
        "author": author_name,
        "contributors": contributors,
        "adaptation": {
            "adapted_from": slug,
            "track": "concept",
        },
    }

    if config.get("source_url"):
        metadata["upstream_exercise_url"] = config["source_url"]
    if config.get("source"):
        metadata["upstream_source"] = config["source"]
    if config.get("contributors"):
        metadata["upstream_contributors"] = config["contributors"]
        contributors.extend(
            {"name": contributor, "role": "upstream-contributor"}
            for contributor in config["contributors"]
        )
    if config.get("concepts"):
        metadata["concepts"] = config["concepts"]
    if config.get("prerequisites"):
        metadata["prerequisites"] = config["prerequisites"]

    return metadata


def sanitize_test_code(raw_text: str) -> str:
    lines = []
    for line in raw_text.splitlines():
        if line.strip() == "using Exercism.Tests;":
            continue
        if re.match(r"^\s*\[Task\(\d+\)\]\s*$", line):
            continue
        lines.append(line)
    return "\n".join(lines).strip() + "\n"


def write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def copy_if_present(source: Path | None, destination: Path) -> None:
    if source is not None:
        write_text(destination, read_text(source))


def create_standard_folder(slug: str, track_root: Path, output_root: Path, force: bool) -> Path:
    exercise_dir = track_root / "exercises" / "concept" / slug
    require_file(exercise_dir, "exercise directory")

    introduction_src = require_file(exercise_dir / ".docs" / "introduction.md", "introduction")
    instructions_src = require_file(exercise_dir / ".docs" / "instructions.md", "instructions")
    hints_src = optional_file(exercise_dir / ".docs" / "hints.md")
    design_src = require_file(exercise_dir / ".meta" / "design.md", "design")
    exemplar_src = require_file(exercise_dir / ".meta" / "Exemplar.cs", "exemplar solution")
    config_src = require_file(exercise_dir / ".meta" / "config.json", "exercise metadata")
    starter_src = find_stub_file(exercise_dir)
    tests_src = find_tests_file(exercise_dir)

    destination = output_root / slug
    if destination.exists():
        if not force:
            raise FileExistsError(
                f"Destination already exists: {destination}. Use --force to replace it.",
            )
        shutil.rmtree(destination)

    destination.mkdir(parents=True, exist_ok=True)

    config = load_json(config_src)
    license_name = read_track_license(track_root)
    activity_metadata = build_activity_metadata(slug, config, license_name)

    write_text(destination / "activity.yml", "\n".join(yaml_lines(activity_metadata)) + "\n")
    write_text(destination / "introduction.md", read_text(introduction_src))
    write_text(destination / "instructions.md", read_text(instructions_src))
    copy_if_present(hints_src, destination / "hints.md")
    write_text(destination / "design.md", read_text(design_src))
    write_text(destination / "initial_code.cs", read_text(starter_src))
    write_text(destination / "correct_code.cs", read_text(exemplar_src))
    write_text(destination / "unit_test.cs", sanitize_test_code(read_text(tests_src)))

    return destination


def main() -> int:
    args = parse_args()
    destination = create_standard_folder(
        slug=args.slug,
        track_root=args.track_root.expanduser(),
        output_root=args.output_root.expanduser(),
        force=args.force,
    )
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
