# KPI tree

## North Star

**Launch attractiveness of the shortlist** = mean of the ten `score` values in `outputs/part_c_top10.csv`

- **Value:** 1.2813
- **Owner:** Head of Strategy (new-market expansion)

## Influencing metrics

Each is the mean over the ten rows of `outputs/part_c_top10.csv`.

- **Mean z_growth of the shortlist:** 1.5227
  - Formula: mean of `z_growth`, where z_growth = (growth_pct − pool mean) / pool std
  - How it moves the North Star: it carries 40% of the weight, so choosing faster-growing districts raises the North Star the most.
  - Owner: Market Research
- **Mean z_literacy of the shortlist:** 1.2624
  - Formula: mean of `z_literacy`, built the same way from `literacy_pct`
  - How it moves the North Star: each 1-point rise in this mean lifts the North Star by 0.30.
  - Owner: Market Research
- **Mean z_internet of the shortlist:** 0.9782
  - Formula: mean of `z_internet`, built the same way from `internet_users_pct`
  - How it moves the North Star: each 1-point rise in this mean lifts the North Star by 0.30, and it favours districts the brand can reach through online channels.
  - Owner: Digital Marketing

**Check that the three metrics reproduce the North Star:**

0.40 × 1.5227 = 0.6091

0.30 × 1.2624 = 0.3787

0.30 × 0.9782 = 0.2935

0.6091 + 0.3787 + 0.2935 = 1.2813

Therefore the weighted means reproduce the North Star of 1.2813.

**Why raising the Tier-2 pool means would not raise the North Star:** z-scores are centred on the pool means (`tier2_mean_growth_pct` = 11.3003, `tier2_mean_literacy_pct` = 75.5271, `tier2_mean_internet_pct` = 27.3951). If every district improved by the same amount, the pool means would move with them and the z-scores would stay the same. Only a district's position relative to the pool moves its score.

## Guardrails

- **Tier-2 mean per-capita income:** INR 85,338.1682 (`tier2_mean_income_inr`)
  - Risk: income has no weight in the score, so pushing the North Star could fill the list with districts that score well but have weak purchasing power.
  - Owner: Finance
- **Share of imputed internet values:**
  - Calculation: `blank_internet` ÷ `economy_rows` = 14 ÷ 246 = 0.0569, i.e. about 5.7% of districts
  - Risk: a filled value is an average, not a measurement. Leaning harder on internet use to raise the score would rest more of the decision on these guessed values.
  - Owner: Data Engineering
- **Districts lost to the join:** 10 (`economy_only_rows`)
  - Risk: chasing a higher score with only the clean, joined data could quietly leave out these 10 districts, some of which might be strong launch candidates.
  - Owner: Data Engineering
- **Districts dropped for zero 2021 population:**
  - Calculation: `inner_merge_rows` − `rows_after_dropping_zero_population` = 236 − 234 = 2
  - Risk: these districts cannot be scored at all. Pushing the North Star on scored districts alone ignores them rather than fixing their missing population.
  - Owner: Market Research

## Type of analysis

The tree is **descriptive**: it shows how attractive the shortlist is today and what drives that value. Part C adds the **prescriptive** step: it recommends which ten districts to launch in and marks which are safe under any reasonable weighting.
