"""Stage artifacts, gap checks, and recorded gate decisions for a F.I.E.L.D. workspace."""

import json
import re
from datetime import date
from pathlib import Path

DECISIONS = ("go", "revise", "stop")
STATUS_CHOICES = "Draft | Evidence-backed"
BRACKETED = re.compile(r"\[[^\]]+\]")
GAP_LABELS = {
    "en": {"missing": "missing", "unfilled": "template fields not filled in"},
    "es": {"missing": "falta", "unfilled": "con campos de la plantilla sin completar"},
}

def load_stages(root):
    path = root / ".field" / "contracts" / "stages.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))["stages"]
    except (OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read the stage contract / No se puede leer el contrato de etapas: {path}") from exc

def template_section(root, stage_id, artifact_id):
    """Return the localized template section for one artifact, without its ## heading."""
    for path in sorted((root / ".field" / "templates").glob(f"{stage_id}-*.md")):
        match = re.search(
            rf"^## {re.escape(artifact_id)}[ \t]*\n(.*?)(?=^## |\Z)", path.read_text(encoding="utf-8"), re.M | re.S
        )
        if match:
            return match.group(1).strip()
    raise ValueError(f"Template section not found / No se encontró la sección de plantilla: {artifact_id}")

def artifact_path(root, artifact_id):
    return root / ".field" / "artifacts" / f"{artifact_id}.md"

def create_artifact(root, artifact_id):
    stages = load_stages(root)
    stage = next((item for item in stages if artifact_id in item["artifacts"]), None)
    if stage is None:
        known = ", ".join(name for item in stages for name in item["artifacts"])
        raise ValueError(f"Unknown artifact / Artefacto desconocido: {artifact_id}. IDs: {known}")
    section = template_section(root, stage["id"], artifact_id)
    section = re.sub(rf"{re.escape(STATUS_CHOICES)}.*", "Draft", section)
    section = re.sub(r"\[(?:YYYY-MM-DD|AAAA-MM-DD)\]", date.today().isoformat(), section)
    path = artifact_path(root, artifact_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as stream:
            stream.write(f"# {artifact_id}\n\n{section}\n")
    except FileExistsError as exc:
        raise ValueError(f"Artifact already exists; edit it in place / El artefacto ya existe; editalo: {path}") from exc
    return path

def stage_gaps(root, stage):
    """Return (artifact_id, gap) pairs; gap is None, "missing", or "unfilled".

    Structural only: a filled artifact can still be wrong or unsupported.
    """
    results = []
    for artifact_id in stage["artifacts"]:
        path = artifact_path(root, artifact_id)
        if not path.is_file():
            results.append((artifact_id, "missing"))
            continue
        present = {line.strip() for line in path.read_text(encoding="utf-8").splitlines()}
        placeholders = {
            line.strip() for line in template_section(root, stage["id"], artifact_id).splitlines()
            if BRACKETED.search(line) or STATUS_CHOICES in line
        }
        results.append((artifact_id, "unfilled" if present & placeholders else None))
    return results

def find_stage(stages, key, value):
    for index, item in enumerate(stages):
        if (item["gate"]["id"] if key == "gate" else item["id"]) == value:
            return index, item
    raise ValueError(f"Unknown {key} / Valor desconocido: {value}")

def run_check(root, data, stage_id):
    stages = load_stages(root)
    _, stage = find_stage(stages, "stage", stage_id or data.get("stage") or "F")
    es = data.get("locale") == "es"
    locale = "es" if es else "en"
    gate = stage["gate"]
    print(f"{stage['id']} — {stage['labels'][locale]} | {gate['id']} — {gate['labels'][locale]}")
    gaps = stage_gaps(root, stage)
    for artifact_id, gap in gaps:
        print(f"- {artifact_id}: {GAP_LABELS[locale][gap] if gap else ('completado' if es else 'filled in')}")
    decision = (data.get("gate_decisions") or {}).get(gate["id"])
    if decision:
        print((f"Decisión registrada: {decision['decision']}, {decision['owner']}" if es else
               f"Recorded decision: {decision['decision']}, {decision['owner']}"))
    else:
        print("Sin decisión registrada para este gate." if es else "No decision recorded for this gate.")
    print("Solo revisa la estructura: no evalúa el contenido ni aprueba." if es else
          "Structure only: this does not assess content or approve anything.")
    return 1 if any(gap for _, gap in gaps) else 0

def undecided_gates(root, data, stage_id):
    """Gates before stage_id without a recorded go decision."""
    stages = load_stages(root)
    index, _ = find_stage(stages, "stage", stage_id)
    decisions = data.get("gate_decisions") or {}
    return [
        item["gate"]["id"] for item in stages[:index]
        if (decisions.get(item["gate"]["id"]) or {}).get("decision") != "go"
    ]

def decide_gate(root, data, gate_id, decision, owner, rationale, evidence, occurred_at):
    """Return (session entry, gate record, gaps) for a decision a named person already made."""
    owner, rationale = owner.strip(), rationale.strip()
    if not owner or not rationale:
        raise ValueError("A gate decision needs a named owner and a rationale / "
                         "Una decisión de gate necesita responsable y justificación.")
    stages = load_stages(root)
    index, stage = find_stage(stages, "gate", gate_id)
    es = data.get("locale") == "es"
    locale = "es" if es else "en"
    gaps = [f"{artifact_id} ({GAP_LABELS[locale][gap]})" for artifact_id, gap in stage_gaps(root, stage) if gap]
    target, status, blockers = stage, "in_progress", []
    if decision == "go":
        if index + 1 < len(stages):
            target, status = stages[index + 1], "handed_off"
            action = (f"Comenzar la etapa {target['id']} — {target['labels'][locale]}" if es else
                      f"Start stage {target['id']} — {target['labels'][locale]}")
        else:
            status = "done"
            action = "Operar según el runbook aceptado" if es else "Operate under the accepted runbook"
    elif decision == "revise":
        action = (f"Revisar la etapa {stage['id']}: {rationale}" if es else f"Revise stage {stage['id']}: {rationale}")
    else:
        status = "blocked"
        blockers = [f"{gate_id} stop — {owner}: {rationale}"]
        action = (f"No continuar salvo nueva decisión de {owner}" if es else
                  f"Do not continue unless {owner} decides otherwise")
    entry = {
        "occurred_at": occurred_at,
        "status": status,
        "stage": target["id"],
        "gate": target["gate"]["id"],
        "task": f"{target['id']} — {target['labels'][locale]}",
        "task_owner": data.get("task_owner"),
        # After go, the next gate belongs to whoever is confirmed for it, not to this owner by default.
        "decision_owner": None if decision == "go" else owner,
        "expected_artifacts": [],
        "verification_criteria": [],
        "work_completed": [f"{gate_id}: {decision}"],
        "changed_files": [],
        "evidence_refs": evidence,
        "decisions": [f"{gate_id} {decision} — {owner}: {rationale}"],
        "blockers": blockers,
        "next_action": action,
    }
    record = {"decision": decision, "owner": owner, "rationale": rationale,
              "evidence_refs": evidence, "open_gaps": gaps, "recorded_at": occurred_at}
    return entry, record, gaps

def append_decision(root, gate_id, record, locale):
    es = locale == "es"
    none = "Ninguno" if es else "None"
    rows = (
        ("Decisión" if es else "Decision", record["decision"]),
        ("Responsable" if es else "Decision owner", record["owner"]),
        ("Justificación" if es else "Rationale", record["rationale"]),
        ("Evidencia" if es else "Evidence", ", ".join(record["evidence_refs"]) or none),
        ("Faltantes al decidir" if es else "Gaps open at decision time", ", ".join(record["open_gaps"]) or none),
    )
    with (root / ".field" / "decisions.md").open("a", encoding="utf-8") as stream:
        stream.write(f"\n## {gate_id} — {record['recorded_at']}\n\n")
        stream.writelines(f"- **{label}:** {value}\n" for label, value in rows)
