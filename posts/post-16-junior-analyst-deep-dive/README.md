# Post #16 — The Junior Analyst, Read Against the Indicators

**Question:** Does the labour-market record match the junior-analyst task map (64.75% agent-executable)?

**Headline:** Not yet. US Financial and Investment Analysts employment rose 24.0% (2021–2025) and the median wage rose 12.2% nominal; Canadian finance professionals' hourly wages rose 14.8%. But US median wage growth eased in the last two releases (+3.8%, +4.1%, +2.4%, +1.4%), and the 25th-percentile jump came in the first step (+11.0% in 2021→2022; since 2022 the 10th percentile, 25th percentile, and median all rose 8.1%), and the Canada industry wage gap (finance vs professional services, ~2.4% slower after 2023) is not statistically significant (p = 0.146). Descriptive, not causal.

**Data:** `data/bls_oews_financial_analysts_2021_2025.csv` (BLS OEWS May 2021–2025, SOC 13-2051 + all occupations); `data/statcan_14-10-0426-01_analyst_group.csv` (StatCan LFS, NOC 111 — wider than analysts alone); task map `data/junior_tasks_aei.csv`.

**Reproduce:** `python3 code/make_chart16.py` → `chart.png`.
