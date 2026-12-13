"""Self-check: every runtime produces a workspace whose links resolve and whose native files exist."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import field_init  # noqa: E402
import field_stage  # noqa: E402
import field_validate  # noqa: E402


class ReleaseMetadataTest(unittest.TestCase):
    def test_version_drift_is_reported(self):
        root = Path(__file__).resolve().parents[1]
        errors = []
        field_validate.check_release_metadata(root, errors)
        self.assertEqual(errors, [])
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp)
            (fake / "starter").mkdir()
            (fake / "pyproject.toml").write_text('version = "0.1.0"\n', encoding="utf-8")
            (fake / "starter" / "version.json").write_text('{"version": "0.1.0-dev"}', encoding="utf-8")
            field_validate.check_release_metadata(fake, errors)
        self.assertTrue(any("dynamic" in e for e in errors))
        self.assertTrue(any("LICENSE" in e for e in errors))
        self.assertTrue(any("PEP 440" in e for e in errors))


class ExistingWorkspaceTest(unittest.TestCase):
    cli = Path(field_init.__file__).with_name("field.py")

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(self.cli), *map(str, args)], capture_output=True, text=True,
                              stdin=subprocess.DEVNULL)

    def init(self, target, runtime="claude-code"):
        return self.run_cli("init", target, "--runtime", runtime, "--lang", "en", "--name", "Synthetic")

    def test_init_keeps_existing_instructions(self):
        for agent in field_init.AGENTS:
            with self.subTest(runtime=agent["id"]), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / agent["instruction_file"]
                path.parent.mkdir(parents=True, exist_ok=True)
                original = "# Mine\r\nUse tabs. ñ\r\n".encode()
                path.write_bytes(original)
                result = self.init(tmp, agent["id"])
                if field_init.shared_file(agent):
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertTrue(path.read_bytes().startswith(original))
                    self.assertEqual(path.read_bytes().count(b"FIELD:START"), 1)
                    self.assertNotIn(b"\n", path.read_bytes().replace(b"\r\n", b""))
                else:  # F.I.E.L.D. owns this file name, so an existing one is a conflict.
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(path.read_bytes(), original)
                    self.assertFalse((Path(tmp) / ".field").exists())

    def test_init_failure_restores_instructions(self):
        agent = next(item for item in field_init.AGENTS if item["id"] == "claude-code")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp).resolve()
            (target / "CLAUDE.md").write_bytes(b"mine")
            outputs = field_init.build_outputs("Synthetic", "en", agent)
            replace, calls = field_init.os.replace, []

            def failing(source, destination):
                calls.append(destination)
                if len(calls) == len(outputs):
                    raise OSError("synthetic failure")
                return replace(source, destination)

            field_init.os.replace = failing
            try:
                with self.assertRaises(OSError):
                    field_init.write_workspace(target, outputs, "CLAUDE.md")
            finally:
                field_init.os.replace = replace
            self.assertEqual((target / "CLAUDE.md").read_bytes(), b"mine")
            self.assertEqual([item.name for item in target.iterdir()], ["CLAUDE.md"])

    def test_symlinked_instructions(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as outside:
            target = Path(tmp)
            (target / "AGENTS.md").write_text("mine\n", encoding="utf-8")
            (target / "CLAUDE.md").symlink_to("AGENTS.md")
            self.assertEqual(self.init(target).returncode, 0)
            self.assertTrue((target / "CLAUDE.md").is_symlink())
            self.assertIn("FIELD:START", (target / "AGENTS.md").read_text(encoding="utf-8"))
            foreign = Path(outside) / "shared.md"
            foreign.write_text("mine\n", encoding="utf-8")
            (target / "other").mkdir()
            (target / "other" / "CLAUDE.md").symlink_to(foreign)
            self.assertEqual(self.init(target / "other").returncode, 2)
            self.assertEqual(foreign.read_text(encoding="utf-8"), "mine\n")

    def test_init_without_answers_explains_the_options(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_cli("init", Path(tmp) / "ws")
            self.assertEqual(result.returncode, 2)
            self.assertIn("--runtime", result.stderr)

    def test_upgrade_renews_engine_files_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            self.assertEqual(self.init(target).returncode, 0)
            manifest_path = target / ".field/manifest.json"

            def snapshot():
                return {path.relative_to(target).as_posix(): path.read_bytes() for path in target.rglob("*") if path.is_file()}

            before = snapshot()
            self.assertEqual(self.run_cli("upgrade", target).returncode, 0)
            self.assertEqual(snapshot(), before)

            # Make it look like v0.1.0: no hashes, no markers, no guided commands; plus the user's own work.
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["field_version"] = "0.1.0"
            del manifest["engine_files"]
            manifest["managed_files"] = [item for item in manifest["managed_files"] if "field-frame" not in item]
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            for relative in (".field/commands/field-frame.md", ".claude/skills/field-frame/SKILL.md"):
                (target / relative).unlink()
            claude = target / "CLAUDE.md"
            plain = claude.read_text(encoding="utf-8").replace("<!-- FIELD:START -->\n", "").replace("<!-- FIELD:END -->\n", "")
            claude.write_text("Before\n" + plain + "After\n", encoding="utf-8")
            (target / ".field/coordinator.md").write_text("my edits\n", encoding="utf-8")
            records = ("FIELD.md", ".field/mission.md", ".field/decisions.md", ".field/evidence.md",
                       ".field/session-handoff.md", ".field/artifacts/mission-brief.md")
            for relative in records:
                (target / relative).write_text("my record\n", encoding="utf-8")
            session = (target / ".field/session.json").read_bytes()

            before = snapshot()
            self.assertIn("field-frame", self.run_cli("upgrade", target, "--dry-run").stdout)
            self.assertEqual(snapshot(), before)
            result = self.run_cli("upgrade", target)
            self.assertEqual(result.returncode, 0, result.stderr)
            for relative in records:
                self.assertEqual((target / relative).read_text(encoding="utf-8"), "my record\n")
            self.assertEqual((target / ".field/session.json").read_bytes(), session)
            self.assertTrue((target / ".claude/skills/field-frame/SKILL.md").is_file())
            text = claude.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("Before\n<!-- FIELD:START -->") and text.endswith("After\n"), text)
            self.assertEqual(text.count("# F.I.E.L.D. instructions"), 1)
            copies = list((target / ".field/backups").glob("*/.field/coordinator.md"))
            self.assertEqual([item.read_text(encoding="utf-8") for item in copies], ["my edits\n"])
            self.assertEqual(self.run_cli("doctor", target).returncode, 0)
            before = snapshot()
            self.assertEqual(self.run_cli("upgrade", target).returncode, 0)
            self.assertEqual(snapshot(), before)

    def test_upgrade_refuses_unsafe_cases(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            self.assertEqual(self.run_cli("upgrade", target).returncode, 2)
            self.init(target)
            manifest_path = target / ".field/manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            skill = ".claude/skills/field-frame/SKILL.md"
            manifest["managed_files"].remove(skill)
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            (target / skill).write_text("someone else's skill\n", encoding="utf-8")
            result = self.run_cli("upgrade", target)
            self.assertEqual(result.returncode, 2)
            self.assertIn(skill, result.stderr)
            self.assertEqual((target / skill).read_text(encoding="utf-8"), "someone else's skill\n")
            manifest["field_version"] = "99.0.0"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            self.assertIn("99.0.0", self.run_cli("upgrade", target).stderr)


class WorkspaceGenerationTest(unittest.TestCase):
    def test_each_runtime_and_locale(self):
        for agent in field_init.AGENTS:
            for language in ("en", "es"):
                with self.subTest(runtime=agent["id"], locale=language), tempfile.TemporaryDirectory() as tmp:
                    target = Path(tmp) / "ws"
                    outputs = field_init.build_outputs("Synthetic", language, agent)
                    field_init.write_workspace(target, outputs)
                    errors = []
                    field_validate.check_markdown_links(target, errors)
                    self.assertEqual(errors, [])
                    commands = {"field-frame", "field-investigate", "field-engineer", "field-launch", "field-deliver", "field-gate"}
                    self.assertEqual({path.stem for path in (target / ".field/commands").glob("*.md")}, commands)
                    if agent.get("native_files"):
                        self.assertEqual({item["command"] for item in agent["native_files"] if item["kind"] == "command_skill"}, commands)
                    for item in agent.get("native_files", []):
                        text = (target / item["path"]).read_text(encoding="utf-8")
                        self.assertTrue(text.startswith("---\n"), item["path"])
                        self.assertIn("description:", text)
                        for key, value in item.get("frontmatter", {}).items():
                            self.assertIn(f'{key}: "{value}"', text)
                    self.assertTrue((target / ".field/contracts/evaluation-criteria.json").is_file())
                    self.assertTrue((target / ".field/evaluator.md").is_file())

    def test_handoff_sets_active_task_and_owner(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "ws"
            field_init.write_workspace(target, field_init.build_outputs("Synthetic", "en", field_init.AGENTS[0]))
            cli = Path(field_init.__file__).with_name("field.py")
            subprocess.run(
                [sys.executable, str(cli), "handoff", str(target), "--task", "Draft mission brief",
                 "--status", "waiting_for_human", "--decision-owner", "Synthetic owner", "--next-action", "Owner decides G0"],
                check=True, capture_output=True,
            )
            session = json.loads((target / ".field/session.json").read_text(encoding="utf-8"))
            self.assertEqual(session["active_task"], "Draft mission brief")
            self.assertEqual(session["decision_owner"], "Synthetic owner")
            self.assertNotIn("task", session)
            resumed = subprocess.run([sys.executable, str(cli), "resume", str(target)], check=True, capture_output=True, text=True)
            self.assertIn("Draft mission brief", resumed.stdout)
            self.assertIn("Synthetic owner", resumed.stdout)

    def test_guided_frame_to_gate(self):
        cli = Path(field_init.__file__).with_name("field.py")
        for language in ("en", "es"):
            with self.subTest(locale=language), tempfile.TemporaryDirectory() as tmp:
                target = Path(tmp) / "ws"
                field_init.write_workspace(target, field_init.build_outputs("Synthetic", language, field_init.AGENTS[0]))

                def run(*args):
                    return subprocess.run([sys.executable, str(cli), *args], capture_output=True, text=True)

                def session():
                    return json.loads((target / ".field/session.json").read_text(encoding="utf-8"))

                for artifact in ("mission-brief", "stakeholder-decision-map", "opportunity-portfolio", "value-hypothesis"):
                    self.assertEqual(run("artifact", artifact, str(target)).returncode, 0)
                brief = target / ".field/artifacts/mission-brief.md"
                self.assertNotIn("## stakeholder-decision-map", brief.read_text(encoding="utf-8"))
                self.assertEqual(run("artifact", "mission-brief", str(target)).returncode, 2)
                self.assertEqual(run("artifact", "../escape", str(target)).returncode, 2)
                self.assertEqual(run("check", str(target)).returncode, 1)

                # Advancing without a go decision warns but keeps the handoff.
                early = run("handoff", str(target), "--task", "T", "--stage", "E", "--next-action", "N")
                self.assertEqual(early.returncode, 0)
                self.assertIn("G0, G1", early.stderr)

                self.assertEqual(run("gate", "G0", str(target), "--decision", "go", "--owner", " ", "--rationale", "R").returncode, 2)
                self.assertNotIn("gate_decisions", session())
                gated = run("gate", "G0", str(target), "--decision", "revise", "--owner", "Synthetic owner", "--rationale", "Scope")
                self.assertEqual(gated.returncode, 0, gated.stderr)
                self.assertEqual((session()["stage"], session()["gate"], session()["status"]), ("F", "G0", "in_progress"))
                self.assertEqual(len(session()["gate_decisions"]["G0"]["open_gaps"]), 4)

                for path in (target / ".field/artifacts").glob("*.md"):
                    if path.name != "README.md":
                        text = path.read_text(encoding="utf-8")
                        path.write_text(field_stage.BRACKETED.sub("Synthetic", text), encoding="utf-8")
                        self.assertEqual(run("confirm", path.stem, str(target), "--by", "Synthetic owner").returncode, 0)
                self.assertEqual(run("check", str(target)).returncode, 0)
                run("gate", "G0", str(target), "--decision", "go", "--owner", "Synthetic owner", "--rationale", "Agreed")
                self.assertEqual((session()["stage"], session()["gate"], session()["status"]), ("I", "G1", "handed_off"))
                self.assertIsNone(session()["decision_owner"])
                self.assertEqual(session()["gate_decisions"]["G0"]["open_gaps"], [])
                self.assertEqual((target / ".field/decisions.md").read_text(encoding="utf-8").count("## G0"), 2)
                self.assertIn("Synthetic owner", run("resume", str(target)).stdout)
                run("gate", "G1", str(target), "--decision", "stop", "--owner", "Synthetic owner", "--rationale", "No value")
                self.assertEqual((session()["stage"], session()["status"]), ("I", "blocked"))
                run("gate", "G4", str(target), "--decision", "go", "--owner", "Synthetic owner", "--rationale", "Accepted")
                self.assertEqual((session()["stage"], session()["status"]), ("D", "done"))

    def test_confirmations_follow_content(self):
        cli = Path(field_init.__file__).with_name("field.py")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "ws"
            field_init.write_workspace(target, field_init.build_outputs("Synthetic", "en", field_init.AGENTS[0]))

            def run(*args):
                return subprocess.run([sys.executable, str(cli), *args], capture_output=True, text=True)

            def handoff():
                return run("handoff", str(target), "--task", "T", "--artifact", "mission-brief", "--next-action", "N")

            self.assertEqual(run("confirm", "handoff", str(target), "--by", "Ana").returncode, 2)
            self.assertEqual(run("confirm", "mission-brief", str(target), "--by", "Ana").returncode, 2)
            run("artifact", "mission-brief", str(target))
            self.assertEqual(run("confirm", "mission-brief", str(target), "--by", "Ana").returncode, 2)
            brief = target / ".field/artifacts/mission-brief.md"
            brief.write_text(field_stage.BRACKETED.sub("Synthetic", brief.read_text(encoding="utf-8")), encoding="utf-8")
            self.assertEqual(run("confirm", "mission-brief", str(target), "--by", " ").returncode, 2)
            self.assertIn("filled in; not confirmed", run("check", str(target)).stdout)
            self.assertEqual(run("confirm", "mission-brief", str(target), "--by", "Ana", "--note", "Sponsor").returncode, 0)
            self.assertIn("filled in; confirmed by Ana", run("check", str(target)).stdout)

            self.assertEqual(handoff().returncode, 0)
            self.assertIn("Latest handoff receipt: not confirmed", run("resume", str(target)).stdout)
            self.assertEqual(run("confirm", "handoff", str(target), "--by", "Luis").returncode, 0)
            self.assertIn("Latest handoff receipt: confirmed by Luis", run("resume", str(target)).stdout)
            self.assertIn("mission-brief (SHA-256 ", (target / ".field/session-handoff.md").read_text(encoding="utf-8"))

            run("gate", "G0", str(target), "--decision", "go", "--owner", "Ana", "--rationale", "R")
            brief.write_bytes(brief.read_bytes().replace(b"\n", b"\r\n"))
            self.assertIn("confirmed by Ana", run("check", str(target), "--stage", "F").stdout)
            brief.write_text(brief.read_text(encoding="utf-8") + "New scope\n", encoding="utf-8")
            checked = run("check", str(target), "--stage", "F").stdout
            self.assertIn("changed since confirmed by Ana", checked)
            self.assertIn("Changed or deleted since that decision: mission-brief", checked)
            # A new handoff needs its own receipt.
            handoff()
            log = target / ".field/session-handoff.md"
            log.write_text(log.read_text(encoding="utf-8").rstrip() + "\n", encoding="utf-8")
            self.assertNotIn("was edited", run("resume", str(target)).stdout)
            log.write_text(log.read_text(encoding="utf-8") + "Manual note\n", encoding="utf-8")
            clean = run("resume", str(target)).stdout
            self.assertNotIn("was edited", clean)
            self.assertNotIn("since that handoff", clean)
            log.write_text(log.read_text(encoding="utf-8").replace("Next action:** N", "Next action:** X"), encoding="utf-8")
            brief.unlink()
            received = run("confirm", "handoff", str(target), "--by", "Luis")
            self.assertEqual(received.returncode, 0)
            self.assertIn("was edited", received.stderr)
            self.assertIn("Changed or deleted since that handoff: mission-brief", received.stderr)
            self.assertIn("missing; had been confirmed by Ana", run("check", str(target), "--stage", "F").stdout)
            self.assertIn("was edited", handoff().stderr)
            handoff()
            self.assertIn("Latest handoff receipt: not confirmed", run("resume", str(target)).stdout)

    def test_skipped_artifact_is_not_a_gap(self):
        cli = Path(field_init.__file__).with_name("field.py")
        for language, skipped in (("en", "skipped by Ana"), ("es", "omitido por Ana")):
            with self.subTest(locale=language), tempfile.TemporaryDirectory() as tmp:
                target = Path(tmp) / "ws"
                field_init.write_workspace(target, field_init.build_outputs("Synthetic", language, field_init.AGENTS[0]))

                def run(*args):
                    return subprocess.run([sys.executable, str(cli), *args], capture_output=True, text=True)

                def skip(artifact, by="Ana", reason="Single user"):
                    return run("skip", artifact, str(target), "--by", by, "--reason", reason)

                def gate():
                    run("gate", "G0", str(target), "--decision", "revise", "--owner", "Ana", "--rationale", "R")
                    return json.loads((target / ".field/session.json").read_text(encoding="utf-8"))["gate_decisions"]["G0"]

                self.assertEqual(skip("unknown").returncode, 2)
                self.assertEqual(skip("mission-brief", by=" ").returncode, 2)
                self.assertEqual(skip("mission-brief", reason=" ").returncode, 2)
                self.assertEqual(run("check", str(target)).returncode, 1)

                others = ("stakeholder-decision-map", "opportunity-portfolio", "value-hypothesis")
                for artifact in ("mission-brief", *others):
                    self.assertEqual(skip(artifact).returncode, 0)
                checked = run("check", str(target))
                self.assertEqual(checked.returncode, 0)
                self.assertEqual(checked.stdout.count(skipped), 4)
                self.assertIn("Single user", checked.stdout)
                self.assertFalse((target / ".field/artifacts/mission-brief.md").exists())
                record = gate()
                self.assertEqual(record["open_gaps"], [])
                self.assertEqual(len(record["skipped"]), 4)
                decisions = (target / ".field/decisions.md").read_text(encoding="utf-8")
                self.assertIn("## mission-brief", decisions)

                # Writing the document ends the skip, and an existing document cannot be skipped.
                self.assertEqual(run("artifact", "mission-brief", str(target)).returncode, 0)
                self.assertEqual(skip("mission-brief").returncode, 2)
                self.assertEqual(run("check", str(target)).returncode, 1)
                brief = target / ".field/artifacts/mission-brief.md"
                brief.unlink()
                self.assertEqual(run("check", str(target)).returncode, 1)

                # The same holds for a file written by hand and then confirmed.
                other = target / ".field/artifacts/value-hypothesis.md"
                other.write_text("Synthetic\n", encoding="utf-8")
                self.assertEqual(run("confirm", "value-hypothesis", str(target), "--by", "Ana").returncode, 0)
                other.unlink()
                record = gate()
                self.assertEqual(len(record["open_gaps"]), 2)
                self.assertEqual(len(record["skipped"]), 2)

    def test_reaffirmed_gate_keeps_later_work(self):
        cli = Path(field_init.__file__).with_name("field.py")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "ws"
            field_init.write_workspace(target, field_init.build_outputs("Synthetic", "en", field_init.AGENTS[0]))

            def run(*args):
                return subprocess.run([sys.executable, str(cli), *args], capture_output=True, text=True)

            def go(gate, owner="Ana"):
                self.assertEqual(run("gate", gate, str(target), "--decision", "go", "--owner", owner, "--rationale", "R").returncode, 0)
                return json.loads((target / ".field/session.json").read_text(encoding="utf-8"))

            run("artifact", "mission-brief", str(target))
            go("G0")
            self.assertEqual(go("G1")["stage"], "E")
            run("handoff", str(target), "--task", "Draft eval-pack", "--status", "blocked", "--decision-owner", "Luis",
                "--blocker", "No cases", "--artifact", "eval-pack", "--next-action", "Collect cases")
            brief = target / ".field/artifacts/mission-brief.md"
            brief.write_text(brief.read_text(encoding="utf-8") + "New limit\n", encoding="utf-8")
            notice = "Ana must say whether the decision still applies"
            self.assertIn(notice, run("check", str(target), "--stage", "F").stdout)

            session = go("G0")
            self.assertNotIn(notice, run("check", str(target), "--stage", "F").stdout)
            kept = ("stage", "gate", "status", "active_task", "decision_owner", "blockers", "expected_artifacts", "next_action")
            self.assertEqual([session[key] for key in kept],
                             ["E", "G2", "blocked", "Draft eval-pack", "Luis", ["No cases"], ["eval-pack"], "Collect cases"])

            # After an explicit return to an earlier stage, go advances from there as usual.
            run("handoff", str(target), "--stage", "F", "--gate", "G0", "--task", "T", "--next-action", "N")
            self.assertEqual(go("G0")["stage"], "I")

    def test_documented_packet_shape_is_accepted(self):
        import field_evaluate
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "ws"
            field_init.write_workspace(target, field_init.build_outputs("Synthetic", "en", field_init.AGENTS[0]))
            criteria = json.loads((target / ".field/contracts/evaluation-criteria.json").read_text(encoding="utf-8"))["criteria"]
            packet = {
                "locale": "en",
                "artifact": {"id": "mission-brief", "version": "0.1", "path": ".field/mission.md"},
                "evaluator": {"mode": "independent", "name": "Test", "runtime": "codex"},
                "decision_owner": "Synthetic owner",
                "revision_cycle": 1,
                "evidence": [{"id": "E-001", "source": "Synthetic", "claim": "Synthetic claim", "classification": "Fact"}],
                "findings": [{"criterion_id": criteria[0]["id"], "result": "pass", "finding": "Synthetic finding.",
                              "requirement_ref": criteria[0]["requirement_ref"], "evidence_refs": ["E-001"]},
                             {"criterion_id": "source-traceability", "result": "pass", "finding": "Agent-supplied; ignored.",
                              "requirement_ref": "ignored", "evidence_refs": []}],
            }
            packet_path = target / ".field/packet.json"
            packet_path.write_text(json.dumps(packet), encoding="utf-8")
            record, output = field_evaluate.evaluate(packet_path, target)
            self.assertTrue(output.is_file())
            self.assertEqual(record["approval_status"], "Not approved by evaluator")
            self.assertIn('"artifact": {"id"', (target / ".field/evaluator.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
