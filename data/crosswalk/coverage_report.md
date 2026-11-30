# SOC 2018 -> NOC 2021 crosswalk — coverage report (built 2026-10-23)

## Sources (official, no hand-rolled matching)
1. StatCan correspondence SOC 2018 (US) -> NOC 2016 Version 1.3: 1,250 entries
   (downloaded crosswalk/soc2018_to_noc2016v13.csv from
   https://www.statcan.gc.ca/en/statistical-programs/document/soc2018US-noc2016v1_3)
2. ESDC concordance NOC 2016 (4-digit) -> NOC 2021 (5-digit): unit-group table
   (parsed from https://noc.esdc.gc.ca/Versions/NOCConcordanceTables)

## Chained crosswalk
- SOC 2018 detailed occupations covered: 867 of 867
- Total chained rows (SOC -> NOC 2021): 1,595
- Rows with StatCan partial flag (step 1, one-to-many): 738
- Rows with ESDC split (step 2, one-to-many): 569

## Join to exposure file (`data/exposure/all_occupations_exposure_merged.csv`)
- Exposure occupations: 655
- SOC codes with >=1 NOC 2021 mapping: 655 (100.0%)
- Unmapped SOC codes: 0 (0.0%)
- Of mapped SOC codes, with a StatCan partial (one-to-many) flag: 191

## Finance subset (`data/exposure/finance_exposure_merged.csv`)
- Finance occupations: 56
- With >=1 NOC 2021 mapping: 56 (100.0%)

## Unmapped SOC codes (manual review candidates)

## Notes for the paper
- Drop-partials spec (a): filter `partial_flag_1 == 0` before joining exposure scores.
- Weighted spec (b): keep all rows, weight each by 1 / (number of NOC 2021 targets for that SOC).
- The spot-check of finance occupations' mappings is still Mo's judgment pass.
