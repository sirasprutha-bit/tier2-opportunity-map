# Verification log

Each claim from the guided reply (`agent/run_1.md`) is checked against my own committed outputs.

## Claims checked

| # | Claim in the guided reply | Checked against (file and value) | Verdict |
|---|---|---|---|
| 1 | The shortlist is drawn from a 107-district pool and spans 5 states | `outputs/part_a_results.txt`: `districts_Tier_2` = 107; `outputs/part_c_results.txt`: `top10_states_distinct` = 5 | supported |
| 2 | Rank 1 is 1225 Jainagar, West Bengal, score 1.9207, and rank 10 is 1167 Ramwada, Punjab, score 0.8868 | `outputs/part_c_top10.csv`: row 1 = 1225, Jainagar, West Bengal, 1.9207; row 10 = 1167, Ramwada, Punjab, 0.8868 (all ten rows of the reply's table match the file) | supported |
| 3 | Six districts (1225, 1130, 1150, 1146, 1123, 1148) are stable under all four weightings | `outputs/part_c_results.txt`: `stable_in_all_four_count` = 6; `stable_in_all_four_ids` = 1123; 1130; 1146; 1148; 1150; 1225 | supported |
| 4 | 9 of 10 remain under the growth and literacy sets, 7 of 10 under the digital set | `outputs/part_c_results.txt`: `overlap_with_base_growth` = 9, `overlap_with_base_literacy` = 9, `overlap_with_base_digital` = 7 | supported |
| 5 | The rank-10 and rank-11 scores differ by 0.8868 − 0.7915 = 0.0953 | `outputs/part_c_results.txt`: `rank_10_score` = 0.8868, `rank_11_score` = 0.7915; 0.8868 − 0.7915 = 0.0953 | supported |
| 6 | Income gets no weight because its correlation with internet use is 0.8077 | `outputs/part_b_results.txt`: `corr_internet_income` = 0.8077; `pairs_above_0_70` = internet_users_pct & per_capita_income_inr | supported |
| 7 | The Tier-2 mean income is INR 85,338.1682 | `outputs/part_a_results.txt`: `tier2_mean_income_inr` = 85338.1682 | supported |
| 8 | 14 of 246 internet values were blank and filled with the mean | `outputs/part_a_results.txt`: `blank_internet` = 14, `economy_rows` = 246 | supported |

## Defects found

1. **Invented places (baseline run).** The baseline reply recommends real cities such as Chandigarh, Lucknow, Jaipur and Nagpur. None of them is in my data: the Tier-2 pool in `outputs/part_c_top10.csv` and `outputs/part_b_state_table.csv` contains only synthetic districts in 12 states, and "Chandigarh (UT)" is not one of those states. Its shortlist cannot be checked against any committed output.
2. **Invented numbers (baseline run).** The baseline reply quotes figures that appear nowhere in my outputs or grounding pack: "nearly 66% of new D2C orders in FY26", "5.9 million sq. ft. of Grade-A retail space" and "112 brands across 5.6M sq. ft.".
3. **Unsupported stability labels (baseline run).** The baseline reply labels six cities "Safe (Rank-Stable)" without stating any weights or re-scoring under alternative weights. The label is asserted, not computed. My own stability check (`outputs/part_c_results.txt`) required re-scoring under three weight sets.
4. **Recommendation without the income guardrail (guided run).** The guided reply presents the six stable districts as firm picks without checking their purchasing power. Decision guideline 3 in `agent/grounding_pack.md` says income must be read as a guardrail. The pack gives only the Tier-2 mean income (INR 85,338.1682), not each shortlisted district's income, so the reply could not apply the guideline. This is a gap in my grounding pack rather than an invented number, but it means the recommendation is not fully supported.

## Baseline versus guided

The grounding pack changed the answer from a list of real, unverifiable cities with invented market statistics into a shortlist whose every number matches my committed outputs. It also made the assistant follow the decision rules: it split stable from borderline districts, showed the arithmetic of the cut-off gap, and wrote "cause unknown" instead of claiming a cause. It did not make the assistant notice what the pack left out, such as district-level income, so a human still has to check that the recommendation covers every guardrail.
