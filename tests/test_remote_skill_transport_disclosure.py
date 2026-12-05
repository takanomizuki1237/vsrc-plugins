"""Prevent absolute local-only claims in the remote VSRC assistant skill."""
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/vsrc/SKILL.md"


class RemoteSkillTransportDisclosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SKILL.read_text(encoding="utf-8")
        cls.lower = cls.text.lower()

    def test_remote_mode_does_not_claim_zero_server_screen_transit(self):
        self.assertNotIn("never sends screen contents to the vsrc server", self.lower)
        self.assertIn("local stdio", self.lower)
        self.assertIn("remote", self.lower)
        self.assertIn("relay", self.lower)

    def test_remote_image_urls_are_disclosed_as_temporary(self):
        self.assertIn("single-use", self.lower)
        self.assertIn("url", self.lower)

    def test_existing_app_permission_and_confirmation_guidance_retained(self):
        self.assertIn("app_not_allowed", self.text)
        self.assertIn("screen_restricted_by_app_rules", self.text)
        self.assertIn("Ask the user in chat before any step", self.text)
        self.assertIn("Never type passwords", self.text)


if __name__ == "__main__":
    unittest.main()
