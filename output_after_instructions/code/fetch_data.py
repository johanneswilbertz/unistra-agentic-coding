"""Fetch scientific-publication counts per year for France and Germany from OpenAlex.

Writes a tidy CSV (year, country, publications) consumed by plot_publications.py.

Data source: OpenAlex (https://openalex.org), free and no API key required.
A work is counted for a country when at least one of its authors has an
institution in that country (filter: authorships.countries:<iso2>). Multi-country
collaborations are therefore counted for both countries.

Usage:
    python fetch_data.py                       # live fetch, 1990..current year
    python fetch_data.py --start-year 2000 --end-year 2024
    python fetch_data.py --synthetic           # offline placeholder data (NOT real)

Optional: set the OPENALEX_EMAIL environment variable to join OpenAlex's
"polite pool". The address is read from the environment and never hardcoded.
"""

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

API_BASE = "https://api.openalex.org/works"
USER_AGENT = "DMQ-ISO9001-project-ideas/1.0"
REQUEST_TIMEOUT = 60
MAX_RETRIES = 5
RETRY_BACKOFF_SECONDS = 2.0
DEFAULT_START_YEAR = 1990

COUNTRIES = {"fr": "France", "de": "Germany"}


def build_url(country_code: str, year: int) -> str:
    params = {
        "filter": f"authorships.countries:{country_code},publication_year:{year}",
        "per-page": "1",  # we only need meta.count
    }
    email = os.environ.get("OPENALEX_EMAIL", "").strip()
    if email:
        params["mailto"] = email
    return f"{API_BASE}?{urllib.parse.urlencode(params)}"


def fetch_count(country_code: str, year: int) -> int:
    """Return the number of OpenAlex works for a country in a year, with retries."""
    url = build_url(country_code, year)
    last_error: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
                payload = json.load(response)
            return int(payload["meta"]["count"])
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as error:
            last_error = error
            if attempt < MAX_RETRIES:
                wait = RETRY_BACKOFF_SECONDS * attempt
                print(
                    f"  retry {attempt}/{MAX_RETRIES - 1} for {country_code}/{year} "
                    f"after {type(error).__name__}: {error} (waiting {wait:.1f}s)",
                    file=sys.stderr,
                )
                time.sleep(wait)
    raise RuntimeError(f"Failed to fetch count for {country_code}/{year}") from last_error


def fetch_live(start_year: int, end_year: int) -> list[tuple[int, str, int]]:
    rows: list[tuple[int, str, int]] = []
    years = list(range(start_year, end_year + 1))
    total_requests = len(COUNTRIES) * len(years)
    done = 0
    for country_code, country_name in COUNTRIES.items():
        for year in years:
            rows.append((year, country_name, fetch_count(country_code, year)))
            done += 1
            if done % 10 == 0 or done == total_requests:
                print(f"  fetched {done}/{total_requests} country-year counts")
            time.sleep(0.12)  # stay well under OpenAlex rate limits
    return rows


def fetch_synthetic(start_year: int, end_year: int) -> list[tuple[int, str, int]]:
    """Generate placeholder data so the plot can be demoed offline. NOT real data."""
    import math
    import random

    random.seed(42)
    rows: list[tuple[int, str, int]] = []
    for country_code, country_name in COUNTRIES.items():
        base = 12_000 if country_code == "fr" else 15_000  # rough starting magnitude
        growth = 1.075 if country_code == "fr" else 1.085  # annual growth factor
        for index, year in enumerate(range(start_year, end_year + 1)):
            value = base * (growth**index) * random.uniform(0.93, 1.07)
            rows.append((year, country_name, int(math.ceil(value))))
    print(
        "WARNING: --synthetic data is a placeholder, not real publication statistics.",
        file=sys.stderr,
    )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--start-year", type=int, default=DEFAULT_START_YEAR)
    parser.add_argument("--end-year", type=int, default=date.today().year)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "data" / "publications_france_germany.csv",
    )
    parser.add_argument(
        "--synthetic",
        action="store_true",
        help="write offline placeholder data instead of querying OpenAlex",
    )
    args = parser.parse_args()

    if args.start_year > args.end_year:
        parser.error("--start-year must be <= --end-year")
    if args.end_year > date.today().year + 1:
        parser.error(f"--end-year cannot be later than {date.today().year + 1}")

    print(f"Fetching publications per year {args.start_year}-{args.end_year} "
          f"for France and Germany...")
    if args.synthetic:
        rows = fetch_synthetic(args.start_year, args.end_year)
    else:
        rows = fetch_live(args.start_year, args.end_year)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["year", "country", "publications"])
        writer.writerows(sorted(rows, key=lambda row: (row[1], row[0])))
    print(f"Wrote {len(rows)} rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())