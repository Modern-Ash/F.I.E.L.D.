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


if __name__ == "__main__":
    unittest.main()
