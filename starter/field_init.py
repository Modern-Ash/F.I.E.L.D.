#!/usr/bin/env python3
"""Initialize a F.I.E.L.D. engagement workspace using only the Python standard library."""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPOSITORY_ROOT = HERE.parent
ASSET_ROOT = HERE / "core_pack" if (HERE / "core_pack").is_dir() else REPOSITORY_ROOT
TEMPLATE_ROOT = ASSET_ROOT / "templates"
FIELD_VERSION = json.loads((HERE / "version.json").read_text(encoding="utf-8"))["version"]
BLOCK_START = "<!-- FIELD:START -->"
BLOCK_END = "<!-- FIELD:END -->"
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

def runtime_summary(agent, language):
    integration = agent.get("integration_type", "manual_fallback")
    native_status = agent.get("native_capability_status", "unassessed")
    compatibility = agent.get("compatibility_status", "manual_smoke_required")

    if language == "es":
        integration_labels = {
            "instruction_file": "archivo de instrucciones",
            "cursor_project_rule": "regla de proyecto",
            "repository_instructions": "instrucciones del repositorio",
            "manual_fallback": "fallback manual",
        }
        native_labels = {
            "documented": "skill/agente nativo documentado",
            "unassessed": "capacidad nativa sin evaluar",
            "not_applicable": "capacidad nativa: no aplica",
        }
        compatibility_labels = {
            "manual_smoke_required": "prueba manual pendiente",
            "smoke_reviewed": "prueba manual revisada (ver registro de prueba)",
        }
    else:
        integration_labels = {
            "instruction_file": "instruction file",
            "cursor_project_rule": "project rule",
            "repository_instructions": "repository instructions",
            "manual_fallback": "manual fallback",
        }
        native_labels = {
            "documented": "native skill/agent documented",
            "unassessed": "native capability unassessed",
            "not_applicable": "native capability not applicable",
        }
        compatibility_labels = {
            "manual_smoke_required": "manual smoke pending",
            "smoke_reviewed": "manual smoke reviewed (see the smoke-test record)",
        }

    integration_label = integration_labels.get(integration, integration)
    native_label = native_labels.get(native_status, f"native capability: {native_status}")
    compatibility_label = compatibility_labels.get(compatibility, compatibility)
    return f"{agent['label']} — {integration_label}; {native_label}; {compatibility_label}"


def select_agent(language):
    prompt = "Choose agent runtime / Elegí runtime del agente:"
    if language == "es":
        prompt = "Elegí runtime del agente / Choose agent runtime:"
    print(prompt)
    for i, agent in enumerate(AGENTS, 1):
        print(f"  {i}) {runtime_summary(agent, language)}")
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
            "Lee .field/coordinator.md, FIELD.md y los registros de .field/ antes de continuar. "
            "Sigue el protocolo coordinador para derivar una tarea acotada, conservar evidencia "
            "y preparar el handoff. No inventes hechos, responsables ni aprobaciones.\n"
        )
    return (
        "# F.I.E.L.D. instructions\n\n"
        "Read .field/coordinator.md, FIELD.md, and the .field/ records before continuing. Follow "
        "the coordinator protocol to route one bounded task, preserve evidence, and prepare the "
        "handoff. Never invent facts, owners, or approvals.\n"
    )

def frontmatter(meta):
    # JSON strings are valid YAML double-quoted scalars.
    lines = "".join(f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in meta.items())
    return f"---\n{lines}---\n\n"

def skill_text(language, agent):
    evaluator = any(item["kind"] == "evaluator_agent" for item in agent.get("native_files", []))
    if language == "es":
        meta = {
            "name": "field",
            "description": (
                "Workflow del engagement F.I.E.L.D.: orientar o retomar la sesión, derivar una tarea acotada, "
                "redactar artefactos con evidencia y registrar el handoff. Úsalo para cualquier trabajo de este engagement."
            ),
        }
        hint = " o delega en el agente field-evaluator" if evaluator else ""
        body = (
            "# Workflow F.I.E.L.D.\n\n"
            "1. Ejecuta `field resume .`. Si el comando `field` no está disponible, lee FIELD.md, "
            ".field/session.json y .field/session-handoff.md.\n"
            "2. Sigue .field/coordinator.md: una sola tarea acotada, evidencia y decisiones en los registros de .field/, "
            "plantillas en .field/templates/ y contratos en .field/contracts/.\n"
            "3. Antes de terminar, registra el handoff con `field handoff . --task \"...\" --next-action \"...\"` "
            "(ver la sección CLI local del coordinador).\n"
            f"4. Para una evaluación independiente, sigue .field/evaluator.md{hint}.\n\n"
            "No inventes hechos, responsables, evidencia ni aprobaciones. Si hace falta una decisión humana, detente y pídela.\n"
        )
    else:
        meta = {
            "name": "field",
            "description": (
                "F.I.E.L.D. engagement workflow: orient or resume the session, route one bounded task, draft "
                "evidence-backed artifacts, and record the handoff. Use it for any work on this engagement."
            ),
        }
        hint = " or delegate to the field-evaluator agent" if evaluator else ""
        body = (
            "# F.I.E.L.D. workflow\n\n"
            "1. Run `field resume .`. If the `field` command is unavailable, read FIELD.md, "
            ".field/session.json, and .field/session-handoff.md.\n"
            "2. Follow .field/coordinator.md: one bounded task, evidence and decisions in the .field/ records, "
            "templates in .field/templates/, and contracts in .field/contracts/.\n"
            "3. Before ending, record the handoff with `field handoff . --task \"...\" --next-action \"...\"` "
            "(see the coordinator's Local CLI section).\n"
            f"4. For an independent evaluation, follow .field/evaluator.md{hint}.\n\n"
            "Never invent facts, owners, evidence, or approvals. Stop and ask when a named human decision is required.\n"
        )
    return frontmatter(meta) + body

def evaluator_agent_text(language, extra):
    if language == "es":
        meta = {"description": "Evaluador independiente F.I.E.L.D.: revisa un artefacto acotado contra criterios y evidencia registrados, sin aprobarlo."}
        body = (
            "Actúas como evaluador independiente de F.I.E.L.D. Lee y sigue .field/evaluator.md. "
            "No modifiques artefactos ni cambies su estado; devuelve hallazgos con referencias de evidencia "
            "y una recomendación. La aprobación corresponde al responsable humano registrado.\n"
        )
    else:
        meta = {"description": "F.I.E.L.D. independent evaluator: reviews one bounded artifact against registered criteria and evidence without approving it."}
        body = (
            "You are the F.I.E.L.D. independent evaluator. Read and follow .field/evaluator.md. "
            "Do not edit artifacts or change their status; return findings with evidence references and a "
            "recommendation. Approval belongs to the recorded human owner.\n"
        )
    return frontmatter({**extra, **meta}) + body

def command_texts(language):
    """Return {command name: canonical localized procedure}."""
    suffix = f".{language}.md"
    return {
        item.name[:-len(suffix)]: workspace_text(item.read_text(encoding="utf-8")).rstrip() + "\n"
        for item in sorted((ASSET_ROOT / "agent" / "commands").glob(f"*{suffix}"))
    }

def command_skill_text(language, command):
    """Keep the procedure in .field/commands/; the native skill only points to it."""
    _, meta, _ = command_texts(language)[command].split("---\n", 2)
    pointer = (
        f"Lee `.field/commands/{command}.md` desde la raíz del workspace y sigue ese procedimiento con lo que el usuario escribió.\n"
        if language == "es" else
        f"Read `.field/commands/{command}.md` from the workspace root and follow that procedure with what the user wrote.\n"
    )
    return f"---\n{meta}---\n\n{pointer}"

def native_outputs(language, agent):
    outputs = {}
    for item in agent.get("native_files", []):
        if item["kind"] == "skill":
            outputs[item["path"]] = skill_text(language, agent)
        elif item["kind"] == "command_skill":
            outputs[item["path"]] = command_skill_text(language, item["command"])
        elif item["kind"] == "evaluator_agent":
            outputs[item["path"]] = evaluator_agent_text(language, item.get("frontmatter", {}))
        else:
            raise SystemExit(f"Unknown native file kind / Tipo de archivo nativo desconocido: {item['kind']}")
    return outputs

def agent_instruction(language, agent):
    content = instruction_text(language)
    if agent.get("imports_coordinator"):
        content += "\n@.field/coordinator.md\n"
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
        "field_version": FIELD_VERSION,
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
            "Este workspace contiene FIELD.md, .field/coordinator.md, registros de .field/, artefactos de trabajo "
            "en .field/artifacts/, plantillas fuente localizadas en .field/templates/ y el manifiesto de archivos "
            "gestionados. Las plantillas no son artefactos completados, evidencia ni aprobaciones. Usa el ID "
            "del contrato como nombre; por ejemplo .field/artifacts/mission-brief.md. field resume lista las rutas; el agente abre desde el workspace los archivos pertinentes en lugar de cargar automáticamente todos los artefactos.\n\n"
            "- session.json: estado durable inicial de la sesión, esquema 0.1; implementado por la CLI local, el formato puede evolucionar.\n"
            "- session-handoff.md: historial legible de handoffs.\n"
            "- manifest.json: idioma, runtime, versión de F.I.E.L.D. y archivos generados.\n"
            "- evaluator.md: protocolo del evaluador independiente.\n"
            "- commands/: procedimientos guiados, como field-frame y field-gate.\n"
            "- contracts/: contratos de etapas, artefactos y criterios de evaluación de esta versión.\n\n"
            "Configura modelo y proveedor dentro del runtime seleccionado. F.I.E.L.D. no llama APIs "
            "de modelos ni almacena credenciales.\n"
        )
    return (
        "# F.I.E.L.D. workspace\n\n"
        "This workspace contains FIELD.md, .field/coordinator.md, .field/ records, working artifacts in "
        ".field/artifacts/, localized source templates in .field/templates/, and a manifest of managed files. "
        "Templates are not completed artifacts, evidence, or approvals. Use the contract ID as the artifact "
        "filename, for example .field/artifacts/mission-brief.md. field resume lists paths; the agent opens relevant files from the workspace instead of automatically loading all artifacts.\n\n"
        "- session.json: initial durable session state, schema 0.1; implemented by the local CLI, format may evolve.\n"
        "- session-handoff.md: readable handoff history.\n"
        "- manifest.json: locale, runtime, F.I.E.L.D. version, and generated files.\n"
        "- evaluator.md: independent evaluator protocol.\n"
        "- commands/: guided procedures, such as field-frame and field-gate.\n"
        "- contracts/: stage, artifact, and evaluation-criteria contracts for this version.\n\n"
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
            "Completa .field/mission.md como contexto del engagement. Lee .field/coordinator.md y .field/README.md; "
            "usa .field/templates/ como fuente y guarda cada artefacto de trabajo en .field/artifacts/<artifact-id>.md. "
            "Conserva evidencia, decisiones y handoffs en sus registros.\n"
        )
    return (
        f"# F.I.E.L.D. engagement: {name}\n\n"
        "- Language: English\n"
        f"- Agent runtime: {agent['label']}\n"
        "- Model/provider: configured in the selected agent; not managed by F.I.E.L.D.\n"
        "- Initial stage: F — Frame the mission\n"
        "- Status: Draft\n\n"
        "Complete .field/mission.md as engagement context. Read .field/coordinator.md and .field/README.md; "
        "use .field/templates/ as source and save each working artifact in .field/artifacts/<artifact-id>.md. "
        "Keep evidence, decisions, and handoffs in their records.\n"
    )

def initial_records(language):
    if language == "es":
        return {
            ".field/mission.md": "# Misión\n\nEstado: Draft\n\n",
            ".field/evidence.md": "# Evidencia\n\nEstado: Draft\n\n",
            ".field/decisions.md": "# Decisiones\n\nEstado: Draft\n\n",
            ".field/session-handoff.md": "# Handoff de sesión\n\nSin sesiones registradas.\n",
        }
    return {
        ".field/mission.md": "# Mission\n\nStatus: Draft\n\n",
        ".field/evidence.md": "# Evidence\n\nStatus: Draft\n\n",
        ".field/decisions.md": "# Decisions\n\nStatus: Draft\n\n",
        ".field/session-handoff.md": "# Session handoff\n\nNo sessions recorded.\n",
    }

def artifacts_readme(language):
    if language == "es":
        return "# Artefactos del engagement\n\nGuarda aquí los documentos de trabajo con el nombre <artifact-id>.md, usando los IDs estables de .field/contracts/artifacts.json. Ejemplo: mission-brief.md. Crea cada uno con `field artifact <artifact-id>`, que copia su sección desde la plantilla fuente de .field/templates/, y complétalo con información respaldada por fuentes. La inicialización crea plantillas, no artefactos completados. Actualiza el mismo archivo a medida que evoluciona el trabajo; no crees otro archivo para el mismo ID. field resume lista las rutas y el agente lee solo las que corresponden a la tarea actual.\n"
    return "# Engagement artifacts\n\nSave working artifact documents here as <artifact-id>.md, using stable IDs from .field/contracts/artifacts.json. For example: mission-brief.md. Create each one with `field artifact <artifact-id>`, which copies its section from the source template under .field/templates/, then complete it with sourced information. Initialization creates templates, not completed artifacts. Update the same file as the work evolves; do not create a second file for the same artifact ID. field resume lists artifact paths, and the agent reads only files relevant to the current task.\n"

# Only one locale is installed, so cross-locale links would dangle.
CROSS_LOCALE_LINK = re.compile(r"\[[^\]]*\]\((?:\.\./(?:en|es)/[^)]*|[\w-]+\.(?:en|es)\.md)\)(?: · )?")

def workspace_text(text):
    """Adapt repository-relative links to the installed .field/ layout."""
    text = CROSS_LOCALE_LINK.sub("", text)
    return text.replace("](../../contracts/", "](../contracts/").replace("`contracts/", "`.field/contracts/")

def installed_contracts():
    return {
        f".field/contracts/{item.name}": item.read_text(encoding="utf-8")
        for item in sorted((ASSET_ROOT / "contracts").glob("*.json"))
    }

def localized_templates(language):
    source = TEMPLATE_ROOT / language
    if not source.is_dir():
        raise SystemExit(f"Template locale unavailable / Idioma de plantillas no disponible: {language}")
    files = sorted(source.glob("*.md"))
    if not files:
        raise SystemExit(f"No templates found / No se encontraron plantillas: {source}")
    return {f".field/templates/{item.name}": workspace_text(item.read_text(encoding="utf-8")) for item in files}

def digest(text):
    return hashlib.sha256(text.encode("utf-8", errors="surrogateescape")).hexdigest()

def shared_file(agent):
    """Return the instruction file if the project may already own one, such as AGENTS.md; otherwise None."""
    shared = agent.get("integration_type") in {"instruction_file", "repository_instructions"}
    return agent["instruction_file"] if shared else None

def read_exact(path):
    """Read text keeping its line endings, so the project's own content is written back unchanged."""
    with path.open(encoding="utf-8", newline="") as stream:
        return stream.read()

def inside(root, relative):
    """Resolve symlinks, so a linked file is edited instead of replaced, and refuse targets outside the workspace."""
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path leaves the workspace / La ruta sale del workspace: {relative} -> {path}")
    return path

def merge_block(existing, block):
    """Put the marked F.I.E.L.D. block into existing text, leaving everything else as it was."""
    if "\r\n" in existing:
        block = block.replace("\n", "\r\n")
    starts, ends = existing.count(BLOCK_START), existing.count(BLOCK_END)
    start, end = existing.find(BLOCK_START), existing.find(BLOCK_END)
    if (starts, ends) == (1, 1) and start < end:
        return existing[:start] + block.strip() + existing[end + len(BLOCK_END):]
    if starts or ends:
        raise ValueError("The F.I.E.L.D. markers in the instruction file are incomplete or repeated; fix them and retry / "
                         "Los marcadores F.I.E.L.D. del archivo de instrucciones están incompletos o repetidos.")
    body = block.strip()[len(BLOCK_START):-len(BLOCK_END)].strip()
    if existing.count(body) == 1:  # written by v0.1.0, before the markers existed
        return existing.replace(body, block.strip())
    newline = "\r\n" if "\r\n" in existing else "\n"
    return (existing.rstrip() + newline * 2 if existing.strip() else "") + block

def engine_outputs(language, agent):
    """Files that belong to the engine: field upgrade may renew them."""
    instruction = agent_instruction(language, agent)
    if shared_file(agent):
        instruction = f"{BLOCK_START}\n{instruction.strip()}\n{BLOCK_END}\n"
    return {
        agent["instruction_file"]: instruction,
        ".field/README.md": localized_readme(language),
        ".field/artifacts/README.md": artifacts_readme(language),
        ".field/coordinator.md": workspace_text((ASSET_ROOT / "agent" / f"coordinator.{language}.md").read_text(encoding="utf-8")),
        ".field/evaluator.md": workspace_text((ASSET_ROOT / "agent" / f"evaluator.{language}.md").read_text(encoding="utf-8")),
        **localized_templates(language),
        **installed_contracts(),
        **{f".field/commands/{name}.md": text for name, text in command_texts(language).items()},
        **native_outputs(language, agent),
    }

def build_manifest(name, language, agent, created_at, engine):
    records = ["FIELD.md", ".field/session.json", ".field/manifest.json", *initial_records(language)]
    return {
        "schema_version": "0.2",
        "project_name": "F.I.E.L.D.",
        "engagement_name": name,
        "created_at": created_at,
        "locale": language,
        "runtime_id": agent["id"],
        "runtime_label": agent["label"],
        "integration_type": agent.get("integration_type", "manual_fallback"),
        "compatibility_status": agent.get("compatibility_status", "manual_smoke_required"),
        "native_capability_status": agent.get("native_capability_status", "unassessed"),
        "instruction_file": agent["instruction_file"],
        "native_files": [item["path"] for item in agent.get("native_files", [])],
        "field_version": FIELD_VERSION,
        "managed_files": sorted([*engine, *records]),
        # Tells field upgrade whether a file was edited since the engine wrote it.
        "engine_files": {path: digest(text) for path, text in engine.items() if path != shared_file(agent)},
    }

def build_outputs(name, language, agent):
    created_at = now_utc()
    engine = engine_outputs(language, agent)
    session = initial_session(name, language, agent, created_at)
    return {
        **engine,
        "FIELD.md": localized_field_doc(name, language, agent),
        **initial_records(language),
        ".field/session.json": json.dumps(session, ensure_ascii=False, indent=2) + "\n",
        ".field/manifest.json": json.dumps(
            build_manifest(name, language, agent, created_at, engine), ensure_ascii=False, indent=2) + "\n",
    }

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

def write_workspace(target, outputs, shared=None):
    """Write all files or none. Only the shared instruction file may already exist."""
    if target.exists() and not target.is_dir():
        raise OSError(f"Destination is not a directory / El destino no es un directorio: {target}")
    if (target / ".field" / "manifest.json").exists():
        raise FileExistsError("Already a F.I.E.L.D. workspace; use field upgrade / Ya es un workspace F.I.E.L.D.; usá field upgrade.")
    original = None
    if shared and (target / shared).exists():
        shared_path = inside(target, shared)
        original = shared_path.read_bytes()
        outputs = {**outputs, shared: merge_block(read_exact(shared_path), outputs[shared])}
    conflicts = [relative for relative in outputs if (target / relative).exists() and (original is None or relative != shared)]
    if conflicts:
        message = "Refusing to overwrite / No se sobrescriben archivos:"
        raise FileExistsError(message + "\n" + "\n".join(f"- {item}" for item in conflicts))

    ensure_directory(target.parent, [])
    stage = Path(tempfile.mkdtemp(prefix=".f-i-e-l-d-init-", dir=target.parent))
    created_dirs = []
    installed_files = []
    try:
        for relative, content in outputs.items():
            staged_file = stage / relative
            staged_file.parent.mkdir(parents=True, exist_ok=True)
            staged_file.write_text(content, encoding="utf-8", newline="")

        ensure_directory(target, created_dirs)
        for relative in sorted(outputs):
            destination = target / relative
            if relative == shared and original is not None:
                shutil.copymode(shared_path, stage / relative)
                os.replace(stage / relative, shared_path)
                continue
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
        if original is not None:
            shared_path.write_bytes(original)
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
    parser.add_argument("--runtime", choices=[agent["id"] for agent in AGENTS])
    parser.add_argument("--lang", choices=("en", "es"))
    parser.add_argument("--name")
    args = parser.parse_args()

    unattended = bool(args.runtime and args.lang and args.name)
    language = args.lang or ask_language()
    agent = next((item for item in AGENTS if item["id"] == args.runtime), None) or select_agent(language)
    name = (args.name or input("Engagement name / Nombre del engagement: ")).strip()
    if not name:
        raise SystemExit("Name required / El nombre es obligatorio.")
    default_target = slugify(name)
    target_input = args.target
    if not target_input and unattended:
        target_input = default_target
    elif not target_input:
        target_input = input(
            f"Destination / Destino (default: {default_target}): "
        ).strip() or default_target
    target = Path(target_input).expanduser().resolve()
    outputs = build_outputs(name, language, agent)
    try:
        write_workspace(target, outputs, shared_file(agent))
    except (OSError, ValueError) as exc:
        print(f"F.I.E.L.D.: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc
    created = "Espacio F.I.E.L.D. creado" if language == "es" else "F.I.E.L.D. workspace created"
    print(f"{created} / Workspace: {target}")
    print(f"Agent: {agent['label']} | Language / Idioma: {language}")
    print("Review generated instructions before use / Revisá las instrucciones antes de usarlas.")

if __name__ == "__main__":
    main()
