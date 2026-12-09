#!/usr/bin/env python3
"""Initialize a FIELD engagement workspace using only the Python standard library."""

import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
AGENTS = json.loads((HERE / "agents.json").read_text(encoding="utf-8"))["agents"]

def ask_language():
    answer = input("Language / Idioma: 1) English [default]  2) Español\n> ").strip().lower()
    return "es" if answer in {"2", "es", "español", "spanish"} else "en"

def slugify(value):
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip()).strip("-").lower()
    return value or "field-engagement"

def select_agent():
    print("Choose agent runtime / Elegí runtime del agente:")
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
            "# Instrucciones de FIELD\n\n"
            "Lee FIELD.md y los registros de .field/ antes de continuar. Usa solo información "
            "aportada o aprobada para este engagement. Distingue hechos, inferencias, supuestos, "
            "propuestas y preguntas abiertas. No inventes evidencia, políticas, aprobaciones, "
            "responsables, fechas ni resultados. No marques artefactos como validados o aprobados "
            "sin confirmación explícita de la persona responsable. Al terminar una sesión, actualiza "
            ".field/session-handoff.md con el estado, evidencia, decisiones, bloqueos y una siguiente "
            "acción acotada.\n"
        )
    return (
        "# FIELD instructions\n\n"
        "Read FIELD.md and the .field/ records before continuing. Use only information supplied or "
        "approved for this engagement. Distinguish facts, inferences, assumptions, proposals, and "
        "open questions. Never invent evidence, policies, approvals, owners, dates, or results. Do "
        "not mark artifacts validated or approved without explicit confirmation from the accountable "
        "person. At session end, update .field/session-handoff.md with state, evidence, decisions, "
        "blockers, and one bounded next action.\n"
    )

def main():
    parser = argparse.ArgumentParser(description="Create a FIELD engagement workspace.")
    parser.add_argument("target", nargs="?", help="Destination directory")
    args = parser.parse_args()

    language = ask_language()
    agent = select_agent()
    name = input("Engagement name / Nombre del engagement: ").strip()
    if not name:
        raise SystemExit("Name required / El nombre es obligatorio.")
    default_target = slugify(name)
    target = Path(args.target or input(
        f"Destination / Destino (default: {default_target}): "
    ).strip() or default_target).expanduser().resolve()

    outputs = {
        agent["instruction_file"]: instruction_text(language),
        "FIELD.md": (
            f"# FIELD engagement: {name}\n\n"
            f"- Language / Idioma: {'Español' if language == 'es' else 'English'}\n"
            f"- Agent runtime: {agent['label']}\n"
            "- Model/provider: configured in the selected agent; not managed by FIELD\n"
            "- Current stage: F — Frame the mission\n"
            "- Status: Draft\n\n"
            "Complete .field/mission.md first. Keep evidence and decisions in their records.\n"
        ),
        ".field/mission.md": "# Mission / Misión\n\nStatus / Estado: Draft\n\n",
        ".field/evidence.md": "# Evidence / Evidencia\n\nStatus / Estado: Draft\n\n",
        ".field/decisions.md": "# Decisions / Decisiones\n\nStatus / Estado: Draft\n\n",
        ".field/handoffs.md": "# Handoffs\n\nStatus / Estado: Draft\n\n",
        ".field/session-handoff.md": "# Session handoff / Handoff de sesión\n\nStatus / Estado: Draft\n\n"
    }
    conflicts = [str(Path(k)) for k in outputs if (target / k).exists()]
    if conflicts:
        print("Refusing to overwrite / No se sobrescriben archivos:")
        print("\n".join(f"- {item}" for item in conflicts))
        raise SystemExit(2)

    target.mkdir(parents=True, exist_ok=True)
    for relative, content in outputs.items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"FIELD workspace created / Espacio FIELD creado: {target}")
    print(f"Agent: {agent['label']} | Language / Idioma: {language}")
    print("Review generated instructions before use / Revisá las instrucciones antes de usarlas.")

if __name__ == "__main__":
    main()
