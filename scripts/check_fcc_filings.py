#!/usr/bin/env python3
"""Check the public FCC Broadband Data Collection published-filings list for a newer vintage.

Reads https://broadbandmap.fcc.gov/nbm/map/api/published/filing and compares the newest
biannual filing_subtype (for example "June 30, 2026") with the vintage recorded in the
repository (RECORDED_VINTAGE, which must match fcc_vintage in data/*.csv).

Outputs (also written to the GitHub Actions step output file when set):
  newer=true|false
  latest_filing=<subtype>
  recorded_vintage=<subtype>

Exit codes: 0 = checked successfully, 2 = the FCC list could not be read or parsed
(no conclusion is drawn; newer is left false).
"""
import csv, datetime, json, os, pathlib, sys, urllib.request

URL = "https://broadbandmap.fcc.gov/nbm/map/api/published/filing"
RECORDED_VINTAGE = "June 30, 2026"
ROOT = pathlib.Path(__file__).resolve().parents[1]
UA = "Mozilla/5.0 (compatible; us-fiber-expansion-data filing check)"

def parse(subtype):
    return datetime.datetime.strptime(subtype.strip(), "%B %d, %Y").date()

def recorded_matches_data():
    want = parse(RECORDED_VINTAGE).isoformat()
    for name in ("us-fiber-expansion-2026.csv", "florida-fiber-expansion-2026.csv"):
        with (ROOT / "data" / name).open(newline="", encoding="utf-8") as fh:
            vals = {r["fcc_vintage"] for r in csv.DictReader(fh)}
        if vals != {want}:
            print(f"WARNING: {name} fcc_vintage {sorted(vals)} differs from recorded {want}")

def emit(**kv):
    out = os.environ.get("GITHUB_OUTPUT")
    for k, v in kv.items():
        print(f"{k}={v}")
        if out:
            with open(out, "a", encoding="utf-8") as fh:
                fh.write(f"{k}={v}\n")

def main():
    recorded_matches_data()
    src = sys.argv[sys.argv.index("--file") + 1] if "--file" in sys.argv else None
    try:
        if src:
            payload = json.loads(pathlib.Path(src).read_text(encoding="utf-8"))
        else:
            req = urllib.request.Request(URL, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        dates = []
        for item in payload.get("data", []):
            if item.get("filing_type") != "Biannual":
                continue
            try:
                dates.append((parse(item["filing_subtype"]), item["filing_subtype"]))
            except (KeyError, ValueError):
                continue
        if not dates:
            raise ValueError("no biannual filings found in response")
    except Exception as exc:  # network, HTTP, JSON, or shape errors
        print(f"FCC filings list unavailable or unreadable: {exc}")
        emit(newer="false", latest_filing="unknown", recorded_vintage=RECORDED_VINTAGE, status="unavailable")
        return 2
    latest_date, latest = max(dates)
    newer = latest_date > parse(RECORDED_VINTAGE)
    print("Published biannual filings: " + "; ".join(s for _, s in sorted(dates)))
    if newer:
        print(f"A newer FCC BDC filing is available: {latest} (repository records {RECORDED_VINTAGE}).")
    else:
        print(f"No newer FCC BDC filing. Latest published: {latest}; repository records {RECORDED_VINTAGE}.")
    emit(newer="true" if newer else "false", latest_filing=latest, recorded_vintage=RECORDED_VINTAGE, status="ok")
    return 0

if __name__ == "__main__":
    sys.exit(main())
