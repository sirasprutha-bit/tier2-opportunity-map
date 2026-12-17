# Part B findings

All numbers come from `outputs/part_b_results.txt`, `outputs/part_b_state_table.csv` and `outputs/part_b_correlation.csv`. They describe the Tier-2 pool of 107 districts across 12 states (`state_count_tier2` = 12).

## (a) Top states, and whether one state dominates

- **Growth:** Tamil Nadu leads with a mean growth of 15.7766%.
- **Literacy:** Tamil Nadu leads again, with a mean literacy of 81.8444%.
- **Internet use:** Kerala leads with 46.9667%. Tamil Nadu is only at 33.1392% on this measure.

Tamil Nadu tops two of the three criteria, but no single state leads on all three. Kerala has the highest internet use but only mid-table growth (10.8830%). Its literacy (81.6444%) is almost level with Tamil Nadu's: 81.8444 − 81.6444 = 0.2000 points. So the shortlist is unlikely to come from one state alone. Each state mean is also based on only 8 or 9 districts, so one strong district can lift a state's mean.

## (b) The overlapping pair and the weighting decision

One pair is above the 0.70 warning level: `internet_users_pct & per_capita_income_inr`, with a correlation of 0.8077 (`pairs_above_0_70_count` = 1).

**Decision:** income gets **no** weight in the score. Internet use stays as a criterion because it is one of the three criteria leadership asked for. Income is kept only as a guardrail to watch.

If both were weighted, the same underlying quality would be counted twice. Districts that are strong on internet use (and therefore usually on income too) would get a double reward. The other criteria, growth and literacy, would count for less than their stated weights suggest.

## (c) Indicators that are close to independent

Growth is nearly unrelated to the other indicators:

- growth and internet: −0.0237
- growth and income: 0.0356
- growth and literacy: 0.1664

Literacy and internet are moderately related (0.4018), but well below 0.70.

Because these correlations are low, each criterion adds information the others do not carry. A district's growth score says something its literacy or internet score cannot. That is what makes them useful as separate criteria in one weighted score.

## (d) A lurking variable

Urbanisation (or the level of local infrastructure, such as schools and network coverage that come with towns) could raise both literacy and internet use at the same time. That would produce the 0.4018 correlation without literacy itself causing internet use. The data shows correlation, not causation.

## (e) Limitation of district averages

A district average mixes the town where a brand would actually sell with the surrounding rural population. Two districts with the same average internet use (for example, near the Tier-2 mean of 27.3951% from `outputs/part_a_results.txt`) can differ greatly in how many reachable urban shoppers they have. So the averages are only a rough stand-in for the customers a launch would reach.
