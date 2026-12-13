#!/usr/bin/env python3
"""
run_all.py — AEI v0.1 verification runner (built Sun 29 Nov 2026).

Runs the reproducible notebooks in this folder, checks their outputs
against the golden numbers already verified for the fellowship writing
sample, and writes a run log. Nothing here publishes, posts, or copies
anything to a public repo.

What runs:
  notebooks/01_wage_analysis.py            — loads the 67-row wage series
  notebooks/02_soc_noc_crosswalk.py        — SOC 2018 -> NOC 2021 crosswalk
                                             (vendored inputs, clean-clone
                                             runnable since 2026-12-12;
                                             regenerates byte-identical
                                             crosswalk + coverage report)
  notebooks/03_industry_did_provisional.py — industry DiD, spec 3

Golden numbers (fellowship Table 1, re-run 2026-11-28, identical to the
2026-11-10 run): n=134, R2=0.6735, b3 (Finance x Post2023) = -0.0237,
SE 0.0162, p = 0.146. If these drift, the runner fails loudly — that is
the point.

Usage:  python3 run_all.py
Exit:   0 = all checks passed; 1 = a check failed (see run_log.md).
"""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
LOG = BASE / "run_log.md"

GOLDEN = [
    ("n=134", "DiD panel size (67 months x 2 industries)"),
    ("R2=0.6735", "DiD R-squared"),
    ("fxp        -0.0237", "b3 point estimate"),
    ("p 0.146", "b3 p-value (not significant at 5%)"),
    ("Loaded 67 rows", "wage series row count (notebook 01)"),
    ("SOC codes with >=1 NOC 2021 mapping: 655 (100.0%)", "crosswalk coverage (notebook 02)"),
    ("Total chained rows (SOC -> NOC 2021): 1,595", "crosswalk rows (notebook 02)"),
]

REQUIRED_FILES = [
    "data/statcan/wage_series.csv",
    "data/exposure/all_occupations_exposure_merged.csv",
    "data/crosswalk/soc2018_noc2021_crosswalk.csv",
    "data/crosswalk/coverage_report.md",
    "notebooks/01_wage_analysis.py",
    "notebooks/02_soc_noc_crosswalk.py",
    "notebooks/03_industry_did_provisional.py",
    "data/crosswalk/soc2018_to_noc2016v13.csv",
    "data/crosswalk/noc2016_to_noc2021_concordance.csv",
    "data/exposure/finance_exposure_merged.csv",
    "fellowship-figure1-smoothed-trends.png",
    "fellowship-table1-figure1-2026-11-28.md",
]


def run_notebook(rel: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(BASE / rel)],
        capture_output=True, text=True, cwd=BASE,
    )
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def main() -> int:
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lines = [f"# run_all log — {started} (UTC)", ""]
    failures = []

    lines.append("## Required files")
    for rel in REQUIRED_FILES:
        ok = (BASE / rel).exists()
        lines.append(f"- {'OK ' if ok else 'MISSING'} {rel}")
        if not ok:
            failures.append(f"missing file: {rel}")
    lines.append("")

    combined = ""
    for rel in ["notebooks/01_wage_analysis.py",
                "notebooks/02_soc_noc_crosswalk.py",
                "notebooks/03_industry_did_provisional.py"]:
        code, out = run_notebook(rel)
        combined += out + "\n"
        lines.append(f"## {rel} — exit {code}")
        lines.append("```")
        lines.append(out.strip()[-3000:])
        lines.append("```")
        lines.append("")
        if code != 0:
            failures.append(f"{rel} exited {code}")

    lines.append("## Golden-number checks")
    for needle, label in GOLDEN:
        ok = needle in combined
        lines.append(f"- {'PASS' if ok else 'FAIL'} {label}: `{needle}`")
        if not ok:
            failures.append(f"golden check failed: {label} ({needle!r})")
    lines.append("")

    lines.append("## Not re-run (honest limits)")
    lines.append("- notebooks/02_soc_noc_crosswalk.py now re-runs from a "
                 "clean clone on vendored inputs (fixed 2026-12-12); its "
                 "step-2 input is the extract of the 2026-10-23 ESDC parse "
                 "that chains from step 1, not a fresh ESDC download.")
    lines.append("- Chart PNGs are verified for presence only; "
                 "regenerate with the make_chart*.py scripts.")
    lines.append("")

    verdict = "ALL CHECKS PASSED" if not failures else "FAILURES: " + "; ".join(failures)
    lines.append(f"## Verdict\n{verdict}")
    LOG.write_text("\n".join(lines) + "\n")
    print(verdict)
    print(f"log: {LOG}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
