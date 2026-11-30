# Post #12 — Junior Task Watch: Junior Doctor + Nurse

**Question:** How much of a junior doctor's day and a nurse's shift can an AI agent execute end-to-end by 2030?

**Headline:** Doctor ~60% (60.2% hours-weighted), Nurse ~55% (54.6%) — draft scores, blind validation pass pending. This series focuses on banking; this post applies the same task-level method to medicine.

**Data:** `data/junior_doctor_tasks_aei.csv` and `data/nurse_tasks_aei.csv` — 10 tasks each, 10.0 hours each. Task taxonomies from O*NET (physicians, SOC 29-1215/1216, NOC 31102/31101; registered nurses, SOC 29-1141, NOC 31301).

**Reproduce:** `python3 code/make_chart12a.py` → `doctor-chart.png`; `python3 code/make_chart12b.py` → `nurse-chart.png`.
