"""Stage artifacts, gap checks, confirmations, and gate decisions for a F.I.E.L.D. workspace."""

import hashlib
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

def fingerprint(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def artifact_fingerprints(root, artifact_ids):
    """Return {id: sha256} for artifacts that exist; text mode keeps it stable across line endings."""
    paths = {item: artifact_path(root, item) for item in artifact_ids if re.fullmatch(r"[a-z0-9-]+", item)}
    return {key: fingerprint(path.read_text(encoding="utf-8")) for key, path in paths.items() if path.is_file()}

def handoff_fingerprint(entry):
    return fingerprint(json.dumps(entry, ensure_ascii=False, sort_keys=True))

def confirmation_state(data, target, current):
    """Return (state, confirmations): confirmed, changed since confirmation, or unconfirmed."""
    records = [item for item in data.get("confirmations") or [] if item["target"] == target]
    valid = [item for item in records if item["sha256"] == current]
    if valid:
        return "confirmed", valid
    return ("changed", records[-1:]) if records else ("unconfirmed", [])

def confirmation_label(data, target, current):
    es = data.get("locale") == "es"
    state, records = confirmation_state(data, target, current)
    # Handoffs are append-only: a mismatch means a newer handoff, not an edited one.
    if state == "unconfirmed" or (state == "changed" and target == "handoff"):
        return "sin confirmar" if es else "not confirmed"
    people = ", ".join(f"{item['by']} ({item['confirmed_at'][:10]})" for item in records)
    if state == "changed":
        return f"modificado desde la confirmación de {people}" if es else f"changed since confirmed by {people}"
    return f"confirmado por {people}" if es else f"confirmed by {people}"

def changed_artifacts(root, recorded):
    """Return the IDs whose file no longer matches a recorded {id: sha256}; a deleted file counts as changed."""
    current = artifact_fingerprints(root, recorded)
    return sorted(key for key, value in recorded.items() if current.get(key) != value)

def seal(text):
    text = text.rstrip()  # editors and agents trim the final blank lines
    return {"length": len(text), "sha256": fingerprint(text)}

def handoff_warnings(root, data):
    """Differences between the latest handoff as recorded and the files as they are now."""
    es = data.get("locale") == "es"
    warnings = []
    history = data.get("handoff_history") or []
    changed = changed_artifacts(root, history[-1].get("artifact_fingerprints") or {}) if history else []
    if changed:
        warnings.append(("Modificados o borrados desde ese handoff: " if es else "Changed or deleted since that handoff: ")
                        + ", ".join(changed))
    sealed = data.get("handoff_log_seal")
    if sealed:
        path = root / ".field" / "session-handoff.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        # Compare only the sealed part: adding text after it is allowed.
        if seal(text[:sealed["length"]]) != sealed:
            warnings.append("session-handoff.md fue editado después de registrarse; session.json conserva el original." if es else
                            "session-handoff.md was edited after it was recorded; session.json keeps the original.")
    return warnings

def missing_label(data, target):
    """Explain that a file which no longer exists had been confirmed; empty if it never was."""
    _, records = confirmation_state(data, target, None)
    if not records:
        return ""
    person = f"{records[0]['by']} ({records[0]['confirmed_at'][:10]})"
    return f"había sido confirmado por {person}" if data.get("locale") == "es" else f"had been confirmed by {person}"

def confirm(root, data, target, by, note, confirmed_at):
    """Return the confirmation a named person gave for an artifact or the latest handoff."""
    by = by.strip()
    if not by:
        raise ValueError("A confirmation needs a named person / Una confirmación necesita una persona identificada.")
    if target == "handoff":
        history = data.get("handoff_history") or []
        if not history:
            raise ValueError("No handoff to confirm / No hay un handoff para confirmar.")
        current, reference = handoff_fingerprint(history[-1]), history[-1]["occurred_at"]
    else:
        stage = next((item for item in load_stages(root) if target in item["artifacts"]), None)
        if stage is None:
            raise ValueError(f"Unknown artifact / Artefacto desconocido: {target}")
        gap = dict(stage_gaps(root, stage))[target]
        if gap:
            raise ValueError(f"Cannot confirm / No se puede confirmar {target}: "
                             f"{GAP_LABELS['en'][gap]} / {GAP_LABELS['es'][gap]}")
        current, reference = artifact_fingerprints(root, [target])[target], f".field/artifacts/{target}.md"
    return {"target": target, "reference": reference, "by": by, "note": note.strip(),
            "sha256": current, "confirmed_at": confirmed_at}

def append_confirmation(root, record, locale):
    es = locale == "es"
    path = root / ".field" / "confirmations.md"
    header = "" if path.exists() else ("# Confirmaciones\n" if es else "# Confirmations\n")
    rows = (
        ("Confirmado por" if es else "Confirmed by", record["by"]),
        ("Referencia" if es else "Reference", record["reference"]),
        ("Nota" if es else "Note", record["note"] or ("Ninguna" if es else "None")),
        ("Huella SHA-256" if es else "SHA-256 fingerprint", record["sha256"]),
    )
    with path.open("a", encoding="utf-8") as stream:
        stream.write(f"{header}\n## {record['target']} — {record['confirmed_at']}\n\n")
        stream.writelines(f"- **{label}:** {value}\n" for label, value in rows)

def skip(root, artifact_id, by, reason, recorded_at):
    """Return the record of a named person's agreement not to write an artifact."""
    by, reason = by.strip(), reason.strip()
    if not by or not reason:
        raise ValueError("A skip needs a named person and a reason / Una omisión necesita una persona identificada y un motivo.")
    if not any(artifact_id in item["artifacts"] for item in load_stages(root)):
        raise ValueError(f"Unknown artifact / Artefacto desconocido: {artifact_id}")
    path = artifact_path(root, artifact_id)
    if path.exists():
        raise ValueError(f"Cannot skip an artifact that exists / No se puede omitir un artefacto que existe: {path}")
    return {"by": by, "reason": reason, "recorded_at": recorded_at}

def skip_label(data, artifact_id):
    """Describe a recorded skip; empty if there is none. It only applies while the file is missing."""
    record = (data.get("skipped_artifacts") or {}).get(artifact_id)
    if not record:
        return ""
    verb = "omitido por" if data.get("locale") == "es" else "skipped by"
    return f"{verb} {record['by']} ({record['recorded_at'][:10]}): {record['reason']}"

def append_skip(root, artifact_id, record, locale):
    es = locale == "es"
    rows = (
        ("Decisión" if es else "Decision", "omitir este artefacto" if es else "skip this artifact"),
        ("Responsable" if es else "Decision owner", record["by"]),
        ("Justificación" if es else "Rationale", record["reason"]),
    )
    with (root / ".field" / "decisions.md").open("a", encoding="utf-8") as stream:
        stream.write(f"\n## {artifact_id} — {record['recorded_at']}\n\n")
        stream.writelines(f"- **{label}:** {value}\n" for label, value in rows)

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
    open_gaps = False
    prints = artifact_fingerprints(root, stage["artifacts"])
    for artifact_id, gap in stage_gaps(root, stage):
        skipped = skip_label(data, artifact_id) if gap == "missing" else ""
        if skipped:
            print(f"- {artifact_id}: {skipped}")
            continue
        open_gaps = open_gaps or bool(gap)
        text = GAP_LABELS[locale][gap] if gap else ("completado" if es else "filled in")
        label = missing_label(data, artifact_id) if gap == "missing" else confirmation_label(data, artifact_id, prints[artifact_id])
        text += f"; {label}" if label else ""
        print(f"- {artifact_id}: {text}")
    decision = (data.get("gate_decisions") or {}).get(gate["id"])
    if decision:
        print((f"Decisión registrada: {decision['decision']}, {decision['owner']}" if es else
               f"Recorded decision: {decision['decision']}, {decision['owner']}"))
        changed = changed_artifacts(root, decision["artifact_fingerprints"])
        if changed:
            print(("Modificados o borrados desde esa decisión: " if es else "Changed or deleted since that decision: ") + ", ".join(changed))
            if decision["decision"] == "go":
                owner = decision["owner"]
                print(f"La decisión cubre el contenido anterior: {owner} debe decir si sigue valiendo o si hay que repetir el gate." if es else
                      f"The decision covers the earlier content: {owner} must say whether the decision still applies or the gate must be repeated.")
    else:
        print("Sin decisión registrada para este gate." if es else "No decision recorded for this gate.")
    print("Solo revisa la estructura: no evalúa el contenido ni aprueba." if es else
          "Structure only: this does not assess content or approve anything.")
    return 1 if open_gaps else 0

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
    prints = artifact_fingerprints(root, stage["artifacts"])
    gaps, skipped = [], []
    for artifact_id, gap in stage_gaps(root, stage):
        if gap == "missing" and skip_label(data, artifact_id):
            skipped.append(f"{artifact_id} ({skip_label(data, artifact_id)})")
        elif gap:
            label = missing_label(data, artifact_id) if gap == "missing" else ""
            gaps.append(f"{artifact_id} ({GAP_LABELS[locale][gap]}{'; ' + label if label else ''})")
        elif confirmation_state(data, artifact_id, prints[artifact_id])[0] != "confirmed":
            gaps.append(f"{artifact_id} ({confirmation_label(data, artifact_id, prints[artifact_id])})")
    previous = (data.get("gate_decisions") or {}).get(gate_id) or {}
    current, _ = find_stage(stages, "stage", data.get("stage") or "F")
    reaffirmed = decision == "go" and previous.get("decision") == "go" and current > index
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
        "artifact_fingerprints": prints,
        "verification_criteria": [],
        "work_completed": [f"{gate_id}: {decision}"],
        "changed_files": [],
        "evidence_refs": evidence,
        "decisions": [f"{gate_id} {decision} — {owner}: {rationale}"],
        "blockers": blockers,
        "next_action": action,
    }
    if reaffirmed:  # work already continued after this gate: renew the decision without moving the session
        kept = ("status", "stage", "gate", "decision_owner", "expected_artifacts", "verification_criteria", "blockers", "next_action")
        entry.update({key: data.get(key) for key in kept}, task=data.get("active_task"))
    record = {"decision": decision, "owner": owner, "rationale": rationale,
              "evidence_refs": evidence, "open_gaps": gaps, "skipped": skipped, "artifact_fingerprints": prints, "recorded_at": occurred_at}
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
        ("Artefactos omitidos" if es else "Skipped artifacts", ", ".join(record["skipped"]) or none),
    )
    with (root / ".field" / "decisions.md").open("a", encoding="utf-8") as stream:
        stream.write(f"\n## {gate_id} — {record['recorded_at']}\n\n")
        stream.writelines(f"- **{label}:** {value}\n" for label, value in rows)
