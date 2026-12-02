# Rare Earth Elements (REE): What Is the Energy Transition Really Consuming?

Every day, we hear about electric vehicles, high-efficiency wind turbines, and the global race toward net-zero emissions. Yet every clean-energy transition is built on physical matter extracted from the earth.

This project analyzes **32 years of historical Rare Earth Elements (REE) mine production (1994–2025)** from the **U.S. Geological Survey (USGS)** across the three leading global producers — **China, the United States, and Australia** — examining both annual growth dynamics (CAGR) and cumulative historical extraction.

---

## Key Findings (1994–2025)

* **More extracted in the last 10 years than in the previous 22 years combined:** Between **2016 and 2025**, **2,294,100 MT (51.8%)** of total historical REE volume was mined, surpassing the **2,133,500 MT (48.2%)** extracted across **1994–2015**.
* **Extreme supply-chain concentration:** Out of **4,427,600 MT** mined across the three countries since 1994, **China accounts for 84.7% (3,751,900 MT)**, compared to **9.8% for the USA (433,000 MT)** and **5.5% for Australia (242,700 MT)**.
* **Rapid Western diversification, still modest in absolute scale:** From 2015 to 2025, the **USA posted the highest CAGR at 24.07%** (5,900 t → 51,000 t), followed by **China at 9.90%** (105,000 t → 270,000 t) and **Australia at 9.22%** (12,000 t → 29,000 t). Despite faster percentage growth in the US, China still added **+165,000 MT** in annual output over the decade.

| Country | 2015 Production (MT) | 2025 Production (MT) | 2015–2025 CAGR | Cumulative 1994–2025 (MT) | All-Time Share |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **China** | 105,000 | 270,000 | 9.90% | 3,751,900 | 84.7% |
| **USA** | 5,900 | 51,000 | 24.07% | 433,000 | 9.8% |
| **Australia** | 12,000 | 29,000 | 9.22% | 242,700 | 5.5% |
| **Total (Top 3)** | **122,900** | **350,000** | — | **4,427,600** | **100.0%** |

---

## Visual Analysis

### 1. Annual Production: Changing Roles on the Stage (1994–2025)

![Annual REE Production](outputs/rare_earths_production.png)

* In the mid-1990s, the United States played an active production role before operations paused in the early 2000s, leaving China to supply nearly the entire global market.
* After **2015**, production accelerated sharply as EV traction motors and wind turbine **NdFeB permanent magnets** drove demand. While Australia and the US scaled back up to diversify supply chains, China remained the primary engine of absolute volume growth.

### 2. Cumulative Extraction: Who Carried the Historical Burden?

![Cumulative REE Extraction](outputs/ree_cumulative_extraction.png)

* Cumulative extraction followed a steady linear trajectory through 2014 before steepening dramatically during the Energy Transition Era (**2016–2025**).
* Viewing cumulative extraction alongside annual flow highlights how concentrated historical resource depletion and processing dominance remain across the three-decade span.

---

## Data Pipeline & Methodology

* **Data Source:** U.S. Geological Survey (USGS), *Mineral Commodity Summaries* (1994–2025 mine production datasets, exported October 2026).
* **Cleaning & Alignment (`src/data_loader.py`):** Skips 6-line USGS metadata headers (`skiprows=6`), standardizes `Production (t)` columns by country, outer-joins datasets on `Year`, and handles operational gaps cleanly (preserving `NaN` for annual line plots and filling `0` for cumulative sums).
* **Metrics:**
  * **CAGR (`src/cagr.py`):** 10-year compound annual growth rate (2015–2025) for each producer.
  * **Cumulative & Era Split (`src/cumulative_analysis.py`):** Running cumulative extraction via `pandas.Series.cumsum()`, all-time producer shares, and Pre-Transition (1994–2015) vs. Energy Transition (2016–2025) comparison.

---

## Project Structure

```text
REE/
├── data/                         # Raw USGS CSV datasets (Australia, China, USA)
├── outputs/                      # Generated high-resolution charts (300 DPI)
├── src/
│   ├── data_loader.py            # Shared CSV loading and merging utilities
│   ├── cagr.py                   # Annual production trend & 2015–2025 CAGR analysis
│   └── cumulative_analysis.py    # Cumulative extraction & era-shift analysis
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/riverrly21/REE.git
cd REE

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the analysis scripts (regenerates charts in outputs/)
python src/cagr.py
python src/cumulative_analysis.py

# Optional: pass --show to open interactive Matplotlib windows
python src/cagr.py --show
```
