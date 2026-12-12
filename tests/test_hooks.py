import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASH = shutil.which("bash")


@unittest.skipUnless(BASH, "bash is required to test shell hook scripts")
class CodexHooksReadOnlyTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def _run_guard(self, payload, extra_env=None):
        env = os.environ.copy()
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            [BASH, str(ROOT / "tools/codex-pretool-guard.sh")],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            env=env,
        )

    def test_pretool_blocks_env_and_allows_example_templates(self):
        for cmd in (
            "cat .env",
            "cat .env.local",
            "cat .env.production",
            "cat .env.example.local",
            "cat config/.env",
        ):
            with self.subTest(blocked=cmd):
                self.assertEqual(self._run_guard({"tool_input": {"command": cmd}}).returncode, 2)

        for cmd in (
            "cat .env.example",
            "cat .env.sample",
            "cat .env.template",
            "cat config/.env.example",
            "cat README.md",
        ):
            with self.subTest(allowed=cmd):
                self.assertEqual(self._run_guard({"tool_input": {"command": cmd}}).returncode, 0)

    def test_pretool_blocks_destructive_git(self):
        for cmd in ("git push origin main", "git reset --hard HEAD~1", "git clean -fd"):
            with self.subTest(cmd=cmd):
                res = self._run_guard({"tool_input": {"command": cmd}})
                self.assertEqual(res.returncode, 2)

    def test_pretool_blocks_deleting_test_assertions(self):
        res = self._run_guard({
            "tool_input": {
                "file_path": "tests/test_framework.py",
                "patch": "-    assert x == 1\n+    pass\n",
            }
        })
        self.assertEqual(res.returncode, 2)

    def test_stop_gate_blocks_twice_then_allows_to_prevent_loop(self):
        qdir = self.work / "quarantine"
        env = os.environ.copy()
        env["CODEX_VERIFY_CMD"] = "exit 1"
        env["CODEX_QUARANTINE_DIR"] = str(qdir)
        payload = json.dumps({"session_id": "unit-stop-test"})

        outputs = []
        for _ in range(3):
            res = subprocess.run(
                [BASH, str(ROOT / "tools/codex-stop-gate.sh")],
                input=payload,
                text=True,
                capture_output=True,
                env=env,
            )
            self.assertEqual(res.returncode, 0)
            outputs.append(res.stdout.strip())

        self.assertIn('"decision": "block"', outputs[0])
        self.assertIn('"decision": "block"', outputs[1])
        self.assertEqual(outputs[2], "")
