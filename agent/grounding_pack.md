# Grounding pack

## Grounding data

Treat these facts as true. Each value is copied from the file named.

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Tier-2 districts in the cleaned pool | 107 | `outputs/part_a_results.txt` (`districts_Tier_2`) |
| 2 | States in the Tier-2 pool | 12 | `outputs/part_b_results.txt` (`state_count_tier2`) |
| 3 | Mean Tier-2 growth / literacy / internet use | 11.3003% / 75.5271% / 27.3951% | `outputs/part_a_results.txt` |
| 4 | Mean Tier-2 per-capita income | INR 85,338.1682 | `outputs/part_a_results.txt` (`tier2_mean_income_inr`) |
| 5 | Internet use and income are highly correlated, so income gets no weight | correlation 0.8077 | `outputs/part_b_results.txt` (`corr_internet_income`) |
| 6 | Score formula | 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet | `code/part_c.py` (formula); z-scores and scores in `outputs/part_c_top10.csv` |
| 7 | Top three districts | 1225 Jainagar, West Bengal (1.9207); 1130 Jaigarh, Tamil Nadu (1.5845); 1150 Surnagar, Kerala (1.5521) | `outputs/part_c_top10.csv` |
| 8 | Ranks 4–10 | 1146 Shivgarh, Kerala (1.3984); 1123 Devora, Tamil Nadu (1.2279); 1148 Devganj, Kerala (1.1946); 1210 Bhaur, Odisha (1.0724); 1125 Lakpally, Tamil Nadu (1.0523); 1142 Laknagar, Kerala (0.9229); 1167 Ramwada, Punjab (0.8868) | `outputs/part_c_top10.csv` |
| 9 | Score of the 11th district (first one outside the list) | 0.7915 | `outputs/part_c_results.txt` (`rank_11_score`) |
| 10 | Base top ten kept under the growth / literacy / digital weight sets | 9 / 9 / 7 of 10 | `outputs/part_c_results.txt` |
| 11 | Stable districts (in the top ten under all four weightings) | 6: 1123, 1130, 1146, 1148, 1150, 1225 | `outputs/part_c_results.txt` |
| 12 | States represented in the shortlist | 5 | `outputs/part_c_results.txt` (`top10_states_distinct`) |
| 13 | Internet values that were blank and filled with the mean | 14 of 246 | `outputs/part_a_results.txt` |

## Decision guidelines

1. **Read the ranking together with stability.** A stable district is a firm pick. A borderline district (1210, 1125, 1142, 1167) is a second-wave candidate that needs a field check first.
2. **A small gap is not a real difference.** The tenth and eleventh districts differ by only 0.8868 − 0.7915 = 0.0953. Never treat the rank-10 cut-off as a sharp line.
3. **Never recommend on one number alone.** A high score must be read with the district's stability and with income as a guardrail. A single criterion (for example growth) is never enough.
4. **Correlation is not causation.** High literacy or internet use going with high growth does not prove one causes the other, or that the brand will sell well there. Write "cause unknown" where a cause is asked for.
5. **Weights are a judgement.** Always say that the 0.40 / 0.30 / 0.30 weights are leadership's choice, not a result of the data.
