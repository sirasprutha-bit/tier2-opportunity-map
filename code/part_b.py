import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from helpers import fmt
from part_a import clean

INDICATORS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]


def build():
    """Returns (results dict, state table, correlation matrix)."""
    _, _, pool = clean()
    r = {}

    # B.1 state-level view of the Tier-2 pool
    g = pool.groupby("state")
    table = pd.DataFrame({
        "districts": g["district_id"].count(),
        "mean_growth_pct": g["growth_pct"].mean(),
        "mean_literacy_pct": g["literacy_pct"].mean(),
        "mean_internet_pct": g["internet_users_pct"].mean(),
    })
    table = table.sort_values(by="mean_growth_pct", ascending=False)

    r["state_count_tier2"] = int(len(table))

    r["top_state_by_growth"] = table.index[0]
    r["top_state_growth_pct"] = float(table["mean_growth_pct"].iloc[0])

    by_lit = table.sort_values(by="mean_literacy_pct", ascending=False)
    r["top_state_by_literacy"] = by_lit.index[0]
    r["top_state_literacy_pct"] = float(by_lit["mean_literacy_pct"].iloc[0])

    by_net = table.sort_values(by="mean_internet_pct", ascending=False)
    r["top_state_by_internet"] = by_net.index[0]
    r["top_state_internet_pct"] = float(by_net["mean_internet_pct"].iloc[0])

    # B.2 correlation matrix of the four indicators
    corr = pool[INDICATORS].corr()
    r["corr_growth_literacy"] = float(corr.loc["growth_pct", "literacy_pct"])
    r["corr_growth_internet"] = float(corr.loc["growth_pct", "internet_users_pct"])
    r["corr_literacy_internet"] = float(corr.loc["literacy_pct", "internet_users_pct"])
    r["corr_internet_income"] = float(corr.loc["internet_users_pct", "per_capita_income_inr"])
    r["corr_literacy_income"] = float(corr.loc["literacy_pct", "per_capita_income_inr"])

    pairs = []
    for i in range(len(INDICATORS)):
        for j in range(i + 1, len(INDICATORS)):
            a, b = INDICATORS[i], INDICATORS[j]
            if abs(corr.loc[a, b]) > 0.70:
                pairs.append(a + " & " + b)
    r["pairs_above_0_70"] = "; ".join(pairs) if pairs else "none"
    r["pairs_above_0_70_count"] = int(len(pairs))

    return r, table, corr


KEY_ORDER = [
    "state_count_tier2", "top_state_by_growth", "top_state_growth_pct", "top_state_by_literacy",
    "top_state_literacy_pct", "top_state_by_internet", "top_state_internet_pct",
    "corr_growth_literacy", "corr_growth_internet", "corr_literacy_internet",
    "corr_internet_income", "corr_literacy_income", "pairs_above_0_70", "pairs_above_0_70_count",
]


if __name__ == "__main__":
    import os
    os.makedirs("outputs", exist_ok=True)

    results, table, corr = build()
    table.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")

    with open("outputs/part_b_results.txt", "w") as f:
        for key in KEY_ORDER:
            f.write(key + " = " + fmt(results[key]) + "\n")

    with open("outputs/part_b_results.txt") as f:
        print(f.read())
