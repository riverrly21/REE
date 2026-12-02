"""Cumulative Rare Earth Elements (REE) extraction and era-shift analysis (1994-2025)."""

import argparse
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

try:
    from src.data_loader import COUNTRY_COLORS, OUTPUTS_DIR, load_ree_production
except ModuleNotFoundError:
    from data_loader import COUNTRY_COLORS, OUTPUTS_DIR, load_ree_production


def add_cumulative_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Compute annual totals and cumulative extraction columns."""
    result = df.copy()
    result["Annual_Total"] = result["China"] + result["USA"] + result["Australia"]
    result["China_Cum"] = result["China"].cumsum()
    result["USA_Cum"] = result["USA"].cumsum()
    result["Australia_Cum"] = result["Australia"].cumsum()
    result["Total_Cum"] = result["Annual_Total"].cumsum()
    return result


def print_summary(df: pd.DataFrame) -> None:
    """Print cumulative totals, country shares, and Pre- vs. Post-2016 breakdown."""
    total_all_time = df["Total_Cum"].iloc[-1]
    china_cum = df["China_Cum"].iloc[-1]
    usa_cum = df["USA_Cum"].iloc[-1]
    aus_cum = df["Australia_Cum"].iloc[-1]

    pre_2016_total = df.loc[df["Year"] < 2016, "Annual_Total"].sum()
    post_2016_total = df.loc[df["Year"] >= 2016, "Annual_Total"].sum()

    print("\n" + "=" * 68)
    print("SUMMARY: CUMULATIVE REE EXTRACTION (1994–2025)")
    print("=" * 68)
    print(f"Total Cumulative Extracted (1994–2025): {total_all_time:>12,.0f} Metric Tons")
    print(f"China All-Time Share:                   {(china_cum / total_all_time) * 100:>5.1f}% ({china_cum:>10,.0f} MT)")
    print(f"USA All-Time Share:                     {(usa_cum / total_all_time) * 100:>5.1f}% ({usa_cum:>10,.0f} MT)")
    print(f"Australia All-Time Share:               {(aus_cum / total_all_time) * 100:>5.1f}% ({aus_cum:>10,.0f} MT)")
    print("-" * 68)
    print(
        f"Pre-Transition Era (1994–2015):         {pre_2016_total:>12,.0f} MT "
        f"({(pre_2016_total / total_all_time) * 100:.1f}%)"
    )
    print(
        f"Energy Transition Era (2016–2025):      {post_2016_total:>12,.0f} MT "
        f"({(post_2016_total / total_all_time) * 100:.1f}%)"
    )
    print("=" * 68 + "\n")

    print("Recent 5 Years Cumulative Progress (Metric Tons):")
    cols = ["Year", "Annual_Total", "China_Cum", "USA_Cum", "Australia_Cum", "Total_Cum"]
    print(df[cols].tail(5).to_string(index=False))


def plot_cumulative_extraction(
    df: pd.DataFrame, output_path, show: bool = False
) -> None:
    """Generate and save a stacked area chart of cumulative REE extraction."""
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.stackplot(
        df["Year"],
        df["China_Cum"] / 1e6,
        df["USA_Cum"] / 1e6,
        df["Australia_Cum"] / 1e6,
        labels=["China", "USA", "Australia"],
        colors=[
            COUNTRY_COLORS["China"],
            COUNTRY_COLORS["USA"],
            COUNTRY_COLORS["Australia"],
        ],
        alpha=0.85,
    )

    ax.axvline(
        x=2015,
        color="#222222",
        linestyle="--",
        linewidth=1.5,
        label="Energy Transition Acceleration (2015+)",
    )

    ax.set_title(
        "Cumulative REE Extraction (1994–2025): Energy Transition Surge",
        fontsize=13,
        fontweight="bold",
        pad=14,
    )
    ax.set_xlabel("Year", fontsize=11)
    ax.set_ylabel("Cumulative Production (Million Metric Tons)", fontsize=11)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda val, _: f"{val:.1f}M"))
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
        description="Analyze cumulative REE extraction from 1994 to 2025."
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Display the chart in an interactive window.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    df = load_ree_production(fill_missing=True)
    df = add_cumulative_metrics(df)

    print_summary(df)

    output_file = OUTPUTS_DIR / "ree_cumulative_extraction.png"
    plot_cumulative_extraction(df, output_path=output_file, show=args.show)
    print(f"\nSaved chart to: {output_file}")


if __name__ == "__main__":
    main()
