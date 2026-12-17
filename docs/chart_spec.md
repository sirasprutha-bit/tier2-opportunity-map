# Chart specification

Three charts that would carry the launch decision. None are drawn or submitted; each value table is copied from the named output file.

## Chart 1: Launch score of the ten shortlisted districts

- **Question:** Which districts make the shortlist, how far apart are they, and which are safe picks?
- **Type and rule:** Horizontal bar chart. The rule is **comparison** of one value across named items.
- **Axes:**
  - Y axis: district name with its id, in rank order, rank 1 at the top.
  - X axis: launch score, in standard-deviation units (the score has no other unit).
- **Baseline:** Zero. A bar's length must be proportional to its score, so the lie factor stays at 1. A baseline at, say, 0.8 would make Jainagar's bar look many times longer than Ramwada's when the real ratio is 1.9207 ÷ 0.8868 = 2.17.
- **Colour:** Hue for category only. Stable districts get one colour (blue) and borderline districts another (orange). This blue/orange pair is colour-blind friendly. No rainbow.
- **Values** (`outputs/part_c_top10.csv`; stability from `outputs/part_c_results.txt`):

| district_id | district | state | score | group |
|---|---|---|---|---|
| 1225 | Jainagar | West Bengal | 1.9207 | stable |
| 1130 | Jaigarh | Tamil Nadu | 1.5845 | stable |
| 1150 | Surnagar | Kerala | 1.5521 | stable |
| 1146 | Shivgarh | Kerala | 1.3984 | stable |
| 1123 | Devora | Tamil Nadu | 1.2279 | stable |
| 1148 | Devganj | Kerala | 1.1946 | stable |
| 1210 | Bhaur | Odisha | 1.0724 | borderline |
| 1125 | Lakpally | Tamil Nadu | 1.0523 | borderline |
| 1142 | Laknagar | Kerala | 0.9229 | borderline |
| 1167 | Ramwada | Punjab | 0.8868 | borderline |

## Chart 2: How the four indicators move together

- **Question:** Which indicators overlap so much that weighting both would double-count?
- **Type and rule:** Correlation heatmap, a 4 × 4 grid. The rule is **relationship** between pairs of variables.
- **Axes:** Both axes list the four indicators in the same order: growth_pct, literacy_pct, internet_users_pct, per_capita_income_inr. Each cell shows the correlation coefficient, which has no unit and runs from −1 to +1.
- **Baseline:** The colour scale is centred on 0, meaning no relationship. A scale centred anywhere else would make weak correlations look strong.
- **Colour:** Saturation for ordered magnitude. A diverging, colour-blind-friendly blue–orange scale: deeper colour means a stronger correlation, blue for negative and orange for positive. The one cell above 0.70 is outlined. No rainbow.
- **Values** (`outputs/part_b_correlation.csv`):

| indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
|---|---|---|---|---|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Chart 3: Mean growth of the Tier-2 pool by state

- **Question:** Which states have the fastest-growing Tier-2 districts on average?
- **Type and rule:** Vertical bar chart. The rule is **comparison** across states.
- **Axes:**
  - X axis: state, sorted from highest to lowest mean growth.
  - Y axis: mean population growth, in percent.
- **Baseline:** Zero. Every state's mean lies between 9.7468% and 15.7766%. A non-zero baseline (say 9%) would make Tamil Nadu's bar about nine times Bihar's, when the real ratio is 15.7766 ÷ 9.7468 = 1.62.
- **Colour:** One neutral hue for all bars, because the states are not ordered categories. The states that hold shortlisted districts (Tamil Nadu, Kerala, West Bengal, Odisha, Punjab) are shown in a stronger shade of that hue. No rainbow.
- **Values** (`outputs/part_b_state_table.csv`):

| state | districts | mean_growth_pct |
|---|---|---|
| Tamil Nadu | 9 | 15.7766 |
| Odisha | 9 | 13.3074 |
| West Bengal | 9 | 12.2599 |
| Madhya Pradesh | 8 | 11.7846 |
| Rajasthan | 9 | 11.0295 |
| Kerala | 9 | 10.8830 |
| Punjab | 9 | 10.7597 |
| Gujarat | 9 | 10.4663 |
| Uttar Pradesh | 9 | 9.9677 |
| Karnataka | 9 | 9.9246 |
| Maharashtra | 9 | 9.7517 |
| Bihar | 9 | 9.7468 |

## Dashboard layout

The three charts sit on one **tiled** dashboard:

- **Top left:** Chart 3, the state growth chart.
- **Right, full height:** Chart 1, the shortlist chart, the main view.
- **Bottom left:** Chart 2, the correlation heatmap, as the "why income is not weighted" reference.

Chart 3 acts as the filter. Clicking a state highlights that state's districts in Chart 1. The reader also gets one simple filter control: show **stable only**, **borderline only**, or **all ten**. A tiled layout is used rather than floating panels so that nothing covers the values and the dashboard prints cleanly.
