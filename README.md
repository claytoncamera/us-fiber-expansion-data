# U.S. Fiber Broadband Expansion & State Coverage Datasets

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25432129.svg)](https://doi.org/10.5281/zenodo.25432129)

Open data compiled by **Ascent Vision LLC** (Tallahassee, FL) from public FCC Broadband Data Collection (BDC) filings and NTIA Broadband Equity, Access, and Deployment (BEAD) program data.

Canonical research pages:

- U.S. fiber availability by state, June 2026: <https://ascentvision.org/research/us-fiber-expansion-2026/>
- Florida fiber availability by county, June 2026: <https://ascentvision.org/research/florida-fiber-expansion-2026/>
- North Carolina fiber availability by county: <https://ascentvision.org/research/us-fiber-expansion-2026/#north-carolina-counties>

Also mirrored on:

- Hugging Face: <https://huggingface.co/datasets/ascentvision/us-fiber-expansion-data>
- Kaggle: <https://www.kaggle.com/datasets/claytoncamera/us-fiber-expansion-data>

## Datasets

| File | Data rows | Scope |
| --- | --- | --- |
| [`data/us-fiber-expansion-2026.csv`](data/us-fiber-expansion-2026.csv) | 52 | National row (United States, including territories) plus the 50 states and the District of Columbia |
| [`data/us-fiber-expansion-2026.json`](data/us-fiber-expansion-2026.json) | 52 | JSON copy of the state dataset with metadata |
| [`data/florida-fiber-expansion-2026.csv`](data/florida-fiber-expansion-2026.csv) | 68 | Florida state row plus Florida's 67 counties |
| [`data/florida-fiber-expansion-2026.json`](data/florida-fiber-expansion-2026.json) | 68 | JSON copy of the Florida county dataset with metadata |
| [`data/north-carolina-fiber-by-county-2026.csv`](data/north-carolina-fiber-by-county-2026.csv) | 100 | All 100 North Carolina counties |

The CSV files are byte-for-byte copies of the files published on the canonical pages. The JSON copies keep every value as the exact string published in the CSV (empty cells become `null`) and add license, source, retrieval date, row count, and source SHA-256 metadata.

`data/north-carolina-fiber-by-county-2026.csv` covers all 100 North Carolina counties. It records homes and businesses from FCC Broadband Data Collection filings as of December 31, 2025 and June 30, 2026, and marks the nine counties where one provider's home listings are absent from the later filing. The file is released under CC BY 4.0. Canonical page: <https://ascentvision.org/research/us-fiber-expansion-2026/#north-carolina-counties>. Canonical CSV: <https://ascentvision.org/research/us-fiber-expansion-2026/north-carolina-fiber-by-county-2026.csv>. SHA-256: `bb29891a3396080e348e0098b34e5daa90b9101c31ff4e441e2871478540ec00`.

The North Carolina county file is a post-`v2026.12.2` addition. It is not yet included in the Zenodo `v2026.12.2` deposit ([10.5281/zenodo.25455564](https://doi.org/10.5281/zenodo.25455564)). Cite the Concept DOI [10.5281/zenodo.25432129](https://doi.org/10.5281/zenodo.25432129) for the archive as a whole, and cite the Version DOI [10.5281/zenodo.25455564](https://doi.org/10.5281/zenodo.25455564) only for the archived `v2026.12.2` contents.

## Sources and method

**FCC Broadband Data Collection.** Fiber availability comes from the FCC BDC *Fixed Broadband Summary by Geography*:

- Current vintage: availability as of June 30, 2026, file `bdc_us_fixed_broadband_summary_by_geography_J26_08dec2026.zip`, published December 8, 2026.
- Prior vintage (state dataset only): availability as of December 31, 2025, file `bdc_us_fixed_broadband_summary_by_geography_D25_01dec2026.zip`, published December 1, 2026.
- Source page: <https://broadbandmap.fcc.gov/data-download/nationwide-data>
- Fiber means fiber to the premises (FTTP, FCC technology code 50). Shares use residential Total rows.
- `fiber_units_100_20_calculated` = round(`fiber_share_100_20` x `residential_units`).
- `fiber_pp_change_100_20` = round((June 2026 `fiber_share_100_20` - December 2025 `fiber_share_100_20`) x 100, 2).
- North Carolina county rows were read county by county on the FCC National Broadband Map on December 23, 2026, for fiber at 100/20 Mbps, area type Total. Home and business shares are recorded for both filings. `home_listings_absent` is `true` in the nine counties where one provider listed the same share of homes and businesses on December 31, 2025 and lists businesses but no homes on June 30, 2026.

**NTIA BEAD.**

- State BEAD allocations (`bead_allocation_dollars`) come from NTIA's June 26, 2023 announcement: <https://broadbandusa.ntia.gov/news/latest-news/biden-harris-administration-announces-state-allocations-4245-billion-high-speed>
- Florida BEAD location counts (`bead_provisional_locations`, `bead_fiber_locations`) come from the FloridaCommerce provisional award tracker (technology code 50 = fiber, data last edited March 17, 2026). BEAD locations are planned award locations, not completed builds.

Each row repeats its source and method notes in the `notes` column.

## Columns

### `us-fiber-expansion-2026.csv` (24 columns)

| Column | Description |
| --- | --- |
| `geography_type` | `National` or `State` |
| `geography_id` | FIPS code (`99` = United States, 2-digit state FIPS) |
| `geography_name` | Geography name |
| `residential_units` | Residential Broadband Serviceable Locations, June 30, 2026 |
| `fiber_share_25_3`, `fiber_share_100_20`, `fiber_share_1000_100` | Share (0-1) of residential units with fiber available at each speed tier |
| `fiber_pct_25_3`, `fiber_pct_100_20`, `fiber_pct_1000_100` | The same shares as percentages |
| `fiber_units_100_20_calculated` | Estimated residential units with fiber at 100/20 Mbps |
| `residential_units_prior` | Residential units, December 31, 2025 |
| `fiber_share_100_20_prior`, `fiber_pct_100_20_prior` | Fiber share at 100/20 Mbps, December 31, 2025 |
| `fiber_pp_change_100_20` | Percentage-point change in fiber share at 100/20 Mbps, December 2025 to June 2026 |
| `fcc_prior_vintage`, `fcc_prior_file` | Prior FCC vintage date and source file |
| `bead_allocation_dollars` | NTIA BEAD allocation in US dollars (empty on the national row) |
| `hq_state` | `true` for Florida, the headquarters state of Ascent Vision LLC |
| `fcc_vintage`, `fcc_file` | Current FCC vintage date and source file |
| `fcc_source`, `bead_source` | Source URLs |
| `notes` | Source, vintage, and method notes |

### `florida-fiber-expansion-2026.csv` (18 columns)

| Column | Description |
| --- | --- |
| `geography_type` | `State` or `County` |
| `geography_id` | FIPS code (`12` = Florida, 5-digit county FIPS) |
| `geography_name` | Geography name |
| `residential_units` | Residential Broadband Serviceable Locations, June 30, 2026 |
| `fiber_share_25_3`, `fiber_share_100_20`, `fiber_share_1000_100` | Share (0-1) of residential units with fiber available at each speed tier |
| `fiber_pct_25_3`, `fiber_pct_100_20`, `fiber_pct_1000_100` | The same shares as percentages |
| `fiber_units_100_20_calculated` | Estimated residential units with fiber at 100/20 Mbps |
| `bead_provisional_locations` | Provisional BEAD award locations |
| `bead_fiber_locations` | Provisional BEAD locations with fiber technology |
| `hq_county` | `true` for Leon County, the headquarters county of Ascent Vision LLC |
| `fcc_vintage`, `fcc_file`, `fcc_source` | FCC vintage date, source file, and source URL |
| `notes` | Source, vintage, and method notes |

### `north-carolina-fiber-by-county-2026.csv` (17 columns)

| Column | Description |
| --- | --- |
| `geography_type` | `County` |
| `geography_id` | 5-digit county FIPS code |
| `geography_name` | County name |
| `residential_units_prior` | Residential Broadband Serviceable Locations, December 31, 2025 |
| `homes_share_prior`, `business_share_prior` | Share (0-1) of homes and of businesses with fiber at 100/20 Mbps, December 31, 2025 |
| `residential_units` | Residential Broadband Serviceable Locations, June 30, 2026 |
| `homes_share`, `business_share` | Share (0-1) of homes and of businesses with fiber at 100/20 Mbps, June 30, 2026 |
| `homes_pp_change`, `business_pp_change` | Percentage-point change from December 31, 2025 to June 30, 2026 |
| `home_listings_absent` | `true` in the nine counties where one provider's home listings are absent from the June 30, 2026 filing |
| `fcc_prior_vintage`, `fcc_vintage` | Prior and current FCC vintage dates |
| `read_on` | Date the county figures were read on the FCC National Broadband Map |
| `source` | FCC National Broadband Map area-summary URL |
| `notes` | Source, vintage, and method notes |

Machine-readable schemas for the U.S. and Florida files are in [`datapackage.json`](datapackage.json) (Frictionless Data Package).

## License and attribution

The datasets are released under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE).

> Data compiled by Ascent Vision LLC from FCC Broadband Data Collection and NTIA BEAD sources. Reuse under CC BY 4.0 with credit to Ascent Vision LLC.

Please link to the canonical research pages: <https://ascentvision.org/research/us-fiber-expansion-2026/>, <https://ascentvision.org/research/florida-fiber-expansion-2026/>, and <https://ascentvision.org/research/us-fiber-expansion-2026/#north-carolina-counties>.

## How to cite

Suggested citations:

- Ascent Vision LLC. *U.S. fiber availability by state, June 2026.* ascentvision.org/research/us-fiber-expansion-2026/. Accessed [date].
- Ascent Vision LLC. *Florida fiber availability by county, June 2026.* ascentvision.org/research/florida-fiber-expansion-2026/. Accessed [date].
- Ascent Vision LLC. *North Carolina fiber availability by county.* ascentvision.org/research/us-fiber-expansion-2026/#north-carolina-counties. Accessed [date].

This archive is deposited on Zenodo. Use the Concept DOI to cite all versions; use the Version DOI to cite a specific release.

- Concept DOI (all versions): [10.5281/zenodo.25432129](https://doi.org/10.5281/zenodo.25432129)
- Version DOI (`v2026.12.2`): [10.5281/zenodo.25455564](https://doi.org/10.5281/zenodo.25455564) ([Zenodo record](https://zenodo.org/records/25455564))

The North Carolina county file is a post-`v2026.12.2` addition and is not yet included in the Zenodo `v2026.12.2` deposit ([10.5281/zenodo.25455564](https://doi.org/10.5281/zenodo.25455564)). `CITATION.cff` and `.zenodo.json` continue to describe the archived `v2026.12.2` contents.

BibTeX (all versions):

```bibtex
@misc{ascent_vision_2026_us_fiber_expansion,
  author    = {{Ascent Vision LLC}},
  title     = {U.S. Fiber Broadband Expansion \& State Coverage Datasets},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25432129},
  url       = {https://doi.org/10.5281/zenodo.25432129}
}
```

BibTeX (`v2026.12.2`):

```bibtex
@misc{ascent_vision_2026_us_fiber_expansion_v2026_12_2,
  author    = {{Ascent Vision LLC}},
  title     = {U.S. Fiber Broadband Expansion \& State Coverage Datasets},
  year      = {2026},
  version   = {v2026.12.2},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25455564},
  url       = {https://doi.org/10.5281/zenodo.25455564}
}
```

Machine-readable citation metadata: [`CITATION.cff`](CITATION.cff).

## Update cadence

The FCC publishes new BDC filings about twice a year. The workflow [`fcc-filing-watcher.yml`](.github/workflows/fcc-filing-watcher.yml) checks the public FCC published-filings list on the 1st and 15th of each month and opens an issue when a filing newer than June 30, 2026 appears. Refreshed datasets are published on the canonical research pages first and then mirrored here, with each update recorded in [`CHANGELOG.md`](CHANGELOG.md).

## Repository checks

- `python3 scripts/guardrail_check.py` scans repository files for blocked terms.
- `python3 scripts/check_fcc_filings.py` reports whether the FCC has published a newer filing.
- `python3 scripts/build_json.py` regenerates the JSON copies from the CSV files.
- [`ci-guardrails.yml`](.github/workflows/ci-guardrails.yml) runs these checks and validates JSON, CSV, the Data Package, and `CITATION.cff` on every push and pull request.
