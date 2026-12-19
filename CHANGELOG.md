# Changelog

All notable changes to this dataset repository are recorded here.

## 2026-12-19 - Initial release (version 2026.12.0)

First public archive of the Ascent Vision LLC fiber expansion datasets.

### Datasets

| File | Data rows | Contents | SHA-256 |
| --- | --- | --- | --- |
| `data/us-fiber-expansion-2026.csv` | 52 | National row plus the 50 states and the District of Columbia | `8c40404f57f1e4ba36ce0119dc8d0bcdf4be4b0731e16dfc415bef271e69fa86` |
| `data/florida-fiber-expansion-2026.csv` | 68 | Florida state row plus 67 counties | `b0ce6fcc2241c3e8123dff11e2c0cdf9231c5730dfe98c61adc1cca0104eef4f` |

- CSV files are byte-for-byte copies of the canonical files published on ascentvision.org.
- JSON copies (`data/us-fiber-expansion-2026.json`, `data/florida-fiber-expansion-2026.json`) carry the same records plus license, source, retrieval date, row count, and source SHA-256 metadata.

### Sources and vintages

- FCC Broadband Data Collection, Fixed Broadband Summary by Geography, availability as of June 30, 2026 (file `bdc_us_fixed_broadband_summary_by_geography_J26_08dec2026.zip`, published December 8, 2026).
- Prior vintage for comparison in the state dataset: availability as of December 31, 2025 (file `bdc_us_fixed_broadband_summary_by_geography_D25_01dec2026.zip`, published December 1, 2026).
- NTIA BEAD state allocations announced June 26, 2023.
- FloridaCommerce BEAD provisional award tracker (data last edited March 17, 2026).
- Files retrieved from ascentvision.org on December 19, 2026.

### Repository

- License: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Added `datapackage.json`, `CITATION.cff`, `LICENSE`, and `README.md`.
- Added `scripts/guardrail_check.py` with the CI workflow `ci-guardrails.yml`.
- Added `scripts/check_fcc_filings.py` with the twice-monthly workflow `fcc-filing-watcher.yml`, which opens an issue when the FCC publishes a filing newer than June 30, 2026.
