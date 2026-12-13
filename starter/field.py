#!/usr/bin/env python3
"""Manage F.I.E.L.D. session state using local project files only."""

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from . import field_stage
else:
    import field_stage

STATUSES = (
    "not_started",
    "in_progress",
    "blocked",
    "waiting_for_human",
    "handed_off",
    "done",
)
STAGES = ("F", "I", "E", "L", "D")
GATES = ("G0", "G1", "G2", "G3", "G4")

def cli_version():
    return json.loads(Path(__file__).with_name("version.json").read_text(encoding="utf-8"))["version"]

def now_utc():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def session_path(workspace):
    return Path(workspace).expanduser().resolve() / ".field" / "session.json"

def load_session(workspace):
    path = session_path(workspace)
    if not path.is_file():
        raise ValueError(
            f"Session record not found / No se encontró el registro de sesión: {path}. "
            "Initialize the workspace first / Inicializá primero el workspace."
        )
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid session JSON / JSON de sesión inválido en {path}: {exc}") from exc
    if data.get("schema_version") != "0.1":
        raise ValueError(
            f"Unsupported session schema version / Versión de esquema de sesión no compatible: "
            f"{data.get('schema_version')!r}"
        )
    if data.get("status") not in STATUSES:
        raise ValueError(f"Unsupported session status / Estado de sesión no compatible: {data.get('status')!r}")
    return path, data

def write_session(path, data):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=path.parent, prefix=".session-", suffix=".tmp", delete=False
        ) as stream:
            temporary = Path(stream.name)
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()

def display(value):
    return value if value else "Unresolved / Sin resolver"

def print_status(data):
    es = data.get("locale") == "es"
    labels = {
        "engagement": "Engagement" if not es else "Engagement",
        "runtime": "Runtime" if not es else "Runtime",
        "locale": "Locale" if not es else "Idioma",
        "status": "Status" if not es else "Estado",
        "stage": "Stage / gate" if not es else "Etapa / gate",
        "task": "Active task" if not es else "Tarea activa",
        "task_owner": "Task owner" if not es else "Responsable de la tarea",
        "decision_owner": "Decision owner" if not es else "Responsable de decisión",
        "next": "Next action" if not es else "Próxima acción",
        "updated": "Updated" if not es else "Actualizado",
        "blockers": "Blockers" if not es else "Bloqueos",
    }
    fields = (
        ("engagement", data.get("engagement_name")),
        ("runtime", data.get("runtime_id")),
        ("locale", data.get("locale")),
        ("status", data.get("status")),
        ("stage", f"{display(data.get('stage'))} / {display(data.get('gate'))}"),
        ("task", data.get("active_task")),
        ("task_owner", data.get("task_owner")),
        ("decision_owner", data.get("decision_owner")),
        ("next", data.get("next_action")),
        ("updated", data.get("updated_at")),
    )
    for key, value in fields:
        print(f"{labels[key]}: {display(value)}")
    blockers = data.get("blockers") or []
    if blockers:
        print(f"{labels['blockers']}:")
        for item in blockers:
            print(f"- {item}")

def run_init(args):
    script_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(script_dir))
    from field_init import main as init_main
    sys.argv = [str(script_dir / "field_init.py")]
    for option in ("runtime", "lang", "name"):
        value = getattr(args, option)
        if value:
            sys.argv.append(f"--{option}={value}")
    if args.target:
        sys.argv.extend(["--", args.target])
    try:
        init_main()
    except EOFError as exc:
        raise ValueError("No answer available; pass --runtime, --lang, and --name / "
                         "No hay respuesta disponible; indicá --runtime, --lang y --name.") from exc

def run_doctor(workspace):
    root = Path(workspace).expanduser().resolve()
    manifest_path = root / ".field" / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError(
            f"F.I.E.L.D. manifest not found / No se encontró el manifiesto F.I.E.L.D.: {manifest_path}"
        )
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid manifest JSON / JSON de manifiesto inválido: {manifest_path}") from exc

    locale = manifest.get("locale", "en")
    es = locale == "es"
    labels = {
        "version": "Versión F.I.E.L.D." if es else "F.I.E.L.D. version",
        "runtime": "Runtime seleccionado" if es else "Selected runtime",
        "locale": "Idioma" if es else "Locale",
        "integration": "Tipo de integración" if es else "Integration type",
        "compatibility": "Compatibilidad" if es else "Compatibility",
        "native_capability": "Capacidad nativa (evaluación)" if es else "Native capability assessment",
        "adapter": "Entrada del runtime" if es else "Runtime entrypoint",
        "native": "Integración nativa" if es else "Native integration",
        "missing": "Archivos faltantes" if es else "Missing files",
        "ok": "Completo" if es else "Complete",
        "problem": "Revisar" if es else "Needs attention",
    }
    print(f"{labels['version']}: {display(manifest.get('field_version'))}")
    if manifest.get("field_version") != cli_version():
        print(f"CLI: {cli_version()}. " + ("Ejecutá `field upgrade --dry-run` para ver qué cambiaría en este workspace." if es else
                                           "Run `field upgrade --dry-run` to see what would change in this workspace."))
    print(f"{labels['runtime']}: {display(manifest.get('runtime_label') or manifest.get('runtime_id'))}")
    print(f"{labels['locale']}: {display(locale)}")
    print(f"{labels['integration']}: {display(manifest.get('integration_type'))}")
    print(f"{labels['compatibility']}: {display(manifest.get('compatibility_status'))}")
    print(f"{labels['native_capability']}: {display(manifest.get('native_capability_status', 'not_applicable' if manifest.get('runtime_id') == 'generic' else 'unassessed'))}")

    instruction = manifest.get("instruction_file")
    if not isinstance(instruction, str) or not instruction or Path(instruction).is_absolute() or ".." in Path(instruction).parts:
        adapter_state = labels["problem"]
        instruction_path = None
    else:
        instruction_path = root / instruction
        adapter_state = labels["ok"] if instruction_path.is_file() else labels["problem"]
    print(f"{labels['adapter']}: {instruction or 'Unresolved / Sin resolver'} — {adapter_state}")
    for native in manifest.get("native_files", []):
        print(f"{labels['native']}: {native} — {labels['ok'] if (root / native).is_file() else labels['problem']}")

    managed = manifest.get("managed_files", [])
    missing = []
    if isinstance(managed, list):
        for relative in managed:
            if not isinstance(relative, str) or Path(relative).is_absolute() or ".." in Path(relative).parts:
                missing.append(str(relative))
            elif not (root / relative).exists():
                missing.append(relative)
    if missing:
        print(f"{labels['missing']}:")
        for relative in missing:
            print(f"- {relative}")
    elif instruction_path is None or not instruction_path.is_file():
        print(f"{labels['missing']}: {instruction or 'instruction_file'}")
    else:
        print(f"{labels['missing']}: 0")
    return 1 if missing or instruction_path is None or not instruction_path.is_file() else 0

def latest_section(text):
    headings = list(re.finditer(r"(?m)^##\s+.+$", text))
    if headings:
        return text[headings[-1].start():].strip()
    lines = text.splitlines()
    return "\n".join(lines[1:]).strip() if lines and lines[0].startswith("# ") else text.strip()

def print_context(label, path, locale, latest=False, limit=30):
    if not path.is_file():
        missing = "Falta" if locale == "es" else "Missing"
        print(f"{label}: {missing} ({path})")
        return False
    text = path.read_text(encoding="utf-8").strip()
    if latest:
        text = latest_section(text)
    lines = text.splitlines()
    if len(lines) > limit:
        omitted = "… contenido anterior omitido …" if locale == "es" else "… earlier content omitted …"
        lines = [omitted] + lines[-limit:]
    print(f"\n{label}:")
    print("\n".join(lines) if lines else ("(vacío)" if locale == "es" else "(empty)"))
    return True

def print_artifact_inventory(root, data):
    locale = data.get("locale")
    directory = root / ".field" / "artifacts"
    es = locale == "es"
    label = "Artefactos del engagement" if es else "Engagement artifacts"
    empty = "Aún no hay archivos de artefacto; las plantillas están en .field/templates/." if es else "No artifact files yet; source templates are in .field/templates/."
    print(f"\n{label}:")
    files = sorted(path for path in directory.glob("*.md") if path.name.lower() != "readme.md") if directory.is_dir() else []
    if not files:
        print(f"- {empty}")
        return
    for path in files:
        state = field_stage.confirmation_label(data, path.stem, field_stage.fingerprint(path.read_text(encoding="utf-8")))
        print(f"- {path.stem}: {path.relative_to(root).as_posix()} — {state}")

def run_resume(workspace, data):
    root = Path(workspace).expanduser().resolve()
    es = data.get("locale") == "es"
    manifest_path = root / ".field" / "manifest.json"
    field_path = root / "FIELD.md"
    required_missing = []
    for path, label in ((manifest_path, "manifest"), (field_path, "FIELD.md")):
        if not path.is_file():
            required_missing.append(path)
            print(("Falta contexto esencial" if es else "Missing essential context") + f": {label} ({path})")
    if required_missing:
        print("Pausá y restaura el contexto faltante antes de retomar." if es else
              "Pause and restore the missing context before resuming.")
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    print_status(data)
    if manifest.get("locale") != data.get("locale") or manifest.get("runtime_id") != data.get("runtime_id"):
        print("Conflicto entre manifiesto y sesión: revisá ambos registros." if es else
              "Manifest/session mismatch: review both records.")
    print_context("Contexto del engagement" if es else "Engagement context", field_path, data.get("locale"), limit=24)
    print_context("Decisiones registradas" if es else "Recorded decisions",
                  root / ".field" / "decisions.md", data.get("locale"), latest=True)
    print_context("Evidencia registrada" if es else "Recorded evidence",
                  root / ".field" / "evidence.md", data.get("locale"), latest=True)
    print_context("Último handoff" if es else "Latest handoff",
                  root / ".field" / "session-handoff.md", data.get("locale"), latest=True)
    print_artifact_inventory(root, data)
    if data.get("handoff_history"):
        latest = field_stage.handoff_fingerprint(data["handoff_history"][-1])
        print(("\nRecepción del último handoff: " if es else "\nLatest handoff receipt: ")
              + field_stage.confirmation_label(data, "handoff", latest))
        for warning in field_stage.handoff_warnings(root, data):
            print(warning)

    if data["status"] == "waiting_for_human":
        owner = display(data.get("decision_owner"))
        print((f"Esperá la decisión de {owner}; no continúes hasta registrarla." if es else
               f"Wait for the decision from {owner}; do not continue until it is recorded."))
        return 0
    if data["status"] == "blocked":
        print("Resolver o registrar el bloqueo antes de continuar." if es else
              "Resolve or record the blocker before continuing.")
        return 0
    if data["status"] == "done":
        print("Esta tarea acotada está completa; esto no aprueba el engagement." if es else
              "This bounded task is complete; this does not approve the engagement.")
        return 0
    if not data.get("active_task"):
        print("Falta una tarea acotada activa; define una antes de continuar." if es else
              "No bounded task is active; define one before continuing.")
        return 0
    next_action = data.get("next_action")
    print((f"Próxima acción registrada: {display(next_action)}" if es else
           f"Recorded next action: {display(next_action)}"))
    print("Retomá solo esta tarea y sus límites registrados." if es else
          "Resume only this task within its recorded scope and authority.")
    return 0

def handoff_text(entry, locale):
    if locale == "es":
        labels = {
            "title": "Handoff de sesión",
            "stage": "Etapa/gate",
            "task": "Tarea",
            "status": "Estado",
            "task_owner": "Responsable de la tarea",
            "decision_owner": "Responsable de decisión",
            "completed": "Trabajo completado",
            "artifacts": "Artefactos/archivos modificados",
            "evidence": "Referencias de evidencia",
            "decisions": "Decisiones registradas",
            "blockers": "Bloqueos",
            "checks": "Criterios de verificación",
            "next": "Próxima acción",
        }
    else:
        labels = {
            "title": "Session handoff",
            "stage": "Stage/gate",
            "task": "Task",
            "status": "Status",
            "task_owner": "Task owner",
            "decision_owner": "Decision owner",
            "completed": "Work completed",
            "artifacts": "Changed artifacts/files",
            "evidence": "Evidence references",
            "decisions": "Recorded decisions",
            "blockers": "Blockers",
            "checks": "Verification criteria",
            "next": "Next action",
        }

    def bullets(items):
        return "\n".join(f"- {item}" for item in items) if items else "- None recorded / Sin registros"

    prints = entry["artifact_fingerprints"]
    artifacts = [f"{item} (SHA-256 {prints[item][:12]})" if item in prints else item for item in entry["expected_artifacts"]]
    lines = [
        f"\n## {labels['title']} — {entry['occurred_at']}",
        "",
        f"- **{labels['stage']}:** {entry['stage']} / {entry['gate'] or 'Unresolved / Sin resolver'}",
        f"- **{labels['task']}:** {entry['task']}",
        f"- **{labels['status']}:** {entry['status']}",
        f"- **{labels['task_owner']}:** {display(entry['task_owner'])}",
        f"- **{labels['decision_owner']}:** {display(entry['decision_owner'])}",
        f"- **{labels['completed']}:**",
        bullets(entry['work_completed']),
        f"- **{labels['artifacts']}:**",
        bullets(entry['changed_files'] + artifacts),
        f"- **{labels['evidence']}:**",
        bullets(entry['evidence_refs']),
        f"- **{labels['decisions']}:**",
        bullets(entry['decisions']),
        f"- **{labels['blockers']}:**",
        bullets(entry['blockers']),
        f"- **{labels['checks']}:**",
        bullets(entry['verification_criteria']),
        f"- **{labels['next']}:** {entry['next_action']}",
        "",
    ]
    return "\n".join(lines) + "\n"

def run_handoff(args):
    path, data = load_session(args.workspace)
    task = args.task or data.get("active_task")
    if not task:
        raise ValueError("Provide --task to record the first bounded task / Indicá --task para registrar la primera tarea acotada.")
    if args.status == "done" and not args.completed:
        raise ValueError("A done handoff must list completed work / Un handoff done debe enumerar el trabajo completado.")
    entry = {
        "occurred_at": now_utc(),
        "status": args.status,
        "stage": args.stage or data.get("stage") or "F",
        "gate": args.gate if args.gate is not None else data.get("gate"),
        "task": task,
        "task_owner": args.task_owner if args.task_owner is not None else data.get("task_owner"),
        "decision_owner": args.decision_owner if args.decision_owner is not None else data.get("decision_owner"),
        "expected_artifacts": args.artifact,
        "artifact_fingerprints": field_stage.artifact_fingerprints(path.parent.parent, args.artifact),
        "verification_criteria": args.check,
        "work_completed": args.completed,
        "changed_files": args.changed_file,
        "evidence_refs": args.evidence,
        "decisions": args.decision,
        "blockers": args.blocker,
        "next_action": args.next_action,
    }
    if args.stage:
        try:
            pending = field_stage.undecided_gates(path.parent.parent, data, args.stage)
        except ValueError:
            pending = []  # a missing contract must not lose the handoff
        if pending:
            print(f"Warning: no recorded go decision for / Aviso: sin decisión go registrada para: {', '.join(pending)}",
                  file=sys.stderr)
    record_entry(path, data, entry)

def record_entry(path, data, entry):
    handoff_file = path.parent / "session-handoff.md"
    edited = [text for text in field_stage.handoff_warnings(path.parent.parent, data) if "session-handoff.md" in text]
    if edited:
        print(f"Warning / Aviso: {edited[0]}", file=sys.stderr)
    section = handoff_text(entry, data.get("locale", "en"))
    existing = handoff_file.read_text(encoding="utf-8") if handoff_file.is_file() else ""
    data["handoff_log_seal"] = field_stage.seal(existing + section)
    data.update({key: value for key, value in entry.items() if key != "task"})
    data.pop("task", None)  # older handoffs stored the task under the wrong key
    data["active_task"] = entry["task"]
    data["updated_at"] = entry["occurred_at"]
    data.setdefault("handoff_history", []).append(entry)
    write_session(path, data)
    with handoff_file.open("a", encoding="utf-8") as stream:
        stream.write(section)
    if data.get("locale") == "es":
        print(f"Handoff registrado: {path.parent / 'session-handoff.md'}")
        print(f"Estado de sesión: {entry['status']} | Próxima acción: {entry['next_action']}")
    else:
        print(f"Handoff recorded: {path.parent / 'session-handoff.md'}")
        print(f"Session state: {entry['status']} | Next action: {entry['next_action']}")

def run_confirm(args):
    path, data = load_session(args.workspace)
    root = path.parent.parent
    record = field_stage.confirm(root, data, args.target, args.by, args.note, now_utc())
    for warning in field_stage.handoff_warnings(root, data) if args.target == "handoff" else ():
        print(f"Warning / Aviso: {warning}", file=sys.stderr)
    data.setdefault("confirmations", []).append(record)
    (data.get("skipped_artifacts") or {}).pop(args.target, None)  # the document exists after all
    data["updated_at"] = record["confirmed_at"]
    write_session(path, data)
    field_stage.append_confirmation(root, record, data.get("locale"))
    print(f"{args.target}: {field_stage.confirmation_label(data, args.target, record['sha256'])} | SHA-256 {record['sha256'][:12]}")

def run_artifact(args):
    path, data = load_session(args.workspace)
    print(field_stage.create_artifact(path.parent.parent, args.id))
    if (data.get("skipped_artifacts") or {}).pop(args.id, None):
        write_session(path, data)

def run_skip(args):
    path, data = load_session(args.workspace)
    root = path.parent.parent
    record = field_stage.skip(root, args.id, args.by, args.reason, now_utc())
    data.setdefault("skipped_artifacts", {})[args.id] = record
    data["updated_at"] = record["recorded_at"]
    write_session(path, data)
    field_stage.append_skip(root, args.id, record, data.get("locale"))
    print(f"{args.id}: {field_stage.skip_label(data, args.id)}")

def run_gate(args):
    path, data = load_session(args.workspace)
    root = path.parent.parent
    entry, record, gaps = field_stage.decide_gate(
        root, data, args.gate, args.decision, args.owner, args.rationale, args.evidence, now_utc()
    )
    if gaps:
        print(f"Warning: gaps recorded with the decision / Aviso: faltantes registrados con la decisión: {', '.join(gaps)}",
              file=sys.stderr)
    data.setdefault("gate_decisions", {})[args.gate] = record
    record_entry(path, data, entry)
    field_stage.append_decision(root, args.gate, record, data.get("locale"))

def build_parser():
    parser = argparse.ArgumentParser(
        description="Manage F.I.E.L.D. engagement sessions / Gestiona sesiones de engagement F.I.E.L.D."
    )
    parser.add_argument("--version", action="version", version=f"F.I.E.L.D. {cli_version()}")
    commands = parser.add_subparsers(dest="command", required=True)

    init = commands.add_parser("init", help="Create a F.I.E.L.D. workspace / Crear un workspace F.I.E.L.D.")
    init.add_argument("target", nargs="?", help="Destination directory")
    init.add_argument("--runtime", help="Agent runtime ID, such as claude-code / ID del runtime")
    init.add_argument("--lang", choices=("en", "es"), help="Documentation language / Idioma")
    init.add_argument("--name", help="Engagement name / Nombre del engagement")

    upgrade = commands.add_parser(
        "upgrade", help="Renew engine files in a workspace; records stay untouched / "
                        "Renovar archivos del engine en un workspace, sin tocar los registros"
    )
    upgrade.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")
    upgrade.add_argument("--dry-run", action="store_true", help="Show changes only / Solo mostrar los cambios")

    validate = commands.add_parser(
        "validate",
        help="Validate contracts, localized docs, links, and adapters / Validar contratos, documentación, enlaces y adaptadores",
    )
    validate.add_argument("root", nargs="?", help="Repository root / Raíz del repositorio")

    doctor = commands.add_parser(
        "doctor",
        help="Check version, runtime, adapter, and managed files / Revisar versión, runtime, adaptador y archivos",
    )
    doctor.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")

    evaluate = commands.add_parser("evaluate", help="Evaluate evidence without approving it / Evaluar evidencia sin aprobarla")
    evaluate.add_argument("packet", help="Evaluation packet JSON / Paquete JSON de evaluación")
    evaluate.add_argument("--workspace", default=".", help="Engagement workspace / Workspace del engagement")
    evaluate.add_argument("--previous", help="Previous evaluation record / Evaluación anterior")

    for name, help_text in (
        ("status", "Show durable engagement and session state / Mostrar el estado durable"),
        ("resume", "Read engagement context and latest handoff / Leer contexto y último handoff"),
    ):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")

    handoff = commands.add_parser(
        "handoff",
        help="Append a session handoff and update state / Agregar handoff y actualizar estado",
    )
    handoff.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")
    handoff.add_argument("--task", help="Bounded task; defaults to the active task")
    handoff.add_argument("--stage", choices=STAGES, help="Current F.I.E.L.D. stage")
    handoff.add_argument("--gate", help="Current gate identifier, if known")
    handoff.add_argument("--status", choices=STATUSES, default="handed_off")
    handoff.add_argument("--task-owner", help="Task owner, if known")
    handoff.add_argument("--decision-owner", help="Decision owner, if known")
    handoff.add_argument("--artifact", action="append", default=[], help="Expected artifact ID; repeatable")
    handoff.add_argument("--check", action="append", default=[], help="Verification criterion; repeatable")
    handoff.add_argument("--completed", action="append", default=[], help="Completed work item; repeatable")
    handoff.add_argument("--changed-file", action="append", default=[], help="Changed file path; repeatable")
    handoff.add_argument("--evidence", action="append", default=[], help="Evidence reference; repeatable")
    handoff.add_argument("--decision", action="append", default=[], help="Decision recorded; repeatable")
    handoff.add_argument("--blocker", action="append", default=[], help="Blocker or unresolved item; repeatable")
    handoff.add_argument(
        "--next-action", required=True, help="One bounded next action / Una próxima acción acotada"
    )

    artifact = commands.add_parser(
        "artifact", help="Create one working artifact from its template / Crear un artefacto desde su plantilla"
    )
    artifact.add_argument("id", help="Artifact ID, such as mission-brief / ID del artefacto")
    artifact.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")

    check = commands.add_parser(
        "check", help="List missing or unfilled stage artifacts / Listar artefactos faltantes o sin completar"
    )
    check.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")
    check.add_argument("--stage", choices=STAGES, help="Stage to check; defaults to the active stage")

    confirm = commands.add_parser(
        "confirm", help="Record that a named person confirmed an artifact or received the latest handoff / "
                        "Registrar que una persona confirmó un artefacto o recibió el último handoff"
    )
    confirm.add_argument("target", help="Artifact ID, or handoff / ID del artefacto, o handoff")
    confirm.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")
    confirm.add_argument("--by", required=True, help="Person who confirmed / Persona que confirmó")
    confirm.add_argument("--note", default="", help="Role, source, or condition / Rol, fuente o condición")

    skip = commands.add_parser(
        "skip", help="Record that a named person agreed not to write an artifact / "
                     "Registrar que una persona acordó no escribir un artefacto"
    )
    skip.add_argument("id", help="Artifact ID, such as mission-brief / ID del artefacto")
    skip.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")
    skip.add_argument("--by", required=True, help="Person who agreed / Persona que lo acordó")
    skip.add_argument("--reason", required=True, help="Why it does not apply / Por qué no aplica")

    gate = commands.add_parser(
        "gate", help="Record a gate decision made by a named person / Registrar la decisión de una persona responsable"
    )
    gate.add_argument("gate", choices=GATES, help="Gate identifier")
    gate.add_argument("workspace", nargs="?", default=".", help="F.I.E.L.D. workspace directory")
    gate.add_argument("--decision", required=True, choices=field_stage.DECISIONS)
    gate.add_argument("--owner", required=True, help="Person who made the decision / Persona que decidió")
    gate.add_argument("--rationale", required=True, help="Reason given by the owner / Justificación")
    gate.add_argument("--evidence", action="append", default=[], help="Evidence reference; repeatable")
    return parser

def main():
    args = build_parser().parse_args()
    try:
        if args.command == "init":
            run_init(args)
        elif args.command == "status":
            _, data = load_session(args.workspace)
            print_status(data)
        elif args.command == "doctor":
            raise SystemExit(run_doctor(args.workspace))
        elif args.command == "evaluate":
            if __package__:
                from . import field_evaluate
            else:
                import field_evaluate
            params = [args.packet, "--workspace", args.workspace]
            if args.previous:
                params.extend(["--previous", args.previous])
            raise SystemExit(field_evaluate.main(params))
        elif args.command == "resume":
            _, data = load_session(args.workspace)
            raise SystemExit(run_resume(args.workspace, data))
        elif args.command == "handoff":
            run_handoff(args)
        elif args.command == "upgrade":
            if __package__:
                from . import field_upgrade
            else:
                import field_upgrade
            raise SystemExit(field_upgrade.run(args.workspace, args.dry_run))
        elif args.command == "artifact":
            run_artifact(args)
        elif args.command == "skip":
            run_skip(args)
        elif args.command == "check":
            path, data = load_session(args.workspace)
            raise SystemExit(field_stage.run_check(path.parent.parent, data, args.stage))
        elif args.command == "confirm":
            run_confirm(args)
        elif args.command == "gate":
            run_gate(args)
        elif args.command == "validate":
            if __package__:
                from . import field_validate
            else:
                import field_validate
            raise SystemExit(field_validate.main([args.root] if args.root else []))
    except (OSError, ValueError) as exc:
        print(f"F.I.E.L.D.: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc

if __name__ == "__main__":
    main()
