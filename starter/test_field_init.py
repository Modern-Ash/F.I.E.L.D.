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
