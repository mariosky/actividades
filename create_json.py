#!/usr/bin/env python3
"""Compila actividades fuente (activity.yml + Markdown + código) a JSON para Protoboard."""

import argparse
import json
from pathlib import Path

import yaml

ACTIVITY_FIELDS = {
    'activity': ['content'],
    'text': ['content'],
    'video': ['content'],
    'program': ['unit_test', 'initial_code', 'correct_code', 'instructions', 'reg_exp'],
    'prog': ['unit_test', 'initial_code', 'correct_code', 'instructions', 'reg_exp'],
    'quiz': ['content'],
}

MARKDOWN_FIELDS = {'content', 'instructions'}
REQUIRED_KEYS = ('_id', 'uri', 'type', 'title')

CONCATENATE_PROFILES = {
    'exercise_concept': {
        'instructions': ['introduction', 'instructions', 'hints'],
    },
}


def _render_markdown(raw_text: str) -> str:
    try:
        import markdown
        extensions = ['tables', 'footnotes']
        try:
            import pymdownx.superfences  # noqa: F401
            extensions.insert(0, 'pymdownx.superfences')
        except ImportError:
            extensions.insert(0, 'fenced_code')
        return markdown.markdown(raw_text, extensions=extensions)
    except ImportError:
        import markdown2
        return markdown2.markdown(raw_text, extras=['fenced-code-blocks', 'tables', 'footnotes'])


def _read_first_matching(activity_dir: Path, field: str) -> str | None:
    matches = sorted(p for p in activity_dir.glob(f'{field}*') if p.is_file())
    if not matches:
        return None
    return matches[0].read_text(encoding='utf-8')


def build_activity_dict(
    activity_dir: Path,
    activity_type: str | None = None,
    profile: str | None = None,
) -> dict:
    yml_path = activity_dir / 'activity.yml'
    if not yml_path.is_file():
        raise FileNotFoundError(f"No se encontró {yml_path}")

    with yml_path.open('r', encoding='utf-8') as handle:
        activity = yaml.safe_load(handle) or {}

    resolved_type = activity_type or activity.get('type')
    if resolved_type not in ACTIVITY_FIELDS:
        raise ValueError(
            f"Tipo de actividad no soportado '{resolved_type}' en {yml_path}. "
            f"Opciones: {sorted(ACTIVITY_FIELDS)}"
        )

    effective_profile = profile
    if effective_profile is None and activity.get('exercise_kind') == 'concept':
        effective_profile = 'exercise_concept'

    concatenate = CONCATENATE_PROFILES.get(effective_profile, {})

    for field in ACTIVITY_FIELDS[resolved_type]:
        if field in concatenate:
            parts = []
            for source_key in concatenate[field]:
                raw_part = _read_first_matching(activity_dir, source_key)
                if raw_part and raw_part.strip():
                    parts.append(raw_part.strip())
            if parts:
                combined = '\n\n'.join(parts)
                activity[field] = _render_markdown(combined) if field in MARKDOWN_FIELDS else combined
            continue

        raw = _read_first_matching(activity_dir, field)
        if raw is None:
            continue
        activity[field] = _render_markdown(raw) if field in MARKDOWN_FIELDS else raw

    if resolved_type == 'quiz' and not activity.get('questions'):
        q_path = activity_dir / 'questions.json'
        if q_path.is_file():
            raw_q = q_path.read_text(encoding='utf-8').strip()
            if not raw_q.startswith('{') and not raw_q.startswith('['):
                raw_q = '{' + raw_q + '}'
            parsed = json.loads(raw_q)
            activity['questions'] = parsed['questions'] if isinstance(parsed, dict) and 'questions' in parsed else parsed

    if not activity.get('uri') and activity.get('_id'):
        activity['uri'] = activity['_id']

    missing = [k for k in REQUIRED_KEYS if not activity.get(k)]
    if missing:
        raise ValueError(f"{yml_path} carece de campos obligatorios: {', '.join(missing)}")

    return activity


def to_json(activity_type: str | None, path: str | Path, profile: str | None = None) -> str:
    activity_dir = Path(path).expanduser().resolve()
    activity = build_activity_dict(activity_dir, activity_type=activity_type, profile=profile)
    return json.dumps(activity, ensure_ascii=False, indent=2)


def build_all(root: Path, out_dir: Path, profile: str | None = None) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    generated = []
    for yml_path in sorted(root.glob('*/activity.yml')):
        activity_dir = yml_path.parent
        activity = build_activity_dict(activity_dir, profile=profile)
        target = out_dir / f'{activity_dir.name}.json'
        target.write_text(json.dumps(activity, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        generated.append(target)
        print(f"OK   {activity_dir.name} -> {target} ({activity['_id']})")
    return generated


def main():
    parser = argparse.ArgumentParser(
        description="Genera archivos JSON de actividades para Protoboard a partir de YAML, Markdown y código."
    )
    parser.add_argument(
        'target',
        nargs='*',
        help="Uso: [tipo] <directorio>  o  --all [directorio_raiz]",
    )
    parser.add_argument(
        '--profile',
        choices=sorted(CONCATENATE_PROFILES),
        default=None,
        help="Perfil opcional de concatenación de archivos fuente (por defecto se detecta 'exercise_concept' si exercise_kind=concept).",
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help="Compila todas las carpetas con activity.yml en el directorio indicado (por defecto: .).",
    )
    parser.add_argument(
        '--out-dir',
        type=Path,
        default=None,
        help="Directorio de salida para los JSON generados (por defecto: junto a cada carpeta o ./dist con --all).",
    )
    args = parser.parse_args()

    if args.all:
        root = Path(args.target[0] if args.target else '.').expanduser().resolve()
        out_dir = (args.out_dir or (root / 'dist')).expanduser().resolve()
        generated = build_all(root, out_dir, profile=args.profile)
        print(f"\nGenerados {len(generated)} archivo(s) en {out_dir}")
        return

    if len(args.target) == 1:
        activity_type = None
        path_arg = args.target[0]
    elif len(args.target) == 2:
        activity_type, path_arg = args.target
    else:
        parser.error("Debes proporcionar '<directorio>', '<tipo> <directorio>' o usar '--all [directorio]'.")

    activity_dir = Path(path_arg).expanduser().resolve()
    json_object = to_json(activity_type, activity_dir, profile=args.profile)
    if args.out_dir:
        out_dir = args.out_dir.expanduser().resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f'{activity_dir.name}.json'
    else:
        out_file = activity_dir.parent / f'{activity_dir.name}.json'

    out_file.write_text(json_object + '\n', encoding='utf-8')
    print(f"OK   {activity_dir.name} -> {out_file}")


if __name__ == '__main__':
    main()
