"""Self-check: every runtime produces a workspace whose links resolve and whose native files exist."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import field_init  # noqa: E402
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
