# Big 5 AI Economics — Open Research

By **Maurice Mpiana** ([LinkedIn](https://www.linkedin.com/in/maurice-mpiana-6a724919)) — independent consultant, MMIT; formerly RBC Technology & Operations (to October 2026). Release: [v0.1](https://github.com/Muntu-bule/ai-economics/releases/tag/v0.1).

Independent, data-first research on what generative and agentic AI is
doing to jobs, tasks, and wages in Canadian banking — built so
**anyone can verify every number**.

Each LinkedIn post in the series has a folder under `posts/`
containing the post text, the chart, the exact data file behind the
chart, and the code that generated it. If a number is in a post, it is
in this repo — or it doesn't go in the post. Core method (index
weights, calibration, verification-cost operationalization,
wage-regression design, roadmap, pricing) stays in the private vault
and is not in this repo.

## Series — daily run Nov 23–Dec 6, 2026, then Mon/Wed/Fri

| Post | Title | Headline result |
|---|---|---|
| 01 | Big 5 AI Scoreboard #1 | All Big 5 in the global top 30 for AI; only 12 of 50 banks report AI value |
| 02 | Junior Task Watch #1 — Analyst | ~65% of a junior analyst's task content is agent-executable by 2030 |
| 03 | What the Big Five Missed #1 | Deployment is not value: the five consultancies promise value, 24% report it, 5% of pilots prove P&L |
| 04 | Junior Task Watch #2 — Contact Centre | ~70% agent-executable by 2030 |
| 05 | Junior Task Watch #3 — Developer | ~72% agent-executable by 2030 |
| 06 | Scoreboard #2 US Edition | 8 of the top 10 are North American, up from 6 in 2023 |
| 07 | Junior Task Watch — Accountant | ~72% agent-executable by 2030 (draft scores) |
| 08 | What the Big Five Missed #2 | Deployment counts say nothing about wages: finance pay +19.1% vs professional services +22.0% (2021–2025) |
| 09 | Scoreboard #3: The Returns Gap | 1,107 use cases; only 12 of 50 banks report value |
| 10 | Scoreboard #4: The Capex Tracker | Tech budgets vs AI spend — the value can't be tracked from capex alone |
| 11 | Junior Task Watch — Lawyer | ~72% agent-executable by 2030 (draft scores; method extended beyond banking) |
| 12 | Junior Task Watch — Doctor + Nurse | Doctor ~60%, Nurse ~55% agent-executable by 2030 (draft scores; method extended beyond banking) |
| 13 | Junior Task Watch — Claims Adjuster | ~64% agent-executable by 2030 (draft scores) |
| 14 | 2027 Conversations #1: The Junior Pipeline Problem | 65% / 70% / 72% — one pattern across three junior occupations |
| Synthesis | Eight Occupations, One Pattern | The AEI public launch — eight junior occupations, 55%–72% agent-executable; not one of the fourteen; follows the daily run |
| 15 | What the Big Five Missed #3: The Security Bill | Four firms state AI value gross, none nets out security cost; Information Security Analysts observed exposure 0.49 |
| 16 | The Junior Analyst, Read Against the Indicators | Task map says ~65% agent-executable; US analyst headcount +24% and median pay +12.2% (2021–2025) — deployment is not displacement yet |
| 17 | Verification & Trust | 65% / 70% / 72% agent-executable; the human core is where checking is expensive — OSFI E-23 makes checking a supervised obligation from 1 May 2027 |
| 18 | Experience Is the Prompt | Juniors gain most output (+21–40%) and keep less skill (50% vs 67% quiz) — experience is a stock, junior work is the flow |
| Scoreboard #7 | Canada vs US: Two-Speed Adoption | Headline gap 19.2% vs 24.7% partly measurement; finance at parity (40.4% vs 36.5%), professional services the real gap (32.4% vs 43.2%) |

Scope: banking, starting with Canada's Big 5 and expanding to North
America's top 10. Posts 11 and 12 apply the same task-level method
outside banking (law, medicine) and say so in their method notes.

## Method (public summary)

Task-level exposure is scored with an **Agentic Exposure Index**: for
each task in an occupation's day, we combine (a) LLM capability,
(b) observed copilot use in the economy, and (c) agent autonomy — the
share of the task an AI agent can execute end-to-end without a human.
Task taxonomies come from O*NET; observed-use data comes from the
Anthropic Economic Index; bank figures come from public disclosures
and the Evident AI Index. All sources, with access dates, are in
`SOURCES.md`. Occupations marked "draft scores" are pre-drafts pending
a blind validation pass; their method notes and chart footers say so.

## Reproduce the charts

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 code/make_chart.py        # Post 01 — and make_chart2.py … make_chart18.py, make_chart_synthesis.py, make_chart_scoreboard7.py, make_chart_copilot.py for the rest
```

## Reproduce the wage diff-in-diff

```bash
python3 run_all.py
```

Expected: notebooks 01, 02 and 03 run, `ALL CHECKS PASSED` — n=134,
R²=0.6735, b3 −0.0237, SE 0.0162, p=0.146, 67 wage rows. The DiD is:
log(wage) on Finance + Post2023 + Finance×Post2023 + month-of-year FE,
HC1 SEs, StatCan Table 14-10-0203-01, NAICS 52 vs NAICS 54. Reading:
no detectable finance wage premium after 2023 (finance smoothed
+13.9% vs control +13.4%, Jul 2023→Jul 2026).

Files: `run_all.py` (repo root), `notebooks/01_wage_analysis.py`,
`notebooks/02_soc_noc_crosswalk.py` (vendored crosswalk inputs in
`data/crosswalk/`), `notebooks/03_industry_did_provisional.py`,
`data/statcan/wage_series.csv` (67 months, Jan 2021–Jul 2026),
`data/exposure/all_occupations_exposure_merged.csv` (655 occupations),
`data/crosswalk/soc2018_noc2021_crosswalk.csv` + `coverage_report.md`,
`fellowship-figure1-smoothed-trends.png` +
`fellowship-table1-figure1-2026-11-28.md`.

## Honest limits (read before citing)

- Notebook 02 (`02_soc_noc_crosswalk.py`) is clean-clone runnable
  since 2026-12-12: its crosswalk inputs are vendored in
  `data/crosswalk/` and it regenerates the crosswalk and coverage
  report byte-identically (verified from a fresh clone 2026-12-13).
- Chart PNGs are verified for presence; regenerate with the
  `code/make_chart*.py` scripts.
- Figures are *reported AI value*, not returns — no spend
  denominator is disclosed. Tech spend is not AI spend. Industry
  wages are not occupation wages.
- Independent research, not investment advice. Not affiliated with
  any bank, Anthropic, or Evident.

## Licence

Code: MIT. Own scores and text: CC-BY-4.0. Anthropic Economic Index
data: CC-BY (code MIT) — licence gate resolved 2026-11-25 on a live
check. Data compiled from other public sources — see `SOURCES.md`
for provenance and original licences.
| Dec 23 | [The Copilot That Cannot Learn](posts/copilot-cannot-learn/) | Enterprise copilots cannot train on your data; the bank must build its own learning layer |
| Dec 30 | [The 2027 Agenda](posts/finale-2027-agenda/) | Year-end finale: who captures the AI surplus — wages, margins, or prices? |
