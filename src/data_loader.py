"""Data loading and preprocessing utilities for USGS Rare Earth Elements datasets."""

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

COUNTRY_FILES = {
    "Australia": "rare-earths-production-australia-2026-10-05.csv",
    "China": "rare-earths-production-china-2026-10-05.csv",
    "USA": "rare-earths-production-united-states-of-america-2026-10-05.csv",
}

COUNTRY_COLORS = {
    "China": "#ff7f0e",
    "USA": "#2ca02c",
    "Australia": "#1f77b4",
}


def load_ree_production(fill_missing: bool = False) -> pd.DataFrame:
    """Load and outer-merge USGS rare earth mine production data (1994-2025).

    Args:
        fill_missing: If True, fill operational gaps (missing years) with 0.0.

    Returns:
        DataFrame with columns ['Year', 'Australia', 'China', 'USA'] sorted by Year.
    """
    frames = []
    for country, filename in COUNTRY_FILES.items():
        filepath = DATA_DIR / filename
        country_df = pd.read_csv(filepath, skiprows=6)[["Year", "Production (t)"]]
        country_df = country_df.rename(columns={"Production (t)": country})
        frames.append(country_df)

    merged = frames[0]
    for frame in frames[1:]:
        merged = pd.merge(merged, frame, on="Year", how="outer")

    merged = merged.sort_values("Year").reset_index(drop=True)
    merged["Year"] = merged["Year"].astype(int)

    if fill_missing:
        country_cols = list(COUNTRY_FILES.keys())
        merged[country_cols] = merged[country_cols].fillna(0.0)

    return merged
