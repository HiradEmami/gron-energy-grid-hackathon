"""Publish the reviewed evidence dispositions alongside the generated datasets."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from congestion_evidence_ledger import CONGESTION_EVIDENCE_LEDGER
from html_demo_assets import AUDIT_LEDGER
from html_schema_and_solutions_assets import EXTRA_INNOVATION_AUDIT_ENTRIES


def build_fact_check_register() -> None:
    root = Path(__file__).resolve().parent.parent
    claims = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES + CONGESTION_EVIDENCE_LEDGER
    payload = {
        "reviewed_on": "2026-10-30",
        "scope": "76 compound ledger entries and selected consequential claims in models, figures, policies, market data and proposals; not certification of every sentence or atomic subclaim.",
        "method": "Primary-source review; planning-table reconciliation; independent Astra ultra critic, skeptic and judge; coordinator correction and propagation review.",
        "report": "docs/fact-check/FINAL_REPORT.md",
        "status_counts": dict(sorted(Counter(c['evidence_status'] for c in claims).items())),
        "claims": [dict(c, reviewed_on="2026-10-30") for c in claims],
        "unresolved": [
            "Historical postcode snapshots, joins and denominators have not been reproduced.",
            "Industrial MW inputs/process fractions lack row-level independent source calculations.",
            "Unsourced market shares and economic/queue trajectories are illustrative, not observed series.",
            "Proposal costs, benefits, timing and scores are assumptions, not validated outcomes or winning probabilities.",
            "Detailed event requirements and inaccessible source subclaims remain qualified in the review reports.",
        ],
    }
    (root / 'data' / 'fact_check_claims.json').write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n'
    )
    print(f"Published {len(claims)} evidence dispositions.")


if __name__ == '__main__':
    build_fact_check_register()
