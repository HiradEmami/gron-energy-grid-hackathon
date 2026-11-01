# Fact-check evidence: Enexis investment plan 2026–2035

This folder holds what the fact check derived from Enexis Netbeheer's final investment plan 2026–2035:

- [`ip2026-reconciliation.json`](ip2026-reconciliation.json) reconciles the repository's station matrix row by row with the plan's tables (Bijlage 10.2, 10.3, 10.4 and 10.6). It records the source document's SHA-256 (`source_sha256`) and address (`source_url`).
- [`reconcile_ip2026.py`](reconcile_ip2026.py) is the script that produced it.

The plan itself is Enexis's document, so the repository and the published site cite it but do not redistribute it. Three local working copies are git-ignored and not published:

- `ip2026.pdf`: the plan, 256 pages.
- `ip2026.txt`: its layout extraction, which the script reads.
- `ip2026-p127.png`: printed page 127, which was inspected by eye.

## Recreate the local copies

1. Download the plan from the address in `source_url` and save it here as `ip2026.pdf`. Check that its SHA-256 equals `source_sha256` (`e7c9a5b44a3a86757c5b5106fb274ce1305a9668c100481e24afea21abc903b3`), for example with `sha256sum ip2026.pdf`.
2. Extract the text with Poppler: `pdftotext -layout ip2026.pdf ip2026.txt`.
3. Rerun the reconciliation from the repository root: `python -B docs/fact-check/evidence/reconcile_ip2026.py`.
4. Optionally, render printed page 127 to `ip2026-p127.png` with any PDF viewer.

With the PDF present, `tests/test_fact_check_evidence.py` also checks its hash. Without it, the test checks the station matrix against the reconciliation alone.
