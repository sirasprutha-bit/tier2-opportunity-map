import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

from helpers import fmt, count_distinct
from part_a import clean

BASE = (0.40, 0.30, 0.30)
ALTERNATIVES = {
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50),
}


def zscore(series):
    return (series - series.mean()) / series.std()


def score(df, weights):
    w_growth, w_literacy, w_internet = weights
    return w_growth * df["z_growth"] + w_literacy * df["z_literacy"] + w_internet * df["z_internet"]


def build():
    """Returns (results dict, full ranked pool)."""
    _, _, pool = clean()

    # C.1 z-scores of the three criteria (income is not used)
    pool["z_growth"] = zscore(pool["growth_pct"])
    pool["z_literacy"] = zscore(pool["literacy_pct"])
    pool["z_internet"] = zscore(pool["internet_users_pct"])
    pool["score"] = score(pool, BASE)

    ranked = pool.sort_values(by="score", ascending=False)
    base_top10 = set(ranked["district_id"].head(10))

    r = {}
    for rank in [1, 2, 3, 10]:
        r["rank_%d_district_id" % rank] = int(ranked["district_id"].iloc[rank - 1])
        r["rank_%d_score" % rank] = float(ranked["score"].iloc[rank - 1])
    r["rank_11_score"] = float(ranked["score"].iloc[10])

    # C.2 stability under alternative weights
    stable = set(base_top10)
    for name, weights in ALTERNATIVES.items():
        alt = pool.copy()
        alt["alt_score"] = score(alt, weights)
        alt_top10 = set(alt.sort_values(by="alt_score", ascending=False)["district_id"].head(10))
        r["overlap_with_base_" + name] = int(len(base_top10 & alt_top10))
        stable = stable & alt_top10

    r["stable_in_all_four_count"] = int(len(stable))
    r["stable_in_all_four_ids"] = "; ".join(str(i) for i in sorted(stable)) if stable else "none"
    r["top10_states_distinct"] = count_distinct(ranked["state"].head(10))

    return r, ranked


KEY_ORDER = [
    "rank_1_district_id", "rank_1_score", "rank_2_district_id", "rank_2_score",
    "rank_3_district_id", "rank_3_score", "rank_10_district_id", "rank_10_score", "rank_11_score",
    "overlap_with_base_growth", "overlap_with_base_literacy", "overlap_with_base_digital",
    "stable_in_all_four_count", "stable_in_all_four_ids", "top10_states_distinct",
]


if __name__ == "__main__":
    import os
    os.makedirs("outputs", exist_ok=True)

    results, ranked = build()
    cols = ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]
    ranked[cols].head(10).to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")

    with open("outputs/part_c_results.txt", "w") as f:
        for key in KEY_ORDER:
            f.write(key + " = " + fmt(results[key]) + "\n")

    with open("outputs/part_c_results.txt") as f:
        print(f.read())
