"""Regression checks for the portable VSRC plugin manifests."""
import json
import tempfile
import unittest
from pathlib import Path

from tools.check_manifest_parity import validate_manifests


class ManifestParityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        files = {
            "plugin.json": {"name": "vsrc", "version": "1.1.2"},
            ".claude-plugin/plugin.json": {"name": "vsrc", "version": "1.1.2"},
            ".claude-plugin/marketplace.json": {
                "name": "vsrc", "plugins": [{"name": "vsrc", "version": "1.1.2"}],
                "metadata": {"version": "1.1.2"},
            },
            "gemini-extension.json": {
                "name": "vsrc", "version": "1.1.2",
                "mcpServers": {"vsrc": {"command": "vsrc-mcp"}},
            },
            "mcp.json": {"mcpServers": {"vsrc": {"command": "vsrc-mcp", "type": "stdio"}}},
            ".mcp.json": {"mcpServers": {"vsrc": {"command": "vsrc-mcp"}}},
            "opencode/opencode.json": {
                "mcp": {"vsrc": {"command": ["vsrc-mcp"], "type": "local", "enabled": True}},
            },
        }
        for name, payload in files.items():
            self._write(name, payload)

    def _write(self, name, payload):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload), encoding="utf-8")

    def test_consistent_cross_client_manifests_pass(self):
        self.assertEqual([], validate_manifests(self.root))

    def test_claude_marketplace_version_drift_is_rejected(self):
        p = self.root / ".claude-plugin/marketplace.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["plugins"][0]["version"] = "1.1.1"
        self._write(".claude-plugin/marketplace.json", data)
        self.assertTrue(any("marketplace.json" in e and "version" in e for e in validate_manifests(self.root)))

    def test_windows_unportable_launcher_is_rejected(self):
        for name in ["mcp.json", ".mcp.json", "gemini-extension.json"]:
            p = self.root / name
            data = json.loads(p.read_text(encoding="utf-8"))
            data["mcpServers"]["vsrc"]["command"] = "./bin/vsrc-mcp"
            self._write(name, data)
        errors = validate_manifests(self.root)
        self.assertEqual(3, len([e for e in errors if "portable" in e]))

    def test_malformed_manifest_is_rejected_instead_of_ignored(self):
        (self.root / "plugin.json").write_text("{broken", encoding="utf-8")
        self.assertTrue(any("plugin.json" in e and "JSON" in e for e in validate_manifests(self.root)))

    def test_missing_manifest_is_rejected_instead_of_ignored(self):
        (self.root / "mcp.json").unlink()
        self.assertTrue(any("mcp.json" in e and "missing" in e for e in validate_manifests(self.root)))

    def test_real_repository_manifests_are_consistent(self):
        root = Path(__file__).resolve().parents[1]
        if not (root / "plugin.json").exists():
            self.skipTest("requires GitHub checkout with the real manifests")
        self.assertEqual([], validate_manifests(root))


if __name__ == "__main__":
    unittest.main()
