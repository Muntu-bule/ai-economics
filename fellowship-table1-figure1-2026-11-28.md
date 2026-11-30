# Fellowship Table 1 + Figure 1 — ready to paste Sun 29 Nov 2026

Prepared Sat 28 Nov 2026 evening (America/Toronto). Working notes only —
stays in ~/workspace/rbc-ai-wages/. Numbers re-run tonight from
`notebooks/03_industry_did_provisional.py` on
`data/statcan/wage_series.csv` (67 rows, Jan 2021–Jul 2026) and match
`SUNDAY-VERIFICATION-2026-11-28.md` exactly. This file decides nothing:
D-R1 stays Mo's; the DiD uses no exposure measure, so Table 1 is unchanged
under either D-R1 branch.

## Table 1 — Industry diff-in-diff, spec 3 (paste into §5)

Model: log(wage_it) = a + b1·Finance + b2·Post2023 + b3·(Finance×Post2023)
+ month-of-year FE + e. Post2023 = Jan 2023 onward. HC1 robust SEs.
n = 134 (67 months × 2 industries), k = 15, R² = 0.6735,
residual SD = 0.050 log points. Source: StatCan Table 14-10-0203-01,
NAICS 52 finance & insurance (treated) vs NAICS 54 professional,
scientific & technical services (control).

| Term | Estimate | SE (HC1) | t | p |
|---|---|---|---|---|
| Finance (NAICS 52) | −0.0442 | 0.0107 | −4.14 | <0.001 |
| Post2023 (Jan 2023 onward) | +0.1377 | 0.0103 | +13.37 | <0.001 |
| **Finance × Post2023 (b3, the DiD)** | **−0.0237** | **0.0162** | **−1.46** | **0.146** |

Reading: b3 = −0.0237 log points (≈ −2.3%), not significant at 5%.
Raw 2×2 DiD of log means (no FE) is identical (−0.0237), so month
effects do not drive the point estimate. Levels: finance $1,514/wk
pre → $1,697 post; control $1,583 → $1,816. Pre-trend 2021→2022:
finance +4.9% vs control +6.4% (parallel trends not cleanly
established — keep in §6). Smoothed sensitivity −0.0221 is a different
estimand (pre-vs-post means of smoothed log wages: finance +9.8% vs
control +12.3%) — do not quote side by side with the endpoint
descriptive below.

Reproduce: `python3 notebooks/03_industry_did_provisional.py`
(manual HC1; no statsmodels needed). Full result note:
`industry-did-result-2026-11-10.md` (2026-11-10 run; tonight's re-run
reproduces it exactly).

## Figure 1 — Smoothed wage trends (paste into §5)

File: `fellowship-figure1-smoothed-trends.png` (built tonight by
`make_fellowship_figure1.py` from the same CSV). 12-month trailing
averages, finance vs control. Headline endpoints Jul 2023 → Jul 2026:
finance 1,573.7 → 1,792.1 (+13.9%); control 1,686.9 → 1,913.1 (+13.4%).
Do NOT use Jun 2023 as base (+14.4%/+14.0%), Jan 2023 smoothed
(+14.9%/+16.5%), or raw Jan-2023→Jul-2026 (+15.7%/+10.9%, Q1 bonus
base effects). Smoothing rationale for §3: LFS wages unadjusted for
seasonality; Q1 bonus spike in finance.

Suggested caption: "Figure 1. Average weekly earnings, 12-month
trailing averages. NAICS 52 (finance & insurance) vs NAICS 54
(professional services), Jan 2021–Jul 2026. Dashed line: Jan 2023
(gen-AI acceleration). Source: Statistics Canada Table 14-10-0203-01."

## What Sunday still needs

§2 D-R1 slot only (drop-ins in `FELLOWSHIP-FRIDAY-PICK-PACK-2026-11-26.md`).
Everything above is writable under D-R2(a) today. Resume reconciliation
approval (`~/workspace/resume-linkedin/reconciliation-2026-11-02.md`)
still gates the submission package, not the writing.
