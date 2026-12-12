"""Renew engine-owned files in an existing F.I.E.L.D. workspace without touching engagement records."""

import json
import os
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from . import field_init
else:
    import field_init

def release(version):
    match = re.match(r"(\d+)\.(\d+)\.(\d+)", str(version))
    if not match:
        raise ValueError(f"Unknown workspace version / Versión de workspace desconocida: {version!r}")
    return tuple(int(part) for part in match.groups())

def plan(root, manifest, outputs, shared):
    """Return [(relative, new text, "create" | "update" | "backup")] and the files that are not ours."""
    managed = set(manifest.get("managed_files") or [])
    recorded = manifest.get("engine_files") or {}
    changes, conflicts = [], []
    for relative, content in outputs.items():
        path = field_init.inside(root, relative)
        if not path.exists():
            changes.append((relative, content, "create"))
            continue
        if relative == shared:
            current = field_init.read_exact(path)
            content = field_init.merge_block(current, content)
        else:
            current = path.read_text(encoding="utf-8", errors="surrogateescape")
        if current == content:
            continue
        if relative not in managed:
            conflicts.append(relative)
        elif relative != shared and recorded.get(relative) == field_init.digest(current):
            changes.append((relative, content, "update"))
        else:
            changes.append((relative, content, "backup"))
    return changes, conflicts

def replace_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=".field-", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
            stream.write(content)
        if path.exists():
            shutil.copymode(path, temporary)
        else:
            os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise

def run(workspace, dry_run=False):
    root = Path(workspace).expanduser().resolve()
    manifest_path = root / ".field" / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError(f"Not a F.I.E.L.D. workspace; run field init / No es un workspace F.I.E.L.D.; ejecutá field init: {root}")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid manifest JSON / JSON de manifiesto inválido: {manifest_path}") from exc
    agent = next((item for item in field_init.AGENTS if item["id"] == manifest.get("runtime_id")), None)
    language = manifest.get("locale")
    if agent is None or language not in ("en", "es"):
        raise ValueError(f"Unknown runtime or language in / Runtime o idioma desconocido en: {manifest_path}")
    es = language == "es"
    before, after = manifest.get("field_version"), field_init.FIELD_VERSION
    if release(before) > release(after):
        raise ValueError(f"The workspace uses a newer version ({before}) than this CLI ({after}); upgrade the CLI first / "
                         "El workspace usa una versión más nueva que la CLI; actualizá primero la CLI.")

    outputs = field_init.engine_outputs(language, agent)
    changes, conflicts = plan(root, manifest, outputs, field_init.shared_file(agent))
    if conflicts:
        raise ValueError("These files exist and were not created by F.I.E.L.D.; move them and retry. Nothing was changed / "
                         "Estos archivos existen y no los creó F.I.E.L.D.; movelos y reintentá. No se cambió nada:\n"
                         + "\n".join(f"- {item}" for item in conflicts))
    print(f"{before} → {after}")
    if not changes and before == after:
        print("El workspace ya está al día." if es else "The workspace is already up to date.")
        return 0
    words = {"create": "crear", "update": "actualizar", "backup": "actualizar, con copia de respaldo"} if es else {
        "create": "create", "update": "update", "backup": "update, with a backup copy"}
    for relative, _, action in changes:
        print(f"- {relative}: {words[action]}")
    if dry_run:
        print("Simulación: no se cambió nada." if es else "Dry run: nothing was changed.")
        return 0

    backups = root / ".field" / "backups" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    saved = [relative for relative, _, action in changes if action == "backup"]
    for relative in saved:
        copy = backups / relative
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / relative, copy)
    for relative, content, _ in changes:
        replace_text(field_init.inside(root, relative), content)
    # Last, so an interrupted upgrade still reports the old version and can be run again.
    renewed = field_init.build_manifest(manifest["engagement_name"], language, agent, manifest.get("created_at"), outputs)
    renewed["upgraded_at"] = field_init.now_utc()
    replace_text(manifest_path, json.dumps(renewed, ensure_ascii=False, indent=2) + "\n")
    if saved:
        print((f"Copias de lo reemplazado: {backups}" if es else f"Copies of replaced files: {backups}"))
    print("Workspace actualizado. No se tocaron artefactos, decisiones, evidencia ni sesión." if es else
          "Workspace upgraded. Artifacts, decisions, evidence, and session were not touched.")
    return 0
