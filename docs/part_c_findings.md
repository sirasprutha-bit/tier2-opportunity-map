# Part C findings: the launch shortlist

All numbers come from `outputs/part_c_top10.csv` and `outputs/part_c_results.txt`.

**The score:** score = 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet, computed over the 107 Tier-2 districts. Income is left out because it overlaps with internet use (correlation 0.8077, Part B).

## (a) The ten shortlisted districts

| Rank | district_id | District | State | Score |
|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | 1150 | Surnagar | Kerala | 1.5521 |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 |
| 6 | 1148 | Devganj | Kerala | 1.1946 |
| 7 | 1210 | Bhaur | Odisha | 1.0724 |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | 1142 | Laknagar | Kerala | 0.9229 |
| 10 | 1167 | Ramwada | Punjab | 0.8868 |

## (b) Stable and borderline districts

The list was re-scored under three other weight sets. Each row shows how many of the base ten stayed in that set's top ten:

| Weight set | Districts kept |
|---|---|
| growth-heavy | 9 of 10 |
| literacy-heavy | 9 of 10 |
| digital-heavy | 7 of 10 |

**Stable districts (6):** 1123, 1130, 1146, 1148, 1150 and 1225 (`stable_in_all_four_count` = 6). They stay in the top ten under every weighting. They can go straight to launch planning: site visits, distributor talks and budget.

**Borderline districts (4):** 1210, 1125, 1142 and 1167. They are in the base top ten but drop out under at least one other weighting. They should be held as a second wave and checked on the ground before money is committed. The final choice among them depends on which criterion leadership values most.

## (c) The cut-off gap

The tenth district scores 0.8868 and the eleventh scores 0.7915. The gap is:

0.8868 − 0.7915 = 0.0953

That gap is small next to the spread of scores within the list (1.9207 at rank 1). So the line between rank 10 and rank 11 is not a natural break. A district just outside the list is nearly as attractive as Ramwada (1167).

## (d) State spread and its risk

The ten districts span 5 states (`top10_states_distinct` = 5). Kerala (4) and Tamil Nadu (3) together hold 7 of the 10 places.

The business risk is concentration. A regional problem in the south, such as a distributor failure, a local competitor or a flood season, would hit most of the launch at once. A south-heavy list also tells the brand little about how it would do in the north and east.

## (e) Caveats

- **The weights are a judgement, not a finding.** The 0.40 / 0.30 / 0.30 split reflects leadership's priorities. A different split changes up to 3 of the 10 districts (digital-heavy set: 7 of 10 kept).
- **Correlation is not causation.** A high-growth, high-literacy district is attractive on paper. Nothing in this data shows that these qualities will cause the brand's sales to grow there.
- **Data limitations.**
  - The values are simulated.
  - Growth comes from one census interval only.
  - Every indicator is a district average, which mixes towns with rural areas.
  - 14 internet values were filled with an average (`outputs/part_a_results.txt`).
