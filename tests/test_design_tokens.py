import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CSS_PATH = ROOT / "samstag" / "static" / "css" / "style.css"
DESIGN_PATH = ROOT / "DESIGN.md"

APPROVED_COLORS = {
    "ground": "#f6f4ef",
    "paper": "#ffffff",
    "ink": "#151515",
    "muted": "#5b5a57",
    "dot": "#c4c0b7",
    "line": "#dedad1",
    "accent": "#243bdb",
    "yellow": "#ffe500",
    "concert": "#a3004f",
    "cinema": "#244bc0",
    "expos": "#176449",
    "other": "#f5a54b",
    "media-dark": "#2b2a2e",
    "ink-soft": "#333333",
}


class DesignTokenContractTests(unittest.TestCase):
    def test_css_and_design_document_share_the_approved_palette(self):
        css = CSS_PATH.read_text(encoding="utf-8")
        design = DESIGN_PATH.read_text(encoding="utf-8")

        for name, value in APPROVED_COLORS.items():
            self.assertRegex(css, rf"--{re.escape(name)}:\s*{value};")
            self.assertIn(f'{name}: "{value}"', design)

    def test_rubric_rules_use_named_tokens(self):
        css = CSS_PATH.read_text(encoding="utf-8")

        expected_backgrounds = {
            "t1": "concert",
            "t2": "ink",
            "t3": "yellow",
            "t4": "cinema",
            "t5": "expos",
            "t6": "other",
        }
        for class_name, token in expected_backgrounds.items():
            self.assertRegex(
                css,
                rf"\.{class_name},[^{{]+\{{\s*background:\s*var\(--{token}\);",
            )

        self.assertNotIn("--fluo", css)
        self.assertNotIn("--rose-pale", css)
        self.assertNotIn("--rose-ink", css)


if __name__ == "__main__":
    unittest.main()
