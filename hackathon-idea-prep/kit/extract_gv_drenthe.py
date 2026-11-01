"""Extract Drenthe's rows from the GV electricity dataset and summarise them for the hackathon kit.

The source file (GV_ELK_GEMEENTE.csv, about 634 MB) is sorted by municipality, so this script
locates each Drenthe municipality with a binary search over HTTP range requests and downloads only
those byte ranges (about 22 MB). It writes the raw slice to --raw-dir and a compact summary next
to this script. Standard library only.

Source: Energiegebiedsprofielen Grootverbruik (GV), Partners in Energie open data portal, managed
by EDSN for the regional grid operators. Attribution required by the portal's terms of use:
"gezamenlijke netbeheerders, 2026 — de gezamenlijke regionale netbeheerders behouden hun
intellectuele eigendomsrechten (zoals het databankenrecht)".

Usage, from the repository root (keep the raw slice outside the repository):
    python -B hackathon-idea-prep/kit/extract_gv_drenthe.py --raw-dir <folder>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

FILE_ENDPOINT = "https://data.partnersinenergie.nl/data-portal/api/file/ebb2cc51-b736-48e9-8a39-0db417da4052/link"
DRENTHE = ("Aa en Hunze", "Assen", "Borger-Odoorn", "Coevorden", "De Wolden", "Emmen", "Hoogeveen",
           "Meppel", "Midden-Drenthe", "Noordenveld", "Tynaarlo", "Westerveld")
HEADERS = {"User-Agent": "powerup-drenthe-kit/1.0 (open-data extract)"}
PROBE = 1024              # bytes read per probe: always holds at least one complete line
SAMPLES = 160             # evenly spaced probes used to check the sort order
WINTER, SUMMER = {12, 1, 2}, {6, 7, 8}
END = "￿"            # sorts after every municipality name


def signed_url() -> str:
    with urllib.request.urlopen(urllib.request.Request(FILE_ENDPOINT, headers=HEADERS), timeout=30) as resp:
        return json.load(resp)["url"]


def fetch(url: str, start: int, end: int) -> bytes:
    """Return bytes [start, end) of the remote file."""
    req = urllib.request.Request(url, headers={**HEADERS, "Range": f"bytes={start}-{end - 1}"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        if resp.status != 206:
            raise RuntimeError(f"expected 206 Partial Content, got {resp.status}")
        return resp.read()


def remote_size(url: str) -> int:
    req = urllib.request.Request(url, headers={**HEADERS, "Range": "bytes=0-0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return int(resp.headers["Content-Range"].rsplit("/", 1)[1])


def name_after(url: str, offset: int, size: int) -> str:
    """Municipality on the first complete line that starts after `offset` (skips the header at 0)."""
    chunk = fetch(url, offset, min(offset + PROBE, size))
    first = chunk.find(b"\n")
    second = chunk.find(b"\n", first + 1)
    if first < 0 or second < 0:
        return END
    return chunk[first + 1:second].split(b";")[1].decode("utf-8")


def boundary(url: str, size: int, samples: list[tuple[int, str]], target: str, inclusive: bool) -> int:
    """Byte offset of the first line whose municipality is >= target (or > target if inclusive)."""
    def before(name: str) -> bool:
        return name <= target if inclusive else name < target

    # Start from the sorted samples so each search covers one sample interval, not the whole file.
    lo = max([off for off, name in samples if before(name)], default=0)
    hi = min([off for off, name in samples if not before(name)], default=size)
    while hi - lo > PROBE:
        mid = (lo + hi) // 2
        if before(name_after(url, mid, size)):
            lo = mid
        else:
            hi = mid
    window = fetch(url, lo, min(hi + PROBE, size))
    pos = window.find(b"\n") + 1          # first line start inside the window
    while 0 < pos < len(window):
        nxt = window.find(b"\n", pos)
        if nxt < 0:
            break
        if not before(window[pos:nxt].split(b";")[1].decode("utf-8")):
            return lo + pos
        pos = nxt + 1
    return lo + pos


def sorted_samples(url: str, size: int) -> list[tuple[int, str]]:
    """Evenly spaced (offset, municipality) probes; aborts unless the names are in code-point order."""
    samples = [(off, name_after(url, off, size)) for off in (i * (size - PROBE) // SAMPLES for i in range(SAMPLES))]
    if any(a[1] > b[1] for a, b in zip(samples, samples[1:])):
        raise SystemExit("The file is not sorted by municipality in code-point order; aborting.")
    return samples


def summarise(name: str, rows: list[list[str]], columns: list[str]) -> dict:
    profiles = {k: [[] for _ in range(96)] for k in ("winter_weekday", "winter_weekend", "summer_weekday", "summer_weekend")}
    per_day, monthly_peak, flags = Counter(), {}, Counter()
    total_in = total_out = 0.0
    peak = (-1.0, "")
    peak_out = (-1.0, "")
    by_day = defaultdict(lambda: [None] * 96)
    for r in rows:
        ts = datetime.strptime(r[0][:19], "%Y-%m-%d %H:%M:%S")
        afname, invoeding = float(r[2] or 0), float(r[3] or 0)
        p, q = afname * 4, invoeding * 4      # kWh per quarter hour -> average kW
        total_in += afname
        total_out += invoeding
        day = ts.date().isoformat()
        per_day[day] += 1
        idx = ts.hour * 4 + ts.minute // 15
        by_day[day][idx] = p
        month = ts.strftime("%Y-%m")
        monthly_peak[month] = max(monthly_peak.get(month, 0.0), p)
        if p > peak[0]:
            peak = (p, r[0][:16])
        if q > peak_out[0]:
            peak_out = (q, r[0][:16])
        season = "winter" if ts.month in WINTER else "summer" if ts.month in SUMMER else None
        if season:
            profiles[f"{season}_{'weekend' if ts.weekday() >= 5 else 'weekday'}"][idx].append(p)
        for col in range(4, min(len(r), len(columns))):
            if r[col].strip() not in ("1", "1.0"):
                flags[f"{columns[col]} != 1"] += 1
    peak_day = peak[1][:10]
    return {
        "name": name,
        "rows": len(rows),
        "first": rows[0][0][:16],
        "last": rows[-1][0][:16],
        "days_with_other_than_96_rows": {d: n for d, n in sorted(per_day.items()) if n != 96},
        "consumption_mwh": round(total_in / 1000, 1),
        "feed_in_mwh": round(total_out / 1000, 1),
        "peak_consumption_kw": round(peak[0], 1),
        "peak_consumption_at": peak[1],
        "peak_feed_in_kw": round(peak_out[0], 1),
        "peak_feed_in_at": peak_out[1],
        "monthly_peak_consumption_kw": {m: round(v, 1) for m, v in sorted(monthly_peak.items())},
        "profiles_kw": {k: [round(sum(v) / len(v), 1) if v else None for v in vals] for k, vals in profiles.items()},
        "peak_day": {"date": peak_day, "kw": [None if v is None else round(v, 1) for v in by_day[peak_day]]},
        "flag_counts": dict(flags),
    }


def compact_json(obj: dict) -> str:
    text = json.dumps(obj, ensure_ascii=False, indent=1)
    # Put each list of numbers on one line so the 96-value profiles stay readable.
    return re.sub(r"\[\s+((?:-?[\d.]+|null)(?:,\s+(?:-?[\d.]+|null))*)\s+\]",
                  lambda m: "[" + ", ".join(x.strip() for x in m.group(1).split(",")) + "]", text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--raw-dir", required=True, type=Path, help="Folder for the raw CSV slice (outside the repository)")
    parser.add_argument("--summary", type=Path, default=Path(__file__).with_name("gv_drenthe_summary.json"))
    args = parser.parse_args()

    url = signed_url()
    size = remote_size(url)
    samples = sorted_samples(url, size)
    header = fetch(url, 0, PROBE).split(b"\n", 1)[0].rstrip(b"\r")
    columns = header.decode("utf-8").split(";")
    args.raw_dir.mkdir(parents=True, exist_ok=True)
    raw_path = args.raw_dir / "GV_ELK_GEMEENTE_drenthe.csv"
    summaries, missing, downloaded = [], [], 0
    with raw_path.open("wb") as raw:
        raw.write(header + b"\n")
        for name in DRENTHE:
            start = boundary(url, size, samples, name, inclusive=False)
            end = boundary(url, size, samples, name, inclusive=True)
            if end <= start:
                missing.append(name)
                print(f"{name}: not in the file (excluded or spelled differently)")
                continue
            block = fetch(url, start, end)
            downloaded += len(block)
            raw.write(block)
            rows = [line.split(";") for line in block.decode("utf-8").splitlines() if line]
            if {r[1] for r in rows} != {name}:
                raise SystemExit(f"{name}: range contains other municipalities; aborting.")
            summaries.append(summarise(name, rows, columns))
            print(f"{name}: {len(rows)} rows, {len(block) / 1e6:.1f} MB")

    summary = {
        "source": {
            "dataset": "Energiegebiedsprofielen Grootverbruik (GV), electricity, per municipality",
            "file": "GV_ELK_GEMEENTE.csv",
            "portal": "Partners in Energie open data portal, managed by EDSN for the regional grid operators",
            "published": "2026-06-01",
            "last_updated": "2026-10-15",
            "attribution": "gezamenlijke netbeheerders, 2026 — de gezamenlijke regionale netbeheerders behouden hun intellectuele eigendomsrechten (zoals het databankenrecht)",
            "publisher_limits": "Indicative first insight per municipality; not a basis for individual or operational decisions. Only telemetry-metered large-consumer connections; some connection types and privacy- or security-sensitive areas excluded.",
        },
        "method": {
            "extracted_on": datetime.now().date().isoformat(),
            "bytes_downloaded": downloaded,
            "units": "kW = quarter-hour kWh x 4 (average power in that quarter hour)",
            "profiles": "Mean kW per quarter hour; winter = Dec-Feb, summer = Jun-Aug; weekend = Saturday and Sunday; public holidays not removed",
            "timestamps": "As published (Datumtijd); time zone not stated by the publisher. See days_with_other_than_96_rows for clock-change days.",
            "flag_counts": "Rows where a flag column is not 1, keyed by the published column name; the flag meanings are not documented by the publisher.",
        },
        "municipalities": summaries,
        "missing": missing,
    }
    args.summary.write_text(compact_json(summary) + "\n", encoding="utf-8", newline="\n")
    print(f"Downloaded {downloaded / 1e6:.1f} MB; raw slice: {raw_path.name}; summary: {args.summary.name}")


if __name__ == "__main__":
    sys.exit(main())
