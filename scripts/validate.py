#!/usr/bin/env python3
"""Validador standalone (sin Django) para repositorios de contenido Protoboard Content Spec v1."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

import yaml

VALID_TYPES = {'text', 'activity', 'video', 'quiz', 'prog', 'program'}
TYPE_ALIASES = {'program': 'prog', 'activity': 'text'}
CANONICAL_PREFIX_BY_TYPE = {
    'text': '/activity/',
    'video': '/video/',
    'quiz': '/quiz/',
    'prog': '/program/',
}
VALID_LEVELS = {'principiante', 'intermedio', 'avanzado'}
VALID_STATUSES = {'active', 'draft', 'deprecated'}
VALID_ROUTE_STATUSES = {'draft', 'published'}
VALID_ROUTE_PATTERNS = {
    'linear',
    'multi-unit',
    'diagnostic-remedial',
    'branching',
    'elective-quota',
    'profile-adaptive',
    'hybrid',
}
VALID_RULE_MODES = {'all', 'any'}
VALID_RULE_SCOPES = {'activity', 'user'}
VALID_RULE_OPERATORS = {'==', '!=', '>', '>=', '<', '<=', 'in', 'not_in'}
VALID_RULE_ACTIONS = {'', 'enabled', 'disabled', 'skip', 'stopForwardTraversal', 'hiddenFromChoice'}
VALID_INTERACTIONS = {'simpleChoice', 'choiceInteraction', 'textEntryInteraction'}

URI_RE = re.compile(r'^/(activity|video|quiz|program|prog)/[0-9a-zA-Z_/-]+$')
SLUG_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
IMAGE_RE = re.compile(r'^(https://|\./).+')
ROLLUP_RE = re.compile(r'^completed IF (All|Any|AT LEAST \d+(?:\.\d+)? (?:COUNT|PERCENT)) completed$')


def _slugify(value: str) -> str:
    return re.sub(r'[^a-zA-Z0-9]+', '-', (value or '').strip().lower()).strip('-') or 'item'


def _has_file(folder: Path, prefix: str) -> bool:
    return any(p.is_file() for p in folder.glob(f'{prefix}*'))


def validate_activity(folder: Path) -> tuple[list[str], list[str], dict[str, Any] | None]:
    errors: list[str] = []
    warnings: list[str] = []
    yml = folder / 'activity.yml'
    if not yml.is_file():
        return [f"{folder}: falta 'activity.yml'."], warnings, None

    try:
        raw = yaml.safe_load(yml.read_text(encoding='utf-8'))
    except yaml.YAMLError as exc:
        return [f"{yml}: YAML inválido ({exc})."], warnings, None

    if not isinstance(raw, dict):
        return [f"{yml}: la raíz debe ser un objeto YAML."], warnings, None

    uri = str(raw.get('uri') or raw.get('_id') or '').strip()
    if not uri:
        errors.append(f"{yml}: falta 'uri'.")
    elif not URI_RE.match(uri):
        errors.append(f"{yml}: 'uri' inválido '{uri}'.")

    raw_type = str(raw.get('type') or '').strip().lower()
    if raw_type not in VALID_TYPES:
        errors.append(f"{yml}: 'type' inválido '{raw_type}' (usa text | video | quiz | prog).")
    act_type = TYPE_ALIASES.get(raw_type, raw_type)

    expected_prefix = CANONICAL_PREFIX_BY_TYPE.get(act_type)
    if uri and expected_prefix and not uri.startswith(expected_prefix):
        warnings.append(f"{yml}: prefijo recomendado para '{act_type}' es '{expected_prefix}' (actual: '{uri}').")

    title = str(raw.get('title') or '').strip()
    if len(title) < 2:
        errors.append(f"{yml}: falta 'title'.")

    level = str(raw.get('level') or '').strip().lower()
    if level and level not in VALID_LEVELS:
        warnings.append(f"{yml}: 'level'='{level}' fuera de {sorted(VALID_LEVELS)}.")
    elif not level:
        warnings.append(f"{yml}: falta 'level'.")

    status = str(raw.get('status') or '').strip().lower()
    if status and status not in VALID_STATUSES:
        errors.append(f"{yml}: 'status'='{status}' inválido.")

    image = raw.get('image')
    if image:
        img_str = str(image).strip()
        if not IMAGE_RE.match(img_str):
            errors.append(f"{yml}: 'image' debe comenzar con 'https://' o './'.")
        elif img_str.startswith('./') and not (folder / img_str[2:]).is_file():
            errors.append(f"{yml}: imagen local '{img_str}' no encontrada.")

    if not raw.get('description'):
        warnings.append(f"{yml}: falta 'description'.")
    if not raw.get('license'):
        warnings.append(f"{yml}: falta 'license'.")

    ai_gen = raw.get('ai_generation')
    if isinstance(ai_gen, dict) and ai_gen.get('used') and not ai_gen.get('human_reviewed'):
        warnings.append(f"{yml}: pendiente de revisión humana (human_reviewed: false).")

    if act_type == 'text' and not _has_file(folder, 'content'):
        errors.append(f"{folder}: actividad 'text' requiere 'content.md'.")
    elif act_type == 'video' and not raw.get('youtube_id'):
        errors.append(f"{yml}: actividad 'video' requiere 'youtube_id'.")
    elif act_type == 'prog':
        if not raw.get('lang'):
            errors.append(f"{yml}: actividad 'prog' requiere 'lang'.")
        for req in ('instructions', 'initial_code', 'correct_code', 'unit_test'):
            if not _has_file(folder, req):
                errors.append(f"{folder}: actividad 'prog' requiere '{req}.*'.")
        steps = raw.get('steps')
        declared_step_ids: set[str] = set()
        if steps is not None:
            if not isinstance(steps, list):
                errors.append(f"{yml}: 'steps' debe ser una lista.")
            else:
                for idx, st in enumerate(steps, start=1):
                    if not isinstance(st, dict):
                        errors.append(f"{yml}: steps[{idx}] debe ser un objeto.")
                        continue
                    sid = str(st.get('id') or '').strip()
                    stitle = str(st.get('title') or '').strip()
                    if not sid:
                        errors.append(f"{yml}: steps[{idx}] requiere 'id'.")
                    elif sid in declared_step_ids:
                        errors.append(f"{yml}: steps[{idx}].id='{sid}' duplicado.")
                    else:
                        declared_step_ids.add(sid)
                    if not stitle:
                        errors.append(f"{yml}: steps[{idx}] requiere 'title'.")
                    stests = st.get('tests')
                    if stests is not None and not isinstance(stests, list):
                        errors.append(f"{yml}: steps[{idx}].tests debe ser una lista.")
        test_cases = raw.get('test_cases')
        if test_cases is not None:
            if not isinstance(test_cases, dict):
                errors.append(f"{yml}: 'test_cases' debe ser un mapeo.")
            else:
                for tc_id, tc_meta in test_cases.items():
                    if not isinstance(tc_meta, dict):
                        errors.append(f"{yml}: test_cases['{tc_id}'] debe ser un objeto.")
                        continue
                    tc_step = str(tc_meta.get('step_id') or '').strip()
                    if tc_step and declared_step_ids and tc_step not in declared_step_ids:
                        errors.append(f"{yml}: test_cases['{tc_id}'].step_id='{tc_step}' no existe en 'steps'.")
    elif act_type == 'quiz':
        qs = raw.get('questions')
        if not isinstance(qs, list) or not qs:
            errors.append(f"{yml}: actividad 'quiz' requiere lista 'questions'.")
        else:
            sat = raw.get('satisfied_at_least')
            if sat is not None and (not isinstance(sat, int) or sat < 1 or sat > len(qs)):
                errors.append(f"{yml}: 'satisfied_at_least' ({sat}) fuera de rango 1..{len(qs)}.")
            for idx, q in enumerate(qs, start=1):
                if not isinstance(q, dict) or not q.get('question'):
                    errors.append(f"{yml}: questions[{idx}] inválida.")
                    continue
                q_content = q.get('content')
                if q_content is not None:
                    if not isinstance(q_content, str):
                        errors.append(f"{yml}: questions[{idx}].content debe ser una cadena Markdown.")
                    elif len(q_content.strip().splitlines()) > 25:
                        warnings.append(
                            f"{yml}: questions[{idx}].content supera 25 líneas; reserva este campo para fragmentos cortos y usa content.md para contexto extenso."
                        )
                q_expl = q.get('explanation')
                if q_expl is not None and not isinstance(q_expl, str):
                    errors.append(f"{yml}: questions[{idx}].explanation debe ser una cadena.")
                inter = q.get('interaction')
                if inter not in VALID_INTERACTIONS:
                    errors.append(f"{yml}: questions[{idx}].interaction='{inter}' inválido.")
                elif inter in {'simpleChoice', 'choiceInteraction'}:
                    opts, ans = q.get('options'), q.get('answer')
                    if not isinstance(opts, list) or len(opts) < 2:
                        errors.append(f"{yml}: questions[{idx}] requiere >= 2 opciones.")
                    if not isinstance(ans, list) or (isinstance(opts, list) and len(ans) != len(opts)) or not any(a == 1 for a in ans):
                        errors.append(f"{yml}: questions[{idx}].answer desalineado o sin opción correcta.")
                elif inter == 'textEntryInteraction' and not q.get('answer') and not q.get('answer_text'):
                    errors.append(f"{yml}: questions[{idx}] requiere 'answer' o 'answer_text'.")

    return errors, warnings, {'uri': uri, 'type': act_type, 'lang': str(raw.get('lang') or '').lower(), 'folder': folder}


def _validate_rule(rule: Any, ctx: str, errors: list[str], valid_uris: set[str]):
    if isinstance(rule, str):
        if not rule.strip():
            return
        try:
            rule = json.loads(rule)
        except json.JSONDecodeError as exc:
            errors.append(f"{ctx}: JSON inválido en rules ({exc}).")
            return
    if not isinstance(rule, dict):
        errors.append(f"{ctx}: 'rules' debe ser objeto YAML/JSON.")
        return
    if rule.get('mode') not in VALID_RULE_MODES:
        errors.append(f"{ctx}: rules.mode inválido.")
    if rule.get('then') not in VALID_RULE_ACTIONS or not rule.get('then'):
        errors.append(f"{ctx}: rules.then inválido.")
    if rule.get('else', '') not in VALID_RULE_ACTIONS:
        errors.append(f"{ctx}: rules.else inválido.")
    conds = rule.get('conditions')
    if not isinstance(conds, list) or not conds:
        errors.append(f"{ctx}: rules.conditions debe ser lista no vacía.")
        return
    for idx, c in enumerate(conds, start=1):
        if not isinstance(c, dict):
            errors.append(f"{ctx}: rules.conditions[{idx}] debe ser objeto.")
            continue
        if c.get('scope') not in VALID_RULE_SCOPES:
            errors.append(f"{ctx}: rules.conditions[{idx}].scope inválido.")
        if c.get('scope') == 'activity':
            u = str(c.get('uri') or '').strip()
            if not u or u not in valid_uris:
                errors.append(f"{ctx}: rules.conditions[{idx}] referencia URI inexistente '{u}'.")
        if c.get('operator') not in VALID_RULE_OPERATORS:
            errors.append(f"{ctx}: rules.conditions[{idx}].operator inválido.")
        if not c.get('field') or 'value' not in c:
            errors.append(f"{ctx}: rules.conditions[{idx}] requiere 'field' y 'value'.")


def validate_route(route_path: Path, known_uris: set[str]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = yaml.safe_load(route_path.read_text(encoding='utf-8'))
    except yaml.YAMLError as exc:
        return [f"{route_path}: YAML inválido ({exc})."], warnings

    if not isinstance(data, dict):
        return [f"{route_path}: la raíz debe ser un objeto YAML."], warnings

    slug = str(data.get('slug') or '').strip()
    if not SLUG_RE.match(slug):
        errors.append(f"{route_path}: 'slug' debe ser kebab-case.")
    if not data.get('title'):
        errors.append(f"{route_path}: falta 'title'.")
    if data.get('status') and str(data['status']).lower() not in VALID_ROUTE_STATUSES:
        errors.append(f"{route_path}: 'status' inválido.")
    if data.get('pattern') and str(data['pattern']).strip().lower() not in VALID_ROUTE_PATTERNS:
        errors.append(f"{route_path}: 'pattern'='{data['pattern']}' inválido.")
    modules = data.get('modules') or []
    if not modules:
        errors.append(f"{route_path}: falta 'modules' con al menos un módulo.")
        return errors, warnings

    tree_uris: set[str] = {str(data.get('uri') or f'/activity/{slug}')}

    def _is_submod(entry: dict[str, Any]) -> bool:
        return any(k in entry for k in ('modules', 'items', 'children')) or ('name' in entry and not entry.get('uri'))

    def _collect_uris(mod: dict[str, Any], idx: int, parent_prefix: str):
        mid = _slugify(str(mod.get('id') or f'mod-{idx}'))
        prefix = f'{parent_prefix}-{mid}'
        tree_uris.add(str(mod.get('uri') or f'/activity/{prefix}'))
        if mod.get('children'):
            for c_idx, entry in enumerate(mod.get('children') or [], start=1):
                if isinstance(entry, dict):
                    if _is_submod(entry):
                        _collect_uris(entry, c_idx, prefix)
                    elif entry.get('uri'):
                        tree_uris.add(str(entry['uri']).strip())
        else:
            for it in mod.get('items') or []:
                u = str(it.get('uri') or '').strip()
                if u:
                    tree_uris.add(u)
            for s_idx, sub in enumerate(mod.get('modules') or [], start=1):
                if isinstance(sub, dict):
                    _collect_uris(sub, s_idx, prefix)

    for idx, m in enumerate(modules, start=1):
        if isinstance(m, dict):
            _collect_uris(m, idx, slug)

    valid_rule_uris = known_uris | tree_uris

    def _check_item(it: dict[str, Any], parent_name: str):
        u = str(it.get('uri') or '').strip()
        if not u or u not in known_uris:
            errors.append(f"{route_path} ({parent_name}): actividad '{u}' no encontrada en las colecciones.")
        if it.get('rules'):
            _validate_rule(it['rules'], f"{route_path} ({u})", errors, valid_rule_uris)

    def _check_mod(mod: dict[str, Any], idx: int):
        mname = mod.get('name') or f'mod-{idx}'
        rollup = str(mod.get('rollup_rule') or '').strip()
        if rollup and not ROLLUP_RE.match(rollup):
            errors.append(f"{route_path} ({mname}): rollup_rule inválida '{rollup}'.")
        if mod.get('rules'):
            _validate_rule(mod['rules'], f"{route_path} ({mname})", errors, valid_rule_uris)
        if mod.get('children'):
            for c_idx, entry in enumerate(mod.get('children') or [], start=1):
                if isinstance(entry, dict):
                    if _is_submod(entry):
                        _check_mod(entry, c_idx)
                    else:
                        _check_item(entry, mname)
        else:
            for it in mod.get('items') or []:
                if isinstance(it, dict):
                    _check_item(it, mname)
            for s_idx, sub in enumerate(mod.get('modules') or [], start=1):
                if isinstance(sub, dict):
                    _check_mod(sub, s_idx)

    for idx, m in enumerate(modules, start=1):
        if isinstance(m, dict):
            _check_mod(m, idx)

    return errors, warnings


def run_python_exercise_check(folder: Path) -> list[str]:
    errors: list[str] = []
    init_src = (folder / 'initial_code.py').read_text(encoding='utf-8')
    corr_src = (folder / 'correct_code.py').read_text(encoding='utf-8')
    test_src = (folder / 'unit_test.py').read_text(encoding='utf-8')

    for label, src, expect_ok in [('initial_code.py', init_src, False), ('correct_code.py', corr_src, True)]:
        ns: dict[str, Any] = {'unittest': unittest}
        try:
            exec(src + '\n' + test_src, ns)
            suite = unittest.TestLoader().loadTestsFromTestCase(ns['Test'])
            res = unittest.TestResult()
            suite.run(res)
        except Exception as exc:
            errors.append(f"{folder.name} [{label}]: error al ejecutar pruebas ({exc}).")
            continue

        if expect_ok and not res.wasSuccessful():
            errors.append(
                f"{folder.name} [{label}]: se esperaba 100% aprobadas, fallaron {len(res.failures) + len(res.errors)}/{res.testsRun}."
            )
        if not expect_ok and (len(res.failures) + len(res.errors) != res.testsRun or res.testsRun == 0):
            errors.append(
                f"{folder.name} [{label}]: el código inicial debe fallar el 100% de las pruebas ({res.testsRun} pruebas)."
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida un repositorio de contenido Protoboard (manifest.yml).")
    parser.add_argument('repo', nargs='?', default='.', help="Ruta al repositorio con manifest.yml (default: .)")
    parser.add_argument('--run-tests', action='store_true', help="Ejecuta pruebas de ejercicios Python (initial falla, correct pasa).")
    parser.add_argument('--strict', action='store_true', help="Convierte advertencias en errores.")
    args = parser.parse_args()

    repo = Path(args.repo).expanduser().resolve()
    manifest_path = repo / 'manifest.yml'
    if not manifest_path.is_file():
        print(f"ERR   No se encontró {manifest_path}", file=sys.stderr)
        return 1

    manifest = yaml.safe_load(manifest_path.read_text(encoding='utf-8')) or {}
    errors: list[str] = []
    warnings: list[str] = []
    known_uris: set[str] = set()
    seen_uris: dict[str, Path] = {}
    prog_activities: list[dict[str, Any]] = []

    activity_dirs: list[Path] = []
    for rel in manifest.get('collections') or []:
        col = (repo / str(rel)).resolve()
        if not col.exists():
            errors.append(f"{manifest_path}: colección no encontrada '{rel}'.")
            continue
        if (col / 'activity.yml').is_file():
            activity_dirs.append(col)
        else:
            activity_dirs.extend(p.parent for p in sorted(col.glob('*/activity.yml')))

    for folder in activity_dirs:
        errs, warns, info = validate_activity(folder)
        errors.extend(errs)
        warnings.extend(warns)
        if info and info['uri']:
            u = info['uri']
            if u in seen_uris:
                errors.append(f"URI duplicada '{u}' en {folder} y {seen_uris[u]}.")
            seen_uris[u] = folder
            known_uris.add(u)
            if info['type'] == 'prog':
                prog_activities.append(info)

    route_files: list[Path] = []
    routes_dir = manifest.get('routes_dir')
    if routes_dir:
        rdir = (repo / str(routes_dir)).resolve()
        if rdir.is_dir():
            route_files.extend(sorted(list(rdir.glob('*.yml')) + list(rdir.glob('*.yaml'))))
        else:
            errors.append(f"{manifest_path}: routes_dir no encontrado '{routes_dir}'.")

    for rf in route_files:
        errs, warns = validate_route(rf, known_uris)
        errors.extend(errs)
        warnings.extend(warns)

    tested = 0
    if args.run_tests:
        for act in prog_activities:
            if act['lang'] == 'python':
                tested += 1
                errors.extend(run_python_exercise_check(act['folder']))

    if args.strict and warnings:
        errors.extend(f"[strict] {w}" for w in warnings)
        warnings = []

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERR   {e}", file=sys.stderr)

    print(
        f"Validación completada: {len(activity_dirs)} actividad(es), {len(route_files)} ruta(s), "
        f"{tested} ejercicio(s) probados — {len(errors)} error(es), {len(warnings)} advertencia(s)."
    )
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
