"""
RBC AI & Wages — skeleton for tonight.
Run: python notebooks/01_wage_analysis.py
Fill in data paths as you download.
"""
import pandas as pd
try:
    import statsmodels.api as sm  # noqa: F401  (only used by the TODO spec below)
except ModuleNotFoundError:
    sm = None  # the run DiD lives in 03_industry_did_provisional.py (manual HC1)
import matplotlib.pyplot as plt
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

def load_statcan(path=DATA / "statcan" / "wage_series.csv"):
    """Expected columns: date, occupation_or_industry, avg_wage, ..."""
    if not path.exists():
        print(f"[todo] Put StatCan CSV at {path}")
        return None
    df = pd.read_csv(path, parse_dates=["date"])
    print(f"Loaded {len(df)} rows from {path.name}")
    return df

def descriptive_plot(df):
    """Tonight's goal: one clean chart of wage trends."""
    # TODO: group by high/low AI exposure once merged
    # df.groupby("date")["avg_wage"].mean().plot(title="Avg wage over time")
    # plt.savefig(DATA / "wage_trend.png")
    pass

def main_regression(df):
    """
    log(wage_it) = b0 + b1*AI_exposure_o + b2*Post2023_t
                   + b3*(AI_exposure_o x Post2023_t) + controls + e
    b3 is the coefficient of interest.
    """
    # TODO after merging O*NET exposure:
    # df["log_wage"] = np.log(df["avg_wage"])
    # df["post2023"] = (df["date"] >= "2023-01-01").astype(int)
    # df["exposure_x_post"] = df["ai_exposure"] * df["post2023"]
    # X = sm.add_constant(df[["ai_exposure","post2023","exposure_x_post"]])
    # res = sm.OLS(df["log_wage"], X).fit(cov_type="HC1")
    # print(res.summary())
    pass

if __name__ == "__main__":
    print("skeleton OK — add your CSVs to data/ and fill in the TODOs")
    df = load_statcan()
    if df is not None:
        descriptive_plot(df)
