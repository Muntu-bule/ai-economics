"""
Provisional industry diff-in-diff (spec 3) — run 2026-11-10.

Source data: data/statcan/wage_series.csv — StatCan Table 14-10-0203-01,
67 monthly observations, Jan 2021–Jul 2026, NAICS 52 (finance & insurance,
treated) vs NAICS 54 (professional, scientific & technical services, control).
Verified 2026-10-24; see regression-spec-addendum-2026-10-24.md.

Model: log(wage_it) = a + b1*Finance_i + b2*Post2023_t
                     + b3*(Finance_i x Post2023_t) + month-of-year FE + e_it
b3 is the DiD coefficient (log points). HC1 robust SEs, computed manually
(no statsmodels in this environment). Month FE absorb the Q1 bonus spike /
seasonality in the unadjusted series.

PROVISIONAL: this does NOT decide D-R1 (exposure measure) or D-R2 (causal
scope) — both remain Mo's one-line calls. Spec 3 is the only spec the
verified industry-level data fully supports, and it is needed under either
D-R2 option, so running it now is preparation, not a decision. Results are
for Mo's review before the writing sample; nothing here is published.
"""
import numpy as np
import pandas as pd
from pathlib import Path
from scipy import stats

DATA = Path(__file__).resolve().parent.parent / "data" / "statcan" / "wage_series.csv"

df = pd.read_csv(DATA, parse_dates=["date"])
assert len(df) == 67, len(df)
assert df["date"].min() == pd.Timestamp("2021-01-01")
assert df["date"].max() == pd.Timestamp("2026-07-01")

# Long panel: 134 rows (67 months x 2 industries)
long = pd.DataFrame({
    "date": pd.concat([df["date"], df["date"]], ignore_index=True),
    "finance": np.concatenate([np.ones(len(df)), np.zeros(len(df))]),
    "wage": pd.concat([df["finance_insurance_52"], df["prof_services_54"]],
                       ignore_index=True),
})
long["logw"] = np.log(long["wage"])
long["post"] = (long["date"] >= "2023-01-01").astype(float)
long["fxp"] = long["finance"] * long["post"]
long["month"] = long["date"].dt.month

# Design: const, finance, post, fxp, month dummies (Feb..Dec, Jan baseline)
months = pd.get_dummies(long["month"], prefix="m", drop_first=True).astype(float)
X = pd.concat([
    pd.Series(1.0, index=long.index, name="const"),
    long[["finance", "post", "fxp"]].reset_index(drop=True),
    months.reset_index(drop=True),
], axis=1)
y = long["logw"].values
Xm = X.values.astype(float)
names = list(X.columns)

beta, *_ = np.linalg.lstsq(Xm, y, rcond=None)
resid = y - Xm @ beta
n, k = Xm.shape
XtX_inv = np.linalg.inv(Xm.T @ Xm)
# HC1: (n/(n-k)) * (X'X)^-1 X' diag(e^2) X (X'X)^-1
meat = Xm.T @ (Xm * (resid ** 2)[:, None])
vcov = (n / (n - k)) * XtX_inv @ meat @ XtX_inv
se = np.sqrt(np.diag(vcov))
tstat = beta / se
pval = 2 * stats.t.sf(np.abs(tstat), df=n - k)

print(f"n={n} (67 months x 2 industries), k={k}, R2={1 - resid.var(ddof=0)/y.var(ddof=0):.4f}")
print(f"resid SD={resid.std(ddof=k):.4f} log points")
for nm, b, s, t, p in zip(names, beta, se, tstat, pval):
    if nm.startswith("m_"):
        continue
    print(f"{nm:10s} {b:+.4f}  SE {s:.4f}  t {t:+.2f}  p {p:.3f}")

# Raw DiD of means (log), no FE — cross-check
piv = long.pivot_table(index="post", columns="finance", values="logw", aggfunc="mean")
did_raw = (piv.loc[1.0, 1.0] - piv.loc[0.0, 1.0]) - (piv.loc[1.0, 0.0] - piv.loc[0.0, 0.0])
print(f"\nRaw DiD (log means, no FE): {did_raw:+.4f} log points "
      f"(~{100 * (np.exp(did_raw) - 1):+.2f}%)")
print(f"  finance pre {np.exp(piv.loc[0.0, 1.0]):.0f} -> post {np.exp(piv.loc[1.0, 1.0]):.0f}; "
      f"control pre {np.exp(piv.loc[0.0, 0.0]):.0f} -> post {np.exp(piv.loc[1.0, 0.0]):.0f}")

# Pre-trend: annual-average growth, pre-period only (2021 vs 2022)
ann = long.copy()
ann["yr"] = ann["date"].dt.year
g = ann.groupby(["yr", "finance"])["wage"].mean().unstack()
print("\nAnnual-average wages (level) and YoY growth:")
print(g.round(1).to_string())
print(f"2021->2022 growth: finance {g.loc[2022, 1.0]/g.loc[2021, 1.0]-1:+.1%}, "
      f"control {g.loc[2022, 0.0]/g.loc[2021, 0.0]-1:+.1%}")

# Smoothed sensitivity: 12-month trailing average, DiD of log means only
# (descriptive — overlapping windows, SEs not reported)
sm = df.set_index("date").rolling(12).mean().dropna()
sm_post = (sm.index >= "2023-01-01")
fin_pre = np.log(sm.loc[~sm_post, "finance_insurance_52"]).mean()
fin_post = np.log(sm.loc[sm_post, "finance_insurance_52"]).mean()
ctl_pre = np.log(sm.loc[~sm_post, "prof_services_54"]).mean()
ctl_post = np.log(sm.loc[sm_post, "prof_services_54"]).mean()
did_sm = (fin_post - fin_pre) - (ctl_post - ctl_pre)
print(f"\nSmoothed (12m trailing avg, {len(sm)} months) DiD of log means: "
      f"{did_sm:+.4f} log points (~{100 * (np.exp(did_sm) - 1):+.2f}%) — descriptive only")
print(f"  finance {100*(np.exp(fin_post-fin_pre)-1):+.1f}% vs control "
      f"{100*(np.exp(ctl_post-ctl_pre)-1):+.1f}% over the window")
