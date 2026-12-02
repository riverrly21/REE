"""Annual Rare Earth Elements (REE) production trends and 2015-2025 CAGR analysis."""

import argparse
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

try:
    from src.data_loader import COUNTRY_COLORS, OUTPUTS_DIR, load_ree_production
except ModuleNotFoundError:
    from data_loader import COUNTRY_COLORS, OUTPUTS_DIR, load_ree_production


def calculate_cagr(start_value: float, end_value: float, periods: int) -> float:
    """Compute Compound Annual Growth Rate (CAGR) as a percentage."""
    if start_value <= 0 or end_value <= 0 or periods <= 0:
        raise ValueError("Start value, end value, and periods must be greater than zero.")
    return ((end_value / start_value) ** (1 / periods) - 1) * 100


def compute_period_cagr(
    df: pd.DataFrame, start_year: int = 2015, end_year: int = 2025
) -> dict[str, float]:
    """Calculate CAGR for each country between start_year and end_year."""
    periods = end_year - start_year
    results = {}
    for country in ("USA", "China", "Australia"):
        start_val = df.loc[df["Year"] == start_year, country].iloc[0]
        end_val = df.loc[df["Year"] == end_year, country].iloc[0]
        results[country] = calculate_cagr(start_val, end_val, periods)
    return results


def plot_annual_production(df: pd.DataFrame, output_path, show: bool = False) -> None:
    """Generate and save a clean annual REE production line chart."""
    fig, ax = plt.subplots(figsize=(10, 6))

    for country in ("China", "USA", "Australia"):
        ax.plot(
            df["Year"],
            df[country],
            label=country,
            color=COUNTRY_COLORS[country],
            marker="o",
            markersize=4.5,
            linewidth=2,
        )

    ax.axvline(
        x=2015,
        color="#333333",
        linestyle="--",
        linewidth=1.3,
        alpha=0.85,
        label="Energy Transition Acceleration (2015+)",
    )

    ax.set_title(
        "Annual Rare Earth Elements (REE) Production (1994–2025)",
        fontsize=13,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Year", fontsize=11)
    ax.set_ylabel("Production (Metric Tons)", fontsize=11)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda val, _: f"{int(val):,}"))
    ax.grid(True, linestyle=":", alpha=0.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=True)

    fig.text(
        0.01,
        -0.02,
        "Source: U.S. Geological Survey (USGS), Mineral Commodity Summaries",
        fontsize=8.5,
        color="#555555",
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")

    if show:
        plt.show()
    else:
        plt.close(fig)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze annual REE production and 2015-2025 CAGR."
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Display the chart in an interactive window.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    start_year, end_year = 2015, 2025

    df = load_ree_production(fill_missing=False)
    cagr_rates = compute_period_cagr(df, start_year=start_year, end_year=end_year)

    print(f"\n--- {start_year}-{end_year} Annual Production & CAGR Growth Rates ---")
    for country, rate in cagr_rates.items():
        val_start = df.loc[df["Year"] == start_year, country].iloc[0]
        val_end = df.loc[df["Year"] == end_year, country].iloc[0]
        print(
            f"{country:<10}: {val_start:>9,.0f} t ({start_year}) -> "
            f"{val_end:>9,.0f} t ({end_year}) | CAGR: {rate:5.2f}%"
        )

    output_file = OUTPUTS_DIR / "rare_earths_production.png"
    plot_annual_production(df, output_path=output_file, show=args.show)
    print(f"\nSaved chart to: {output_file}")


if __name__ == "__main__":
    main()
