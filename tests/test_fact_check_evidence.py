"""Prevent corrected evidence scopes and planning-table selections from regressing."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from congestion_evidence_ledger import CONGESTION_EVIDENCE_LEDGER
from html_demo_assets import AUDIT_LEDGER
from html_schema_and_solutions_assets import EXTRA_INNOVATION_AUDIT_ENTRIES
from html_i18n_ledger_assets import AUDIT_NL
from visual_problem_and_market_figures import build_fig16_heq_regimes_and_lorenz


class EvidenceRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.claims = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES + CONGESTION_EVIDENCE_LEDGER
        with (ROOT / "data/enexis_hs_ms_stations_ip2026_matrix.csv").open(encoding="utf-8", newline="") as source:
            cls.stations = list(csv.DictReader(source))

    def test_all_original_ledger_groups_have_exported_dispositions(self):
        original = json.loads((ROOT / "docs/fact-check/claims-before.json").read_text(encoding="utf-8"))
        published = json.loads((ROOT / "data/fact_check_claims.json").read_text(encoding="utf-8"))
        ids = [c["id"] for c in self.claims]
        self.assertEqual(len(ids), 76)
        self.assertEqual(len(set(ids)), 76)
        self.assertEqual(set(ids), {c["id"] for c in original["claims"]})
        self.assertEqual(published["claims"], [dict(c, reviewed_on="2026-10-30") for c in self.claims])
        self.assertEqual(sum(published["status_counts"].values()), 76)
        for claim in self.claims:
            with self.subTest(claim=claim["id"]):
                self.assertTrue(claim["evidence_status"])
                self.assertGreater(len(claim["evidence_note"]), 30)
                self.assertNotIn("HTTP 200", claim.get("validity", ""))
        self.assertEqual(set(AUDIT_NL), {c["id"] for c in AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES})
        for translated in AUDIT_NL.values():
            self.assertNotRegex(translated["validity"], r"(?i)verified.*HTTP|geverifieerd.*HTTP")

    def test_local_planning_fields_match_archived_primary_table_extraction(self):
        evidence_dir = ROOT / "docs/fact-check/evidence"
        source = json.loads((evidence_dir / "ip2026-reconciliation.json").read_text(encoding="utf-8"))
        pdf = evidence_dir / "ip2026.pdf"
        if pdf.exists():  # A local, git-ignored copy (evidence/README.md); without it the reconciliation is checked alone.
            self.assertEqual(hashlib.sha256(pdf.read_bytes()).hexdigest(), source["source_sha256"])
        compared = 0
        inherited = []
        for row in self.stations:
            for direction in ("afname", "opwek"):
                ident = row["bottleneck_id_" + direction]
                values = source["capacity"][ident]["scenario_values_GB_KM_EV"]
                self.assertEqual(row["first_year_km_" + direction].rstrip("."), values[1].rstrip("."))
                for prefix, index in (("deficit_1st_yr_km_", 4), ("deficit_2035_km_", 7)):
                    expected = 0.0 if values[index].startswith("n.v.t") else float(values[index].replace(",", "."))
                    self.assertEqual(float(row[prefix + direction + "_mw"]), expected, ident)
                compared += 3
                for year in ("2026", "2030", "2035"):
                    self.assertEqual(int(row["flex_need_" + year + "_" + direction + "_mwh"]), source["flex"][ident][year], ident)
                    compared += 1
                if ident not in source["scarcity"]:
                    inherited.append(ident)
                    continue
                for operator in ("enexis", "tennet"):
                    self.assertEqual(row[operator + "_scarcity_" + direction], source["scarcity"][ident][operator], ident)
                    compared += 1
        self.assertEqual(compared, 1900)
        self.assertEqual(sorted(inherited), ["VVL20-a", "VVL20-o"])

    def test_equivalent_hour_bands_exclude_future_years_and_zero_inputs(self):
        def row(year, mw, mwh):
            return {"first_year_km_afname": year, "deficit_1st_yr_km_afname_mw": str(mw),
                    "flex_need_2026_afname_mwh": str(mwh), "flex_need_2026_opwek_mwh": "0",
                    "flex_need_2035_afname_mwh": "0", "flex_need_2035_opwek_mwh": "0"}
        rows = [row("2026", 1, 10), row("2026", 1, 200), row("2026", 1, 600),
                row("2030", 1, 10000), row("2026", 0, 10000), row("2026", 1, 0)]
        svg = build_fig16_heq_regimes_and_lorenz(rows)
        self.assertEqual(re.findall(r"(\d+) stations •", svg), ["1", "1", "1"])
        self.assertEqual(re.findall(r"(\d+) stations •", build_fig16_heq_regimes_and_lorenz(self.stations)), ["18", "36", "12"])

    def test_standalone_exports_preserve_illustrative_scope(self):
        source = (ROOT / "pages/congestion_scale_dashboard.html").read_text(encoding="utf-8")
        export_body = source.split("function generateScaleExport(", 1)[1].split("function applyScaleImportedScenario(", 1)[0]
        self.assertIn("evidence_status: 'illustrative'", export_body)
        self.assertIn("not measured losses or a calibrated forecast", export_body)
        self.assertIn("c.evidence_note", export_body)
        self.assertNotIn("claims.slice(0, 12)", export_body)


if __name__ == "__main__":
    unittest.main()
