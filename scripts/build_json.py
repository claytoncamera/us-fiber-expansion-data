#!/usr/bin/env python3
"""Regenerate the JSON copies in data/ from the byte-for-byte CSV copies.

Usage: python3 scripts/build_json.py [--retrieved YYYY-MM-DD]
Values are kept as the exact strings published in the CSV; empty cells become null.
"""
import csv, hashlib, json, sys, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RETRIEVED = "2026-12-19"
if "--retrieved" in sys.argv:
    RETRIEVED = sys.argv[sys.argv.index("--retrieved") + 1]

DATASETS = [
    {
        "csv": "us-fiber-expansion-2026.csv",
        "title": "U.S. Fiber Availability by State, June 2026, with BEAD Allocations",
        "canonical_page": "https://ascentvision.org/research/us-fiber-expansion-2026/",
        "scope": "National row (United States, including territories) plus the 50 states and the District of Columbia",
    },
    {
        "csv": "florida-fiber-expansion-2026.csv",
        "title": "Florida Fiber Availability by County, June 2026, with BEAD Fiber Locations",
        "canonical_page": "https://ascentvision.org/research/florida-fiber-expansion-2026/",
        "scope": "Florida state row plus Florida's 67 counties",
    },
]

for ds in DATASETS:
    p = DATA / ds["csv"]
    raw = p.read_bytes()
    with p.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        cols = reader.fieldnames
        records = [{k: (v if v != "" else None) for k, v in r.items()} for r in reader]
    out = {
        "title": ds["title"],
        "publisher": "Ascent Vision LLC",
        "license": "CC BY 4.0",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "attribution": "Data compiled by Ascent Vision LLC from FCC Broadband Data Collection and NTIA BEAD sources. Reuse under CC BY 4.0 with credit to Ascent Vision LLC.",
        "canonical_page": ds["canonical_page"],
        "canonical_csv": ds["canonical_page"] + ds["csv"],
        "repository": "https://github.com/claytoncamera/us-fiber-expansion-data",
        "scope": ds["scope"],
        "fcc_bdc_vintage": "2026-06-30",
        "retrieved": RETRIEVED,
        "source_csv": "data/" + ds["csv"],
        "source_csv_sha256": hashlib.sha256(raw).hexdigest(),
        "columns": cols,
        "row_count": len(records),
        "records": records,
    }
    dest = DATA / (p.stem + ".json")
    dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {dest.relative_to(ROOT)} rows={len(records)} sha256={out['source_csv_sha256']}")
