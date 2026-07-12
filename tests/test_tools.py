import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ToolTests(unittest.TestCase):
    def test_scanner_reports_design_signals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text('{"dependencies":{"tailwindcss":"4"}}')
            (root / "theme.css").write_text('@theme { --color-accent: #123456; }')
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/scan_design_context.py"), str(root)],
                check=True, capture_output=True, text=True,
            )
            report = json.loads(result.stdout)
            self.assertIn("tailwind", report["technology_and_contract_evidence"])
            self.assertIn("theme.css", report["design_and_build_signals"])

    def test_validator_accepts_complete_portable_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "DESIGN.md").write_text("# Product Design System\n")
            (root / "design-tokens.json").write_text(
                json.dumps({"color": {"accent": {"$value": "#123456", "$type": "color"}}})
            )
            (root / "variables.css").write_text(":root { --color-accent: #123456; }\n")
            (root / "tailwind-v4.css").write_text("@theme { --color-accent: #123456; }\n")
            (root / "demo.html").write_text("<!doctype html><title>Demo</title>\n")
            (root / "design-system.html").write_text(
                '<!doctype html><a href="demo.html">Demo</a>'
                '<button data-copy="#123456">Copy</button>'
                '<button class="download">Download</button>'
                '<style>button:focus-visible{outline:2px solid}</style>\n'
            )
            for variant in ("compact", "extended"):
                target = root / variant
                target.mkdir()
                (target / "DESIGN.md").write_text(f"# {variant}\n")
                (target / "design-tokens.json").write_text(
                    json.dumps({"color": {"accent": {"$value": "#123456", "$type": "color"}}})
                )
                (target / "variables.css").write_text(":root { --color-accent: #123456; }\n")
            result = subprocess.run(
                [
                    sys.executable, str(ROOT / "scripts/validate_delivery.py"), str(root),
                    "--require-tailwind", "--require-demo", "--require-compact-extended",
                ],
                check=False, capture_output=True, text=True,
            )
            report = json.loads(result.stdout)
            self.assertEqual(0, result.returncode, result.stdout)
            self.assertEqual("PASS", report["status"])
            self.assertEqual([], report["warnings"])


if __name__ == "__main__":
    unittest.main()
