#!/usr/bin/env python3
"""Initialize a F.I.E.L.D. engagement workspace using only the Python standard library."""

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
AGENTS = json.loads((HERE / "agents.json").read_text(encoding="utf-8"))["agents"]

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
        frontmatter = "---\ndescription: F.I.E.L.D. engagement workflow\nalwaysApply: true\n---\n\n"
        return frontmatter + content
    return content

def initial_session(name, language, agent):
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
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
        "updated_at": now,
        "handoff_history": [],
    }

def main():
    parser = argparse.ArgumentParser(description="Create a F.I.E.L.D. engagement workspace.")
    parser.add_argument("target", nargs="?", help="Destination directory")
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

    if language == "es":
        field_doc = (
            f"# Engagement F.I.E.L.D.: {name}\n\n"
            f"- Idioma / Language: Español\n- Runtime del agente / Agent runtime: {agent['label']}\n"
            "- Modelo/proveedor: se configura en el agente; F.I.E.L.D. no lo gestiona\n"
            "- Etapa actual: F — Enmarcar la misión\n- Estado: Draft\n\n"
            "Completa .field/mission.md. Conserva evidencia y decisiones en sus registros.\n"
        )
        records = {
            ".field/mission.md": "# Misión\n\nEstado: Draft\n\n",
            ".field/evidence.md": "# Evidencia\n\nEstado: Draft\n\n",
            ".field/decisions.md": "# Decisiones\n\nEstado: Draft\n\n",
            ".field/handoffs.md": "# Handoffs\n\nEstado: Draft\n\n",
            ".field/session-handoff.md": "# Handoff de sesión\n\nSin sesiones registradas.\n",
        }
        created = "Espacio F.I.E.L.D. creado"
    else:
        field_doc = (
            f"# F.I.E.L.D. engagement: {name}\n\n"
            f"- Language: English\n- Agent runtime: {agent['label']}\n"
            "- Model/provider: configured in the selected agent; not managed by F.I.E.L.D.\n"
            "- Current stage: F — Frame the mission\n- Status: Draft\n\n"
            "Complete .field/mission.md. Keep evidence and decisions in their records.\n"
        )
        records = {
            ".field/mission.md": "# Mission\n\nStatus: Draft\n\n",
            ".field/evidence.md": "# Evidence\n\nStatus: Draft\n\n",
            ".field/decisions.md": "# Decisions\n\nStatus: Draft\n\n",
            ".field/handoffs.md": "# Handoffs\n\nStatus: Draft\n\n",
            ".field/session-handoff.md": "# Session handoff\n\nNo sessions recorded.\n",
        }

    records[".field/session.json"] = json.dumps(
        initial_session(name, language, agent), ensure_ascii=False, indent=2
    ) + "\n"
    outputs = {agent["instruction_file"]: agent_instruction(language, agent), "FIELD.md": field_doc, **records}
    conflicts = [str(Path(item)) for item in outputs if (target / item).exists()]
    if conflicts:
        print("Refusing to overwrite / No se sobrescriben archivos:")
        print("\n".join(f"- {item}" for item in conflicts))
        raise SystemExit(2)

    target.mkdir(parents=True, exist_ok=True)
    for relative, content in outputs.items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"{created if language == 'es' else 'F.I.E.L.D. workspace created'} / Workspace: {target}")
    print(f"Agent: {agent['label']} | Language / Idioma: {language}")
    print("Review generated instructions before use / Revisá las instrucciones antes de usarlas.")

if __name__ == "__main__":
    main()
