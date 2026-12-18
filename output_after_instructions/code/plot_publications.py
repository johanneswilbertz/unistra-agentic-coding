"""Plot scientific publications per year for France vs Germany (seaborn scatter).

Reads the tidy CSV produced by fetch_data.py and renders a scatter plot with a
different hue (and marker style) per country, then saves it as a PNG image.

Usage:
    python plot_publications.py
    python plot_publications.py --data data/publications_france_germany.csv \
        --output output/publications_france_germany.png
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # render without a display; safe on headless machines

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_DATA = PROJECT_ROOT / "data" / "publications_france_germany.csv"
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "publications_france_germany.png"

COUNTRY_ORDER = ["France", "Germany"]
PALETTE = {"France": "#1f77b4", "Germany": "#d62728"}  # blue vs red
MARKERS = {"France": "o", "Germany": "s"}


def load_data(path: Path, start_year: int | None, end_year: int | None) -> pd.DataFrame:
    frame = pd.read_csv(path)
    required = {"year", "country", "publications"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Input CSV is missing required columns: {sorted(missing)}")
    frame = frame.sort_values(["country", "year"]).reset_index(drop=True)
    if start_year is not None:
        frame = frame[frame["year"] >= start_year]
    if end_year is not None:
        frame = frame[frame["year"] <= end_year]
    if frame.empty:
        raise ValueError("No data left after applying the year range filter.")
    return frame


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--start-year", type=int, default=None,
                        help="only plot years >= this value")
    parser.add_argument("--end-year", type=int, default=None,
                        help="only plot years <= this value")
    parser.add_argument("--width", type=float, default=11.0, help="figure width in inches")
    parser.add_argument("--height", type=float, default=6.5, help="figure height in inches")
    parser.add_argument("--dpi", type=int, default=200)
    args = parser.parse_args()

    if not args.data.exists():
        parser.error(f"Data file not found: {args.data} (run fetch_data.py first)")

    frame = load_data(args.data, args.start_year, args.end_year)

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(args.width, args.height))
    sns.scatterplot(
        data=frame,
        x="year",
        y="publications",
        hue="country",
        hue_order=COUNTRY_ORDER,
        style="country",
        markers=MARKERS,
        palette=PALETTE,
        s=70,
        alpha=0.85,
        linewidth=0,
        ax=ax,
    )
    year_min, year_max = int(frame["year"].min()), int(frame["year"].max())
    ax.set_title("Scientific publications per year: France vs Germany", fontsize=16, pad=14)
    ax.set_xlabel("Publication year")
    ax.set_ylabel("Number of publications")
    ax.set_xlim(year_min - 0.5, year_max + 0.5)
    ax.set_xticks(range(year_min, year_max + 1, max(1, (year_max - year_min) // 12)))
    ax.legend(title="Country", loc="best", frameon=True)
    sns.despine(ax=ax)
    fig.tight_layout()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=args.dpi)
    plt.close(fig)
    print(f"Saved plot to {args.output} "
          f"({args.data.name}: {len(frame)} rows, years {year_min}-{year_max})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())