import argparse
import glob
import json
from pathlib import Path

import markdown
import yaml

activity_types = {
    'activity': ['content'],
    'video': ['content'],
    'program': ['unit_test', 'initial_code', 'instructions', 'reg_exp'],
    'quiz': ['content'],
}

markdown_files = ['content', 'instructions']

concatenate_profiles = {
    'exercise_concept': {
        'instructions': ['introduction', 'instructions', 'hints'],
    },
}


def render_value(file_key, raw_text):
    if file_key in markdown_files:
        return markdown.markdown(
            raw_text,
            extensions=['pymdownx.superfences', 'tables', 'footnotes'],
        )
    return raw_text


def read_first_matching(path, file_key):
    files = glob.glob(f'{path}{file_key}*')
    if not files:
        return None

    with open(files[0], encoding='utf-8') as source_file:
        return source_file.read()


def to_json(activity_type, path, profile=None):
    with open(f'{path}activity.yml', encoding='utf-8') as yaml_file:
        activity = yaml.safe_load(yaml_file)

    concatenate = concatenate_profiles.get(profile, {})
    concatenated_targets = set(concatenate)

    for file_key in activity_types[activity_type]:
        if file_key in concatenated_targets:
            parts = []
            for source_key in concatenate[file_key]:
                raw_value = read_first_matching(path, source_key)
                if raw_value:
                    parts.append(raw_value.strip())
            if parts:
                activity[file_key] = render_value(file_key, '\n\n'.join(parts))
            continue

        raw_value = read_first_matching(path, file_key)
        if raw_value is None:
            continue
        activity[file_key] = render_value(file_key, raw_value)

    json_activity = json.dumps(activity)
    return json_activity


if __name__ == "__main__":
    description = "Programa para generar el archivo json de una actividad a partir de archivos de markdown, yaml y html."
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        'activity_type',
        choices=['activity', 'video', 'program', 'quiz'],
        help='se debe especificar como primer argumento el tipo de actividad, opciones: activity, video, program, quiz',
    )
    parser.add_argument(
        'path',
        type=str,
        help='se debe especificar el directorio donde se encuentran los archivos de la actividad',
    )
    parser.add_argument(
        '--profile',
        choices=sorted(concatenate_profiles),
        default=None,
        help='perfil opcional de concatenacion de archivos fuente antes de generar el JSON',
    )
    args = parser.parse_args()

    normalized_path = args.path if args.path.endswith('/') else f'{args.path}/'
    json_object = to_json(args.activity_type, normalized_path, profile=args.profile)
    file_name = str(Path(normalized_path).resolve()) + '.json'
    with open(file_name, 'w', encoding='utf-8') as outfile:
        outfile.write(json_object)
