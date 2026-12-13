#!/usr/bin/env python3
"""Deterministically validate F.I.E.L.D. contracts, docs, templates, and adapters."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ID_PATTERN = re.compile(r"^(?:[A-Z]|[a-z0-9]+(?:-[a-z0-9]+)*)$")
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)]+)\)")
FENCE = re.compile(r"^\s*(```|~~~).*?^\s*\1\s*$", re.MULTILINE | re.DOTALL)
KNOWN_ADAPTERS = {
    "codex": ("Codex", "developers.openai.com"),
    "claude-code": ("Claude Code", "docs.anthropic.com"),
    "opencode": ("OpenCode", "opencode.ai"),
    "cursor": ("Cursor", "cursor.com"),
    "copilot": ("GitHub Copilot", "docs.github.com"),
    "gemini-cli": ("Gemini CLI", "geminicli.com"),
    "generic": ("Generic / manual", None),
}
RELEASE_VERSION = re.compile(r"^\d+\.\d+\.\d+(?:(?:a|b|rc)\d+)?(?:\.dev\d+)?$")
PAIRED_DOCS = (
    ("README.md", "README.es.md"),
    ("CHANGELOG.md", "CHANGELOG.es.md"),
    ("CONTRIBUTING.md", "CONTRIBUTING.es.md"),
    ("SECURITY.md", "SECURITY.es.md"),
    ("docs/en/README.md", "docs/es/README.md"),
    ("docs/en/ceremonies.md", "docs/es/ceremonies.md"),
    ("docs/en/decisions/0001-harness-boundaries.md", "docs/es/decisions/0001-harness-boundaries.md"),
    ("docs/en/harness.md", "docs/es/harness.md"),
    ("docs/en/localization.md", "docs/es/localization.md"),
    ("docs/en/method.md", "docs/es/method.md"),
    ("docs/en/artifact-flow.md", "docs/es/flujo-artefactos.md"),
    ("docs/en/references.md", "docs/es/references.md"),
    ("docs/en/installation.md", "docs/es/instalacion.md"),
    ("docs/en/runtime-smoke-record.md", "docs/es/runtime-smoke-record.md"),
    ("docs/en/evaluation.md", "docs/es/evaluacion.md"),
    ("agent/evaluator.en.md", "agent/evaluator.es.md"),
    ("agent/commands/field-frame.en.md", "agent/commands/field-frame.es.md"),
    ("agent/commands/field-investigate.en.md", "agent/commands/field-investigate.es.md"),
    ("agent/commands/field-engineer.en.md", "agent/commands/field-engineer.es.md"),
    ("agent/commands/field-launch.en.md", "agent/commands/field-launch.es.md"),
    ("agent/commands/field-deliver.en.md", "agent/commands/field-deliver.es.md"),
    ("agent/commands/field-gate.en.md", "agent/commands/field-gate.es.md"),
    ("templates/en/evaluation-record.md", "templates/es/evaluation-record.md"),
    ("docs/en/guides/index.md", "docs/es/guides/index.md"),
    ("docs/en/guides/opportunity-value.md", "docs/es/guides/oportunidad-valor.md"),
    ("docs/en/guides/governance.md", "docs/es/guides/gobernanza.md"),
    ("docs/en/guides/adoption.md", "docs/es/guides/adopcion.md"),
    ("docs/en/guides/workflow-delivery.md", "docs/es/guides/diseno-entrega.md"),
    ("docs/en/guides/first-engagement.md", "docs/es/guides/primer-engagement.md"),
    ("docs/en/guides/end-to-end-playbook.md", "docs/es/guides/playbook-fin-a-fin.md"),
    ("docs/en/cli-reference.md", "docs/es/referencia-cli.md"),
    ("docs/en/validation.md", "docs/es/validacion.md"),
    ("examples/session-lifecycle/README.md", "examples/session-lifecycle/README.es.md"),
    ("examples/synthetic-engagement/README.md", "examples/synthetic-engagement/README.es.md"),
    ("starter/README.md", "starter/README.es.md"),
    ("templates/en/index.md", "templates/es/index.md"),
)

def markdown_targets(path):
    text = path.read_text(encoding="utf-8")
    text = FENCE.sub("", text)
    return [match.group(1).strip("<>").split()[0] for match in MARKDOWN_LINK.finditer(text)]

def load_json(path, errors):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"{path}: file is missing; restore the required contract or update its references.")
    except json.JSONDecodeError as exc:
        errors.append(f"{path}: invalid JSON at line {exc.lineno}, column {exc.colno}; fix the JSON syntax.")
    return None

def check_ids(items, path, errors):
    seen = set()
    for item in items:
        identifier = item.get("id") if isinstance(item, dict) else None
        if not isinstance(identifier, str) or not ID_PATTERN.fullmatch(identifier):
            errors.append(f"{path}: invalid or missing stable ID {identifier!r}; use lowercase words separated by hyphens.")
        elif identifier in seen:
            errors.append(f"{path}: duplicate ID {identifier!r}; keep each contract ID unique.")
        else:
            seen.add(identifier)
    return seen

def check_contracts(root, errors):
    stages_path = root / "contracts" / "stages.json"
    artifacts_path = root / "contracts" / "artifacts.json"
    stages_data = load_json(stages_path, errors)
    artifacts_data = load_json(artifacts_path, errors)
    if not isinstance(stages_data, dict) or not isinstance(artifacts_data, dict):
        return None

    stages = stages_data.get("stages")
    artifacts = artifacts_data.get("artifacts")
    if not isinstance(stages, list) or not isinstance(artifacts, list):
        errors.append("contracts: stages and artifacts must be arrays; restore the contract structure.")
        return None

    stage_ids = check_ids(stages, stages_path, errors)
    artifact_ids = check_ids(artifacts, artifacts_path, errors)
    artifacts_by_id = {item["id"]: item for item in artifacts if isinstance(item, dict) and isinstance(item.get("id"), str)}
    for stage in stages:
        if not isinstance(stage, dict):
            continue
        stage_id = stage.get("id")
        refs = stage.get("artifacts")
        if not isinstance(refs, list):
            errors.append(f"{stages_path}: stage {stage_id!r} has no artifact list; add its referenced IDs.")
            continue
        for artifact_id in refs:
            if artifact_id not in artifact_ids:
                errors.append(
                    f"{stages_path}: stage {stage_id!r} references unknown artifact {artifact_id!r}; "
                    "add it to contracts/artifacts.json or correct the reference."
                )
            elif artifacts_by_id.get(artifact_id, {}).get("stage") != stage_id:
                errors.append(
                    f"{artifacts_path}: artifact {artifact_id!r} has a stage inconsistent with "
                    f"{stages_path}; align both contract entries."
                )

    for artifact in artifacts:
        if not isinstance(artifact, dict):
            continue
        identifier = artifact.get("id", "<missing>")
        labels = artifact.get("labels")
        if not isinstance(labels, dict) or not all(isinstance(labels.get(locale), str) and labels[locale] for locale in ("en", "es")):
            errors.append(
                f"{artifacts_path}: artifact {identifier!r} lacks an en/es label; add both localized labels."
            )
    return artifacts

def check_template_catalogs(root, artifacts, errors):
    if artifacts is None:
        return
    for locale in ("en", "es"):
        catalog = root / "templates" / locale / "index.md"
        if not catalog.is_file():
            errors.append(f"{catalog}: catalog is missing; add the localized artifact catalog.")
            continue
        lines = catalog.read_text(encoding="utf-8").splitlines()
        for artifact in artifacts:
            if not isinstance(artifact, dict) or not isinstance(artifact.get("id"), str):
                continue
            identifier = artifact["id"]
            row = next((line for line in lines if f"`{identifier}`" in line), None)
            if row is None:
                errors.append(
                    f"{catalog}: artifact {identifier!r} has no catalog row; map it to a localized template section."
                )
                continue
            targets = markdown_targets_from_text(row)
            target = next((value for value in targets if f"#{identifier}" in value), None)
            if target is None:
                errors.append(
                    f"{catalog}: artifact {identifier!r} has no link to its #{identifier} section; add the template link."
                )
                continue
            file_part, fragment = target.split("#", 1)
            template = (catalog.parent / file_part).resolve()
            if not template.is_file():
                errors.append(
                    f"{catalog}: artifact {identifier!r} points to missing template {file_part!r}; create the file or fix the link."
                )
            elif fragment != identifier or f"## {identifier}" not in template.read_text(encoding="utf-8"):
                errors.append(
                    f"{catalog}: artifact {identifier!r} does not resolve to a matching section; add heading ## {identifier}."
                )

def markdown_targets_from_text(text):
    return [match.group(1).strip("<>").split()[0] for match in MARKDOWN_LINK.finditer(text)]

def check_language_pairs(root, errors):
    for source_rel, target_rel in PAIRED_DOCS:
        source = root / source_rel
        target = root / target_rel
        if not source.is_file():
            errors.append(f"{source_rel}: paired English/Spanish document is missing; add the source file.")
            continue
        if not target.is_file():
            errors.append(f"{target_rel}: paired English/Spanish document is missing; add its translation.")
            continue
        expected_source_link = (target.resolve())
        expected_target_link = (source.resolve())
        for current, expected, language in (
            (source, expected_source_link, "English"),
            (target, expected_target_link, "Spanish"),
        ):
            found = False
            for raw in markdown_targets(current):
                path_part = raw.split("#", 1)[0]
                if not path_part or path_part.startswith(("http:", "https:", "mailto:")):
                    continue
                destination = (current.parent / unquote(path_part)).resolve()
                if destination == expected:
                    found = True
                    break
            if not found:
                errors.append(
                    f"{current.relative_to(root)}: add a reciprocal link to the paired {language}/other-language file."
                )

def check_markdown_links(root, errors):
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts or "validation" in path.relative_to(root).parts:
            continue
        try:
            targets = markdown_targets(path)
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{path.relative_to(root)}: cannot read Markdown file: {exc}")
            continue
        for raw in targets:
            if raw.startswith(("http:", "https:", "mailto:", "#")):
                continue
            target = raw.split("#", 1)[0].split("?", 1)[0]
            if not target:
                continue
            decoded = unquote(target)
            destination = (root / decoded.lstrip("/")) if decoded.startswith("/") else (path.parent / decoded)
            if not destination.exists():
                errors.append(
                    f"{path.relative_to(root)}: local link {raw!r} points to missing path "
                    f"{destination.relative_to(root) if destination.is_relative_to(root) else destination}; fix the link or restore the target."
                )

def check_agents(root, errors):
    path = root / "starter" / "agents.json"
    data = load_json(path, errors)
    if not isinstance(data, dict) or not isinstance(data.get("agents"), list):
        errors.append(f"{path}: expected an agents array; restore the runtime registry.")
        return
    if data.get("schema_version") != "0.2":
        errors.append(f"{path}: expected registry schema 0.2; update the registry format and validator together.")
    agents = data["agents"]
    ids = check_ids(agents, path, errors)
    for agent in agents:
        if not isinstance(agent, dict):
            continue
        identifier = agent.get("id")
        label = agent.get("label")
        instruction = agent.get("instruction_file")
        reference = agent.get("reference")
        if not label or not instruction:
            errors.append(f"{path}: runtime {identifier!r} needs a label and instruction_file.")
        native_status = agent.get("native_capability_status")
        native_files = agent.get("native_files", [])
        allowed_native = {"not_applicable"} if identifier == "generic" else {"unassessed", "documented"}
        if native_status not in allowed_native:
            errors.append(
                f"{path}: runtime {identifier!r} native_capability_status must be one of {sorted(allowed_native)}; "
                "only official documentation can move it to 'documented'."
            )
        if native_status == "documented":
            references = agent.get("native_references")
            if not native_files or not isinstance(references, list) or not references or not all(
                isinstance(url, str) and url.startswith("https://") for url in references
            ):
                errors.append(f"{path}: runtime {identifier!r} is 'documented' but needs native_files and HTTPS native_references.")
        elif native_files:
            errors.append(f"{path}: runtime {identifier!r} declares native_files without a 'documented' native capability.")
        for item in native_files if isinstance(native_files, list) else []:
            target = item.get("path") if isinstance(item, dict) else None
            if (
                not isinstance(target, str) or not target or target.startswith(("/", "\\")) or ".." in Path(target).parts
                or item.get("kind") not in {"skill", "command_skill", "evaluator_agent"}
            ):
                errors.append(f"{path}: runtime {identifier!r} has an unsafe native file path or unknown kind: {item!r}.")
            elif item["kind"] == "command_skill":
                command = item.get("command")
                if not isinstance(command, str) or Path(target).parent.name != command or not all(
                    (root / "agent" / "commands" / f"{command}.{locale}.md").is_file() for locale in ("en", "es")
                ):
                    errors.append(f"{path}: runtime {identifier!r} command skill {target!r} needs a matching folder name and agent/commands/ files in both languages.")
        if not isinstance(instruction, str) or not instruction or instruction.startswith(("/", "\\")) or ".." in Path(instruction).parts:
            errors.append(f"{path}: runtime {identifier!r} needs a safe repository-relative instruction_file target.")
        known = KNOWN_ADAPTERS.get(identifier)
        if known is None:
            errors.append(f"{path}: runtime {identifier!r} has no validator metadata; add its official reference domain.")
            continue
        expected_label, domain = known
        if label != expected_label:
            errors.append(f"{path}: runtime {identifier!r} label should be {expected_label!r} to match adapter documentation.")
        if domain is None:
            if reference not in (None, ""):
                errors.append(f"{path}: generic/manual runtime should not claim a vendor reference.")
        else:
            parsed = urlparse(reference or "")
            host = parsed.hostname or ""
            if parsed.scheme != "https" or not (host == domain or host.endswith("." + domain)):
                errors.append(
                    f"{path}: runtime {identifier!r} needs an HTTPS official reference under {domain}; update the registry."
                )
    docs = [root / "starter" / "README.md", root / "starter" / "README.es.md"]
    for doc in docs:
        if not doc.is_file() or "agents.json" not in doc.read_text(encoding="utf-8"):
            errors.append(f"{doc}: link to the agent registry as the source of supported runtime options.")
    registry_names = {label.casefold() for label, _domain in KNOWN_ADAPTERS.values()}
    registry_ids = {agent.get("id") for agent in agents if isinstance(agent, dict)}
    for doc in docs:
        if not doc.is_file():
            continue
        content = doc.read_text(encoding="utf-8").casefold()
        for identifier, (label, _domain) in KNOWN_ADAPTERS.items():
            if label.casefold() in content and identifier not in registry_ids:
                errors.append(f"{doc.relative_to(root)}: advertises unsupported runtime {label!r}; remove it or add a verified registry entry.")

def check_release_metadata(root, errors):
    pyproject = root / "pyproject.toml"
    if not pyproject.is_file():
        return  # installed package: release metadata is checked in the source tree only
    text = pyproject.read_text(encoding="utf-8")
    for expected in ('license = "MIT"', 'license-files = ["LICENSE"]', 'dynamic = ["version"]', 'path = "starter/version.json"'):
        if expected not in text:
            errors.append(f"pyproject.toml: expected {expected!r}; keep license and version metadata in one place.")
    license_file = root / "LICENSE"
    if not license_file.is_file() or not license_file.read_text(encoding="utf-8").startswith("MIT License"):
        errors.append("LICENSE: MIT license text is missing; restore it to match pyproject.toml.")
    data = load_json(root / "starter" / "version.json", errors)
    version = data.get("version") if isinstance(data, dict) else None
    if not isinstance(version, str) or not RELEASE_VERSION.match(version):
        errors.append(f"starter/version.json: version {version!r} must be a PEP 440 release such as 0.1.0 or 0.2.0.dev0.")

def validate(root):
    errors = []
    artifacts = check_contracts(root, errors)
    criteria_path = root / "contracts" / "evaluation-criteria.json"
    criteria_data = load_json(criteria_path, errors)
    if isinstance(criteria_data, dict):
        criteria = criteria_data.get("criteria")
        if not isinstance(criteria, list):
            errors.append(f"{criteria_path}: criteria must be an array; restore the evaluator criterion registry.")
        else:
            check_ids(criteria, criteria_path, errors)
    check_template_catalogs(root, artifacts, errors)
    check_language_pairs(root, errors)
    check_markdown_links(root, errors)
    check_agents(root, errors)
    check_release_metadata(root, errors)
    return errors

def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate F.I.E.L.D. contracts and localized content / Validar contratos y contenido localizado."
    )
    parser.add_argument("root", nargs="?", help="Repository root / Raíz del repositorio")
    args = parser.parse_args(argv)
    root = Path(args.root).expanduser().resolve() if args.root else Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"{len(errors)} validation error(s) / {len(errors)} error(es) de validación.", file=sys.stderr)
        return 1
    print("F.I.E.L.D. validation passed / Validación de F.I.E.L.D. correcta.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
