#!/usr/bin/env python3
"""Initialize a F.I.E.L.D. engagement workspace using only the Python standard library."""

import argparse
import json
import os
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE_ROOT = HERE.parent / "templates"
AGENTS = json.loads((HERE / "agents.json").read_text(encoding="utf-8"))["agents"]

def now_utc():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def ask_language():
    while True:
        answer = input("Language / Idioma: 1) English [default]  2) Español\n> ").strip().lower()
        if answer in {"", "1", "en", "english"}:
            return "en"
        if answer in {"2", "es", "español", "spanish"}:
            return "es"
        print("Invalid selection / Selección inválida.")

def slugify(value):
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip()).strip("-").lower()
    return value or "field-engagement"

def select_agent(language):
    prompt = "Choose agent runtime / Elegí runtime del agente:"
    if language == "es":
        prompt = "Elegí runtime del agente / Choose agent runtime:"
    print(prompt)
    for i, agent in enumerate(AGENTS, 1):
        print(f"  {i}) {agent['label']}")
    while True:
        value = input("> ").strip()
        if value.isdigit() and 1 <= int(value) <= len(AGENTS):
            return AGENTS[int(value) - 1]
        found = next((a for a in AGENTS if a["id"] == value), None)
        if found:
            return found
        print("Invalid selection / Selección inválida.")

def instruction_text(language):
    if language == "es":
        return (
            "# Instrucciones de F.I.E.L.D.\n\n"
            "Lee FIELD.md y los registros de .field/ antes de continuar. Usa solo información "
            "aportada o aprobada para este engagement. Distingue hechos, inferencias, supuestos, "
            "propuestas y preguntas abiertas. No inventes evidencia, políticas, aprobaciones, "
            "responsables, fechas ni resultados. No marques artefactos como validados o aprobados "
            "sin confirmación explícita de la persona responsable. Consulta .field/session.json "
            "para conocer el estado durable; al cerrar una sesión, registra evidencia, decisiones, "
            "bloqueos y una siguiente acción acotada en el handoff.\n"
        )
    return (
        "# F.I.E.L.D. instructions\n\n"
        "Read FIELD.md and the .field/ records before continuing. Use only information supplied or "
        "approved for this engagement. Distinguish facts, inferences, assumptions, proposals, and "
        "open questions. Never invent evidence, policies, approvals, owners, dates, or results. Do "
        "not mark artifacts validated or approved without explicit confirmation from the accountable "
        "person. Read .field/session.json for durable state; at session end, record evidence, "
        "decisions, blockers, and one bounded next action in the handoff.\n"
    )

def agent_instruction(language, agent):
    content = instruction_text(language)
    if agent["id"] == "cursor":
        description = (
            "F.I.E.L.D. engagement workflow"
            if language == "en"
            else "Workflow de engagement F.I.E.L.D."
        )
        frontmatter = f"---\ndescription: {description}\nalwaysApply: true\n---\n\n"
        return frontmatter + content
    return content

def initial_session(name, language, agent, created_at):
    return {
        "schema_version": "0.1",
        "status": "not_started",
        "engagement_name": name,
        "locale": language,
        "runtime_id": agent["id"],
        "stage": "F",
        "gate": "G0",
        "active_task": None,
        "expected_artifacts": [],
        "task_owner": None,
        "decision_owner": None,
        "verification_criteria": [],
        "work_completed": [],
        "changed_files": [],
        "evidence_refs": [],
        "decisions": [],
        "blockers": [],
        "next_action": None,
        "created_at": created_at,
        "updated_at": created_at,
        "handoff_history": [],
    }

def localized_readme(language):
    if language == "es":
        return (
            "# Workspace F.I.E.L.D.\n\n"
            "Este workspace contiene FIELD.md, los registros de .field/, las plantillas localizadas "
            "en .field/templates/ y el manifiesto de archivos gestionados. Los IDs de artefactos "
            "son estables. Completa las plantillas con información respaldada por fuentes; no son "
            "aprobaciones ni evidencia.\n\n"
            "- session.json: estado durable propuesto de la sesión.\n"
            "- session-handoff.md: historial legible de handoffs.\n"
            "- manifest.json: idioma, runtime y archivos generados por el inicializador.\n\n"
            "Configura modelo y proveedor dentro del runtime seleccionado. F.I.E.L.D. no llama APIs "
            "de modelos ni almacena credenciales.\n"
        )
    return (
        "# F.I.E.L.D. workspace\n\n"
        "This workspace contains FIELD.md, .field/ records, localized templates in "
        ".field/templates/, and a manifest of managed files. Artifact IDs are stable. Complete "
        "templates with sourced information; they are not approvals or evidence.\n\n"
        "- session.json: proposed durable session state.\n"
        "- session-handoff.md: readable handoff history.\n"
        "- manifest.json: locale, runtime, and files generated by the initializer.\n\n"
        "Configure the model and provider inside the selected runtime. F.I.E.L.D. does not call "
        "model APIs or store credentials.\n"
    )

def localized_field_doc(name, language, agent):
    if language == "es":
        return (
            f"# Engagement F.I.E.L.D.: {name}\n\n"
            "- Idioma: Español\n"
            f"- Runtime del agente: {agent['label']}\n"
            "- Modelo/proveedor: se configura en el agente; F.I.E.L.D. no lo gestiona\n"
            "- Etapa inicial: F — Enmarcar la misión\n"
            "- Estado: Draft\n\n"
            "Completa .field/mission.md. Consulta .field/README.md y las plantillas en "
            ".field/templates/. Conserva evidencia, decisiones y handoffs en sus registros.\n"
        )
    return (
        f"# F.I.E.L.D. engagement: {name}\n\n"
        "- Language: English\n"
        f"- Agent runtime: {agent['label']}\n"
        "- Model/provider: configured in the selected agent; not managed by F.I.E.L.D.\n"
        "- Initial stage: F — Frame the mission\n"
        "- Status: Draft\n\n"
        "Complete .field/mission.md. Read .field/README.md and use the templates in "
        ".field/templates/. Keep evidence, decisions, and handoffs in their records.\n"
    )

def initial_records(language):
    if language == "es":
        return {
            ".field/mission.md": "# Misión\n\nEstado: Draft\n\n",
            ".field/evidence.md": "# Evidencia\n\nEstado: Draft\n\n",
            ".field/decisions.md": "# Decisiones\n\nEstado: Draft\n\n",
            ".field/handoffs.md": "# Handoffs\n\nEstado: Draft\n\n",
            ".field/session-handoff.md": "# Handoff de sesión\n\nSin sesiones registradas.\n",
        }
    return {
        ".field/mission.md": "# Mission\n\nStatus: Draft\n\n",
        ".field/evidence.md": "# Evidence\n\nStatus: Draft\n\n",
        ".field/decisions.md": "# Decisions\n\nStatus: Draft\n\n",
        ".field/handoffs.md": "# Handoffs\n\nStatus: Draft\n\n",
        ".field/session-handoff.md": "# Session handoff\n\nNo sessions recorded.\n",
    }

def localized_templates(language):
    source = TEMPLATE_ROOT / language
    if not source.is_dir():
        raise SystemExit(f"Template locale unavailable / Idioma de plantillas no disponible: {language}")
    files = sorted(source.glob("*.md"))
    if not files:
        raise SystemExit(f"No templates found / No se encontraron plantillas: {source}")
    return {f".field/templates/{item.name}": item.read_text(encoding="utf-8") for item in files}

def build_outputs(name, language, agent):
    created_at = now_utc()
    outputs = {
        agent["instruction_file"]: agent_instruction(language, agent),
        "FIELD.md": localized_field_doc(name, language, agent),
        ".field/README.md": localized_readme(language),
        **initial_records(language),
        **localized_templates(language),
    }
    session = initial_session(name, language, agent, created_at)
    outputs[".field/session.json"] = json.dumps(session, ensure_ascii=False, indent=2) + "\n"
    managed_files = sorted([*outputs.keys(), ".field/manifest.json"])
    manifest = {
        "schema_version": "0.1",
        "project_name": "F.I.E.L.D.",
        "engagement_name": name,
        "created_at": created_at,
        "locale": language,
        "runtime_id": agent["id"],
        "runtime_label": agent["label"],
        "managed_files": managed_files,
    }
    outputs[".field/manifest.json"] = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    return outputs

def ensure_directory(path, created_dirs):
    missing = []
    current = path
    while not current.exists():
        missing.append(current)
        current = current.parent
    if not current.is_dir():
        raise OSError(f"Not a directory / No es un directorio: {current}")
    for directory in reversed(missing):
        directory.mkdir()
        created_dirs.append(directory)

def write_workspace(target, outputs):
    if target.exists() and not target.is_dir():
        raise OSError(f"Destination is not a directory / El destino no es un directorio: {target}")
    conflicts = [relative for relative in outputs if (target / relative).exists()]
    if conflicts:
        message = "Refusing to overwrite / No se sobrescriben archivos:"
        raise FileExistsError(message + "\\n" + "\\n".join(f"- {item}" for item in conflicts))

    ensure_directory(target.parent, [])
    stage = Path(tempfile.mkdtemp(prefix=".f-i-e-l-d-init-", dir=target.parent))
    created_dirs = []
    installed_files = []
    try:
        for relative, content in outputs.items():
            staged_file = stage / relative
            staged_file.parent.mkdir(parents=True, exist_ok=True)
            staged_file.write_text(content, encoding="utf-8")

        ensure_directory(target, created_dirs)
        for relative in sorted(outputs):
            destination = target / relative
            if destination.exists():
                raise FileExistsError(
                    f"Conflict appeared before write / Apareció un conflicto antes de escribir: {relative}"
                )
            ensure_directory(destination.parent, created_dirs)
            os.replace(stage / relative, destination)
            installed_files.append(destination)
    except Exception:
        for path in reversed(installed_files):
            path.unlink(missing_ok=True)
        for directory in reversed(created_dirs):
            try:
                directory.rmdir()
            except OSError:
                pass
        raise
    finally:
        shutil.rmtree(stage, ignore_errors=True)

def main():
    parser = argparse.ArgumentParser(description="Create a F.I.E.L.D. engagement workspace.")
    parser.add_argument("target", nargs="?", help="Destination directory / Directorio de destino")
    args = parser.parse_args()

    language = ask_language()
    agent = select_agent(language)
    name = input("Engagement name / Nombre del engagement: ").strip()
    if not name:
        raise SystemExit("Name required / El nombre es obligatorio.")
    default_target = slugify(name)
    target_input = args.target
    if not target_input:
        target_input = input(
            f"Destination / Destino (default: {default_target}): "
        ).strip() or default_target
    target = Path(target_input).expanduser().resolve()
    outputs = build_outputs(name, language, agent)
    try:
        write_workspace(target, outputs)
    except (OSError, FileExistsError) as exc:
        print(f"F.I.E.L.D.: {exc}")
        raise SystemExit(2) from exc
    created = "Espacio F.I.E.L.D. creado" if language == "es" else "F.I.E.L.D. workspace created"
    print(f"{created} / Workspace: {target}")
    print(f"Agent: {agent['label']} | Language / Idioma: {language}")
    print("Review generated instructions before use / Revisá las instrucciones antes de usarlas.")

if __name__ == "__main__":
    main()
