"""Portable VSRC MCP launcher must never exec its own executable inode."""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

LAUNCHER = Path(__file__).resolve().parents[1] / "bin" / "vsrc-mcp"

class LauncherSelfLoopTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.installed = self.home / ".local" / "bin" / "vsrc-mcp"
        self.installed.parent.mkdir(parents=True)

    def run_launcher(self, override="", args=()):
        env = dict(os.environ, HOME=str(self.home), VSRC_MCP=str(override))
        try:
            return subprocess.run(
                [str(LAUNCHER), *args], env=env, text=True,
                capture_output=True, timeout=0.7, check=False
            )
        except subprocess.TimeoutExpired:
            self.fail("launcher infinitely re-executed itself instead of skipping a self-reference")

    def test_self_override_falls_back_to_distinct_installed_executable(self):
        self.installed.write_text('#!/bin/sh\nprintf "FALLBACK:%s\\n" "$1"\nexit 19\n', encoding="utf-8")
        self.installed.chmod(0o755)
        result = self.run_launcher(LAUNCHER, ["--version"])
        self.assertEqual((19, "FALLBACK:--version\n"), (result.returncode, result.stdout))

    def test_symlink_override_to_launcher_uses_distinct_fallback(self):
        self.installed.write_text('#!/bin/sh\nprintf "FALLBACK:%s\\n" "$1"\nexit 19\n', encoding="utf-8")
        self.installed.chmod(0o755)
        self_override = self.home / "self-reference"
        self_override.symlink_to(LAUNCHER)
        result = self.run_launcher(self_override, ["--ping"])
        self.assertEqual((19, "FALLBACK:--ping\n"), (result.returncode, result.stdout))

    def test_valid_override_runs_with_original_args(self):
        self.installed.write_text('#!/bin/sh\nprintf "FALLBACK:%s\\n" "$1"\nexit 19\n', encoding="utf-8")
        self.installed.chmod(0o755)
        result = self.run_launcher(self.installed, ["--hello"])
        self.assertEqual((19, "FALLBACK:--hello\n"), (result.returncode, result.stdout))

if __name__ == "__main__":
    unittest.main()
