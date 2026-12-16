#!/usr/bin/env python3
"""Build the offline, bilingual F.I.E.L.D. documentation portal."""
import argparse
import html
import json
import posixpath
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs/site"
REPO = "https://github.com/Modern-Ash/F.I.E.L.D."
STAGE_FILES = {"F": "F-frame", "I": "I-investigate", "E": "E-engineer",
               "L": "L-launch", "D": "D-deliver"}
INPUTS = {
    "F": ["expansion-roadmap?", "asset-distillation-log?"],
    "I": ["mission-brief", "opportunity-portfolio", "stakeholder-decision-map", "value-hypothesis"],
    "E": ["operational-reality-map", "evidence-ledger", "system-data-terrain", "stakeholder-decision-map", "workflow-baseline", "value-hypothesis"],
    "L": ["poc-acceptance-contract", "value-hypothesis", "ai-human-boundary", "architecture-decision-record", "governance-risk-overlay", "state-action-evidence-model", "eval-pack", "workflow-baseline", "stakeholder-decision-map"],
    "D": ["pilot-decision", "evaluation-results", "field-signal-log", "minimum-viable-loop", "state-action-evidence-model", "governance-risk-overlay", "adoption-plan", "stakeholder-decision-map"],
}
DOC_PAIRS = [
    ("README", "README"), ("method", "method"), ("artifact-flow", "flujo-artefactos"),
    ("ceremonies", "ceremonies"), ("cli-reference", "referencia-cli"),
    ("evaluation", "evaluacion"), ("harness", "harness"),
    ("installation", "instalacion"), ("localization", "localization"),
    ("references", "references"), ("runtime-smoke-record", "runtime-smoke-record"),
    ("validation", "validacion"), ("decisions/0001-harness-boundaries", "decisions/0001-harness-boundaries"),
    ("guides/index", "guides/index"), ("guides/adoption", "guides/adopcion"),
    ("guides/end-to-end-playbook", "guides/playbook-fin-a-fin"),
    ("guides/first-engagement", "guides/primer-engagement"),
    ("guides/governance", "guides/gobernanza"),
    ("guides/opportunity-value", "guides/oportunidad-valor"),
    ("guides/workflow-delivery", "guides/diseno-entrega"),
]


def esc(value):
    return html.escape(str(value), quote=True)


def route_link(route, label):
    return f'<a href="#/{esc(route)}">{esc(label)}</a>'


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def title_of(source):
    match = re.search(r"^#\s+(.+)$", source, re.M)
    return match.group(1).strip() if match else "Documentation"


class Links(HTMLParser):
    def __init__(self, resolve):
        super().__init__(convert_charrefs=False)
        self.resolve = resolve
        self.parts = []

    def handle_starttag(self, tag, attrs):
        self.tag(tag, attrs, False)

    def handle_startendtag(self, tag, attrs):
        self.tag(tag, attrs, True)

    def tag(self, tag, attrs, closed):
        values = []
        for key, value in attrs:
            if value is None:
                values.append(key)
                continue
            if key in ("href", "src"):
                value = self.resolve(value, key == "src")
            values.append(f'{key}="{esc(value)}"')
        suffix = (" " + " ".join(values)) if values else ""
        self.parts.append(f"<{tag}{suffix}{' /' if closed else ''}>")

    def handle_endtag(self, tag):
        self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        self.parts.append(data)

    def handle_entityref(self, name):
        self.parts.append(f"&{name};")

    def handle_charref(self, name):
        self.parts.append(f"&#{name};")

    def handle_comment(self, data):
        pass


def build():
    stages = json.loads(read("contracts/stages.json"))["stages"]
    artifacts = json.loads(read("contracts/artifacts.json"))["artifacts"]
    guidance = json.loads(read("docs/site/workflow-guidance.json"))
    if set(guidance) != {s["id"] for s in stages} or set(INPUTS) != set(guidance):
        raise ValueError("Workflow guidance must cover exactly the contracted stages")
    artifact_by_id = {a["id"]: a for a in artifacts}
    for inputs in INPUTS.values():
        for item in inputs:
            if item.rstrip("?") not in artifact_by_id:
                raise ValueError(f"Unknown input artifact: {item}")
    pages, source_routes, pairs = {}, {}, {}
    docs_dir = ROOT / "docs"
    for lang in ("en", "es"):
        for file in sorted((docs_dir / lang).rglob("*.md")):
            source = file.relative_to(ROOT).as_posix()
            slug = file.relative_to(docs_dir / lang).with_suffix("").as_posix()
            route = f"{lang}/docs/{slug}"
            source_routes[source] = route
            pages[route] = {"lang": lang, "kind": "doc", "source": source}
        for stage, stem in STAGE_FILES.items():
            source = f"templates/{lang}/{stem}.md"
            route = f"{lang}/templates/{stem}"
            source_routes[source] = route
            pages[route] = {"lang": lang, "kind": "template", "source": source}
            pages[f"{lang}/stages/{stage}"] = {"lang": lang, "kind": "stage", "stage": stage}
            text = read(source)
            matches = list(re.finditer(r"^##\s+([^\n]+)\s*$", text, re.M))
            for i, match in enumerate(matches):
                aid = match.group(1).strip()
                if aid not in artifact_by_id:
                    continue
                if artifact_by_id[aid]["stage"] != stage:
                    raise ValueError(f"Wrong stage for {aid}")
                end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
                pages[f"{lang}/artifacts/{aid}"] = {
                    "lang": lang, "kind": "artifact", "source": source,
                    "markdown": text[match.start():end], "stage": stage,
                }
        for stem in ("index", "ceremony", "evaluation-record"):
            source = f"templates/{lang}/{stem}.md"
            route = f"{lang}/templates/{stem}"
            source_routes[source] = route
            pages[route] = {"lang": lang, "kind": "template", "source": source}
        for a in artifacts:
            if f"{lang}/artifacts/{a['id']}" not in pages:
                raise ValueError(f"Missing template section: {lang}/{a['id']}")
    for en, es in DOC_PAIRS:
        a, b = f"en/docs/{en}", f"es/docs/{es}"
        if a in pages and b in pages:
            pairs[a], pairs[b] = b, a
    for route in pages:
        if route.startswith("en/") or route.startswith("es/"):
            other = ("es/" if route.startswith("en/") else "en/") + route[3:]
            if route not in pairs and other in pages:
                pairs[route] = other

    def resolve_link(value, source, route, image=False):
        url = urlsplit(value)
        if url.scheme or value.startswith("//"):
            return value
        if not url.path:
            return "#/" + route + ("?section=" + quote(unquote(url.fragment)) if url.fragment else "")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(url.path)))
        if target.startswith("../") or target.startswith("/"):
            return value
        dest = source_routes.get(target)
        fragment = unquote(url.fragment)
        if dest and target.startswith("templates/") and fragment:
            lang = dest[:2]
            artifact_route = f"{lang}/artifacts/{fragment}"
            if artifact_route in pages:
                return "#/" + artifact_route
        if dest:
            return "#/" + dest + ("?section=" + quote(fragment) if fragment else "")
        base = "https://raw.githubusercontent.com/Modern-Ash/F.I.E.L.D./main/" if image else REPO + "/blob/main/"
        return base + quote(target, safe="/") + ("?" + url.query if url.query else "") + ("#" + url.fragment if url.fragment else "")

    for route, page in pages.items():
        page["route"] = route
        page["other"] = pairs.get(route, ("es" if page["lang"] == "en" else "en") + "/home")
        if page["kind"] == "stage":
            continue
        source = page["source"]
        text = page.pop("markdown", None)
        if text is None:
            text = read(source)
        page["title"] = title_of(text) if page["kind"] != "artifact" else re.search(r"^##\s+(.+)$", text, re.M).group(1)
        text = re.sub(r"<!-- language-link -->\s*\[[^\n]+\]\([^\n]+\)\s*", "", text)
        rendered = markdown.markdown(text, extensions=["fenced_code", "tables", "toc", "sane_lists"])
        parser = Links(lambda value, image: resolve_link(value, source, route, image))
        parser.feed(rendered)
        page["html"] = "".join(parser.parts)
        page["search"] = re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", page["html"]))[:12000]
    for lang in ("en", "es"):
        for s in stages:
            route = f"{lang}/stages/{s['id']}"
            pages[route].update(route=route, title=s["labels"][lang], other=("es" if lang == "en" else "en") + "/stages/" + s["id"])
    data = {"pages": pages, "stages": stages, "artifacts": artifacts, "inputs": INPUTS,
            "guidance": guidance}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    shell = (SITE / "shell.html").read_text(encoding="utf-8")
    return shell.replace("@@CSS@@", (SITE / "site.css").read_text(encoding="utf-8")).replace(
        "@@DATA@@", payload).replace("@@JS@@", (SITE / "site.js").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if the committed portal is stale")
    args = parser.parse_args()
    output = build()
    target = ROOT / "docs/index.html"
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != output:
            raise SystemExit("docs/index.html is stale. Run python scripts/build-docs.py")
    else:
        target.write_text(output, encoding="utf-8")
    print("Documentation portal is up to date.")


if __name__ == "__main__":
    main()
