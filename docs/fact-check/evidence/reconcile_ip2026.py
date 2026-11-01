"""Reconcile Enexis IP2026 tables with the local matrix; run with Python -B.

Input text: pdftotext -layout ip2026.pdf ip2026.txt, in this directory.
Both are local, git-ignored copies of the Enexis document; README.md says how to recreate them.
The source has extra investment-only duplicate rows; the first numeric row is
the bottleneck assessment. Source n.v.t. is retained and normalized to zero
only for comparison with the existing CSV representation.
"""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
pages = (HERE / "ip2026.txt").read_text(encoding="utf-8").split("\f")
local = list(csv.DictReader((ROOT / "data/enexis_hs_ms_stations_ip2026_matrix.csv").open(encoding="utf-8")))
numeric = r"(?:n[.]v[.]t[.]?|20[0-9]{2}|0|[0-9]+,[0-9]+)"
pat = re.compile(r"^\s*(\S+-[ao])\s+.*?\s+(" + numeric + r"(?:\s+" + numeric + r"){8})(?=\s|$)")
capacity, flex, scarcity, duplicates, source_typos = {}, {}, {}, [], []
for i in range(85, 110):
    for line in pages[i].splitlines():
        m = pat.search(line)
        if m:
            item = {"page": i + 1, "scenario_values_GB_KM_EV": m[2].split(), "source_line": line.strip()}
            if m[1] in capacity:
                duplicates.append({"id": m[1], **item})
            else:
                capacity[m[1]] = item
for i in range(133, 140):
    for line in pages[i].splitlines():
        m = re.match(r"^\s*(\S+-[ao])\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$", line)
        if m:
            flex[m[1]] = {"page": i + 1, "2026": int(m[2].replace(".", "")), "2030": int(m[3].replace(".", "")), "2035": int(m[4].replace(".", ""))}
phase = r"[Ff]ase\s+\d+a?(?:\s+(?:met|zonder)\s+CM)?"
for i in range(124, 132):
    for line in pages[i].splitlines():
        m = re.match(r"^\s*(\S+-[ao])\s+.*?\s+(Afname|Opwek)\s+(" + phase + r")\s+(" + phase + r")", line)
        if m:
            ident = m[1][:-1] + ("a" if m[2] == "Afname" else "o")
            if ident != m[1]:
                source_typos.append({"page": i + 1, "printed_id": m[1], "printed_type": m[2], "normalized_id": ident})
            scarcity[ident] = {"page": i + 1, "enexis": m[3].capitalize().replace("cm", "CM"), "tennet": m[4].capitalize().replace("cm", "CM")}

def number(x):
    return 0.0 if x.startswith("n.v.t") else float(x.replace(",", "."))

diffs, missing, comparisons = [], [], Counter()
for row in local:
    for direction in ("afname", "opwek"):
        ident = row["bottleneck_id_" + direction]
        if ident in capacity:
            v = capacity[ident]["scenario_values_GB_KM_EV"]
            for key, value in [("first_year_km_", v[1].rstrip(".")), ("deficit_1st_yr_km_", number(v[4])), ("deficit_2035_km_", number(v[7]))]:
                field = key + direction + ("_mw" if key.startswith("deficit") else "")
                actual = float(row[field]) if key.startswith("deficit") else row[field].rstrip(".")
                comparisons["capacity"] += 1
                if actual != value:
                    diffs.append({"id": ident, "field": field, "source": value, "local": actual, "page": capacity[ident]["page"]})
        else:
            missing.append({"table": "10.2", "id": ident})
        if ident in flex:
            for year in ("2026", "2030", "2035"):
                field = "flex_need_" + year + "_" + direction + "_mwh"
                comparisons["flex"] += 1
                if int(row[field]) != flex[ident][year]:
                    diffs.append({"id": ident, "field": field, "source": flex[ident][year], "local": row[field], "page": flex[ident]["page"]})
        else:
            missing.append({"table": "10.6", "id": ident})
        if ident in scarcity:
            for operator in ("enexis", "tennet"):
                field = operator + "_scarcity_" + direction
                comparisons["scarcity"] += 1
                if row[field] != scarcity[ident][operator]:
                    diffs.append({"id": ident, "field": field, "source": scarcity[ident][operator], "local": row[field], "page": scarcity[ident]["page"]})
        else:
            missing.append({"table": "10.4", "id": ident})

totals = {}
for d, suffix in (("afname", "-a"), ("opwek", "-o")):
    rows = [v["scenario_values_GB_KM_EV"] for k, v in capacity.items() if k.endswith(suffix)]
    totals[d] = {
        "all_first_year_mw": round(sum(number(v[4]) for v in rows), 1),
        "first_year_2026_mw": round(sum(number(v[4]) for v in rows if v[1] == "2026"), 1),
        "2035_mw": round(sum(number(v[7]) for v in rows), 1),
        **{"flex_" + y + "_mwh": sum(v[y] for k, v in flex.items() if k.endswith(suffix)) for y in ("2026", "2030", "2035")},
        "enexis_source_phases": dict(Counter(v["enexis"] for k, v in scarcity.items() if k.endswith(suffix))),
        "tennet_source_phases": dict(Counter(v["tennet"] for k, v in scarcity.items() if k.endswith(suffix))),
    }
result = {
    "source_url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
    "source_sha256": hashlib.sha256((HERE / "ip2026.pdf").read_bytes()).hexdigest(),
    "retrieved_date": "2026-10-30",
    "page_numbering": "Printed PDF page numbers, one-based; 256 PDF pages",
    "local_records": len(local),
    "source_capacity_direction_records": len(capacity),
    "source_flex_direction_records": len(flex),
    "source_scarcity_direction_records": len(scarcity),
    "comparisons": dict(comparisons),
    "mismatches": diffs,
    "missing_source_ids": missing,
    "source_totals": totals,
    "source_id_typos_normalized_by_printed_type_column": source_typos,
    "investment_only_duplicate_rows": duplicates,
    "capacity": capacity,
    "flex": flex,
    "scarcity": scarcity,
}
(HERE / "ip2026-reconciliation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({k: v for k, v in result.items() if k not in ("capacity", "flex", "scarcity", "investment_only_duplicate_rows")}, ensure_ascii=False, indent=2))
