"""Regression coverage for math rendered into the reading-series PDFs."""

from html import unescape
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from build_reading_series import _format_inline, _latex_to_html  # noqa: E402
from markdown_katex_utils import katexify_md  # noqa: E402


def visible_text(markup: str) -> str:
    return unescape(re.sub(r"<[^>]+>", "", markup))


class PdfMathRenderingTests(unittest.TestCase):
    def test_degree_notation_renders_without_a_caret_or_double_superscript(self):
        cases = (
            (r"-10\,^\circ\text{C}", "-10\u2009°C"),
            (r"140\,^{\circ}\text{C}", "140\u2009°C"),
            (r"52.145^\circ\text{N}", "52.145°N"),
            (r"+5\,^ { \circ }\text{C}", "+5\u2009°C"),
        )
        for expression, expected in cases:
            with self.subTest(expression=expression):
                rendered = _latex_to_html(expression)
                self.assertEqual(visible_text(rendered), expected)
                self.assertNotIn("<sup>", rendered)
        self.assertEqual(_latex_to_html("K(t)^2"), "K(t)<sup>2</sup>")

    def test_temperature_conversion_survives_markdown_to_print_pipeline(self):
        for temperature in ("-10", "+5", "140", "156.2"):
            with self.subTest(temperature=temperature):
                markdown = katexify_md(f"Temperature: {temperature} °C")
                rendered = visible_text(_format_inline(markdown))
                self.assertEqual(rendered, f"Temperature: {temperature}\u2009°C")

    def test_implication_operator_renders_in_the_contractual_capacity_equation(self):
        expression = r"P \ge C_{\text{firm}} \implies \Delta C_{\text{available}} = 0\text{ MW}"
        self.assertEqual(
            visible_text(_latex_to_html(expression)),
            "P ≥ Cfirm ⇒ Δ Cavailable = 0 MW",
        )
        self.assertEqual(_latex_to_html(r"\implies"), _latex_to_html(r"\Rightarrow"))

    @unittest.skipUnless(shutil.which("pdftotext"), "Poppler pdftotext is needed to inspect compiled PDF text")
    def test_compiled_reading_series_preserves_degrees_and_implication(self):
        pdfs = sorted((ROOT / "docs" / "reading_series").glob("[0-9][0-9]_*.pdf"))
        self.assertEqual(len(pdfs), 7)
        for pdf in pdfs:
            with self.subTest(pdf=pdf.name):
                text = subprocess.run(
                    [shutil.which("pdftotext"), "-enc", "UTF-8", "-layout", str(pdf), "-"],
                    check=True, capture_output=True, encoding="utf-8", timeout=30,
                ).stdout
                self.assertNotRegex(text, r"\^\s*°", "A degree superscript leaked into print as a caret")
                self.assertNotIn(r"\implies", text, "An implication command leaked into print")
                if pdf.name.startswith(("01_", "04_")):
                    self.assertRegex(text, r"-10\s*°\s*C")
                if pdf.name.startswith("01_"):
                    self.assertRegex(text, r"⇒\s*Δ\s*C")
                if pdf.name.startswith("04_"):
                    self.assertRegex(text, r"140\s*°\s*C")


if __name__ == "__main__":
    unittest.main()
