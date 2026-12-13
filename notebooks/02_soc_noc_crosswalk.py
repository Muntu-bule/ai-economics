"""
SOC 2018 (US) -> NOC 2021 crosswalk builder (clean-clone runnable).

Step 1: StatCan official correspondence SOC 2018 (US) -> NOC 2016 Version 1.3
        (https://www.statcan.gc.ca/en/statistical-programs/document/soc2018US-noc2016v1_3,
         vendored input: data/crosswalk/soc2018_to_noc2016v13.csv, 1,250 entries)
Step 2: ESDC official concordance NOC 2016 (4-digit) -> NOC 2021 (5-digit)
        (https://noc.esdc.gc.ca/Versions/NOCConcordanceTables, unit-group table,
         parsed 2026-10-23; vendored extract of the rows that chain from step 1:
         data/crosswalk/noc2016_to_noc2021_concordance.csv, 582 rows / 500 codes)

No /tmp file, no html5lib, no hard-coded home path: all inputs are vendored
in data/ and resolved relative to this repo, so a clean clone re-runs it.

Outputs:
  data/crosswalk/soc2018_noc2021_crosswalk.csv   full chained crosswalk with partial flags
  data/crosswalk/coverage_report.md              coverage / join statistics for the paper

Method notes (for the paper's limitations section):
  - Partial flag at step 1 = StatCan's official "*" (one SOC code -> 2+ NOC 2016 unit groups).
  - Partial flag at step 2 = one NOC 2016 unit group splits into 2+ NOC 2021 unit groups.
  - Paper specs: (a) drop rows with partial_flag_1 == 1, (b) keep all rows with
    inverse-frequency weights. Which spec is primary is Mo's call.
"""

import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CW = BASE / "data" / "crosswalk"
CW.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- step 1: SOC 2018 -> NOC 2016 v1.3 (StatCan)
s1 = pd.read_csv(CW / "soc2018_to_noc2016v13.csv", dtype=str, encoding="utf-8")
s1.columns = [c.strip() for c in s1.columns]
s1 = s1.rename(columns={
    "SOC 2018 (US) Code": "soc2018",
    "SOC 2018 (US) Title": "soc2018_title",
    "Partial": "partial_1",
    "NOC 2016  Version 1.3 Code": "noc2016",
    "NOC 2016  Version 1.3 Title": "noc2016_title",
    "Explanatory Notes": "notes_1",
})
s1["soc2018"] = s1["soc2018"].str.strip()
s1["noc2016"] = s1["noc2016"].str.strip().str.zfill(4)
s1["partial_1"] = (s1["partial_1"].fillna("").str.strip() == "*").astype(int)

# ---------------------------------------------------------------- step 2: NOC 2016 -> NOC 2021 (ESDC concordance, vendored extract)
t2 = pd.read_csv(CW / "noc2016_to_noc2021_concordance.csv", dtype=str, keep_default_na=False)
t2["noc2016"] = t2["noc2016"].str.strip().str.zfill(4)
t2["noc2021"] = t2["noc2021"].str.strip().str.zfill(5)
t2["partial_2"] = t2.groupby("noc2016")["noc2021"].transform("nunique").gt(1).astype(int)

# ---------------------------------------------------------------- chain
cw = s1.merge(t2[["noc2016", "noc2021", "noc2021_label", "noc2021_teer", "partial_2", "notes_2"]],
              on="noc2016", how="left")
cw["partial_flag_1"] = cw["partial_1"]
cw["partial_flag_2"] = cw["partial_2"].fillna(1).astype(int)  # NOC 2016 code with no 2021 match
cw = cw.drop(columns=["partial_1", "partial_2"])
cw.to_csv(CW / "soc2018_noc2021_crosswalk.csv", index=False)

# ---------------------------------------------------------------- join to the exposure file + coverage stats
exp = pd.read_csv(BASE / "data" / "exposure" / "all_occupations_exposure_merged.csv", dtype=str)
exp["soc"] = exp["soc"].str.strip()
for c in ["anthropic_observed_exposure", "felten_aioe"]:
    exp[c] = pd.to_numeric(exp[c], errors="coerce")

exp_mapped = exp.merge(cw, left_on="soc", right_on="soc2018", how="left", indicator=True)
n_exp = len(exp)
mapped_soc = exp["soc"].isin(cw["soc2018"]).sum()
unmapped_soc = exp.loc[~exp["soc"].isin(cw["soc2018"]), ["soc", "title"]]
n_partial1_soc = exp_mapped.loc[exp_mapped["_merge"] == "both", "partial_flag_1"].groupby(
    exp_mapped.loc[exp_mapped["_merge"] == "both", "soc"]).max()
fin = pd.read_csv(BASE / "data" / "exposure" / "finance_exposure_merged.csv", dtype=str)
fin["soc"] = fin["soc"].str.strip()
fin_mapped = fin["soc"].isin(cw["soc2018"]).sum()

report = f"""# SOC 2018 -> NOC 2021 crosswalk — coverage report (built 2026-10-23)

## Sources (official, no hand-rolled matching)
1. StatCan correspondence SOC 2018 (US) -> NOC 2016 Version 1.3: 1,250 entries
   (downloaded {CW.name}/soc2018_to_noc2016v13.csv from
   https://www.statcan.gc.ca/en/statistical-programs/document/soc2018US-noc2016v1_3)
2. ESDC concordance NOC 2016 (4-digit) -> NOC 2021 (5-digit): unit-group table
   (parsed from https://noc.esdc.gc.ca/Versions/NOCConcordanceTables)

## Chained crosswalk
- SOC 2018 detailed occupations covered: {cw['soc2018'].nunique()} of 867
- Total chained rows (SOC -> NOC 2021): {len(cw):,}
- Rows with StatCan partial flag (step 1, one-to-many): {(cw['partial_flag_1'] == 1).sum():,}
- Rows with ESDC split (step 2, one-to-many): {(cw['partial_flag_2'] == 1).sum():,}

## Join to exposure file (`data/exposure/all_occupations_exposure_merged.csv`)
- Exposure occupations: {n_exp}
- SOC codes with >=1 NOC 2021 mapping: {mapped_soc} ({mapped_soc / n_exp:.1%})
- Unmapped SOC codes: {len(unmapped_soc)} ({len(unmapped_soc) / n_exp:.1%})
- Of mapped SOC codes, with a StatCan partial (one-to-many) flag: {(n_partial1_soc == 1).sum()}

## Finance subset (`data/exposure/finance_exposure_merged.csv`)
- Finance occupations: {len(fin)}
- With >=1 NOC 2021 mapping: {fin_mapped} ({fin_mapped / len(fin):.1%})

## Unmapped SOC codes (manual review candidates)
"""
for _, r in unmapped_soc.iterrows():
    report += f"- {r['soc']} — {r['title']}\n"

report += """
## Notes for the paper
- Drop-partials spec (a): filter `partial_flag_1 == 0` before joining exposure scores.
- Weighted spec (b): keep all rows, weight each by 1 / (number of NOC 2021 targets for that SOC).
- The spot-check of finance occupations' mappings is still Mo's judgment pass.
"""
(CW / "coverage_report.md").write_text(report)
print(report)
print("WROTE:", CW / "soc2018_noc2021_crosswalk.csv")
