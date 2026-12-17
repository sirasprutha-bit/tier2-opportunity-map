# India Tier-2 Opportunity Map — Decision Pack

Capstone project for **Consumer Brand Market Expansion (India)**: scoring Tier-2 districts for a consumer-brand launch shortlist. The data is synthetic and comes from `generate_data.py`.

## Run order

Run every command from the repository root:

```
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The `data/` folder is not committed; `generate_data.py` recreates it. `code/part_b.py` and `code/part_c.py` import the cleaning function from `code/part_a.py`, so they always use the same cleaned Tier-2 pool. Requirements are in `requirements.txt` (pandas, numpy, scipy).

## Fingerprint

These lines are written by `code/part_a.py` to `outputs/fingerprint.txt`, and they match the brief:

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Why each cleaning rule is reasonable

1. **Duplicates.** An exact duplicate is the same district recorded twice, so it is dropped (12 rows): keeping it would count that district twice in every mean.
2. **Count the defects.** The defects are counted after de-duplication and before any fix, so each count measures the raw problem once and is not hidden by the fix.
3. **Standardise the state.** "M.P." and "madhya pradesh" are the same state. Without one spelling, a state would be split across several groups in Part B. After this step there are exactly 12 states.
4. **Impossible literacy.** A literacy above 100% cannot be true, but the rest of the row is valid. So the value is replaced with the median of the valid values rather than dropping the district; the median is not pulled by extreme values.
5. **Blank digital indicators.** A blank is a missing measurement, not a duplicate or an error, so the district is kept and the blank is filled with the column mean. This keeps the district in the scoring at an average, neutral value.
6. **Join.** An inner join keeps only districts present in both tables, because a district needs both demographic and digital indicators to be scored. 10 economy-only districts are lost and recorded as a guardrail.
7. **Zero population.** A 2021 population of 0 means "not recorded", and growth cannot be computed from it. So those 2 districts are dropped rather than given a false growth of −100%.
8. **Derived growth.** Growth is the percentage change from 2011 to 2021, which puts large and small districts on the same scale.
9. **Tier-2 pool.** The brief's decision is about Tier-2 districts only, so all later analysis uses those 107 rows.

**Values computed before they were used to replace anything:**

- The median of valid literacy (75.4000) was computed on the de-duplicated table before any literacy value was replaced.
- The internet mean (27.9530) and smartphone mean (25.1102) were computed over the whole digital-economy table as read, before the join and before any blank was filled.

## Repository contents

| Path | What it holds |
|---|---|
| `generate_data.py`, `helpers.py` | Provided scripts, committed verbatim |
| `code/part_a.py` | Fingerprint, cleaning, join, Tier-2 pool (Part A.1) |
| `code/part_b.py` | State table and correlation check (Part B) |
| `code/part_c.py` | Z-scores, weighted score, shortlist, stability check (Part C) |
| `outputs/` | `fingerprint.txt`, `part_a_results.txt`, `part_b_results.txt`, `part_c_results.txt`, `part_b_state_table.csv`, `part_b_correlation.csv`, `part_c_top10.csv` |
| `docs/` | `kpi_tree.md`, `data_dictionary.md`, `part_b_findings.md`, `part_c_findings.md`, `chart_spec.md`, `executive_memo.md` |
| `agent/` | `agent_spec.md`, `grounding_pack.md`, `baseline_run.md`, `run_1.md`, `verification_log.md` |

## AI-help note

The three scripts in `code/` (`part_a.py`, `part_b.py`, `part_c.py`) were drafted with the help of an AI assistant (Claude). I ran them, checked every output against the brief's rules, and can explain each line. `generate_data.py` and `helpers.py` are the provided files, unchanged.
