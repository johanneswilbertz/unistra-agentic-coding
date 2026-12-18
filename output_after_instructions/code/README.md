# DMQ ISO 9001 — Project Ideas

Implements the idea recorded in `ProjectIdeas.docx`:

> "Create a pyhton seaborn scatter plot of scientific publication per year in
> France and Germany, each country should be a different hue."

## What it does

- `fetch_data.py` queries the free [OpenAlex](https://openalex.org) API for the
  number of scientific works published per year with at least one author
  affiliated in France (`fr`) or Germany (`de`), and writes
  `data/publications_france_germany.csv` (columns: `year, country, publications`).
  No API key is required. Optionally set the `OPENALEX_EMAIL` environment
  variable to use OpenAlex's polite pool (never hardcoded). Use `--synthetic`
  for offline placeholder data (clearly flagged as not real).
- `plot_publications.py` renders a seaborn scatter plot (one hue and one marker
  style per country) and saves `output/publications_france_germany.png`.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run

```powershell
.venv\Scripts\python.exe fetch_data.py --start-year 1990 --end-year 2026
.venv\Scripts\python.exe plot_publications.py
```

Then open `output/publications_france_germany.png`.

## Notes & assumptions

- A work is counted for a country when at least one author has an institution in
  that country (OpenAlex filter `authorships.countries:<iso2>`); multi-country
  collaborations are therefore counted for both countries.
- Counts are OpenAlex snapshot counts and can shift slightly as the index updates.
- Per-year counts are requested individually because OpenAlex `group_by` returns
  at most 200 groups and would silently drop sparse years.
- Default year range is 1990 through the current year; override with
  `--start-year` / `--end-year` on either script.