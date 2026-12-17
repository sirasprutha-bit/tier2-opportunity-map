import sys
sys.path.insert(0, ".")

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

SYNONYMS = {
    "m.p.": "Madhya Pradesh",
    "u.p.": "Uttar Pradesh",
    "tamilnadu": "Tamil Nadu",
    "w. bengal": "West Bengal",
}


def standardise_state(value):
    text = str(value).strip().lower()
    if text in SYNONYMS:
        return SYNONYMS[text]
    return text.title()


def clean():
    """Apply the pinned cleaning rules in order. Returns (results dict, cleaned table, Tier-2 pool)."""
    r = {}

    # Load both raw files
    demo = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")

    # Rule 1: duplicates (demographic table only)
    r["raw_demographic_rows"] = int(len(demo))
    demo = drop_exact_duplicates(demo)
    r["demographic_rows_after_dedupe"] = int(len(demo))
    r["duplicate_rows"] = r["raw_demographic_rows"] - r["demographic_rows_after_dedupe"]

    # Rule 2: count the defects (after dedupe, before any replacement)
    r["distinct_state_spellings_before"] = count_distinct(demo["state"])
    r["impossible_literacy"] = int((demo["literacy_pct"] > 100).sum())
    r["zero_population_2021"] = int((demo["population_2021"] == 0).sum())
    r["blank_internet"] = int(econ["internet_users_pct"].isna().sum())
    r["blank_smartphone"] = int(econ["smartphone_users_pct"].isna().sum())

    # Rule 3: standardise the state
    demo["state"] = demo["state"].map(standardise_state)
    r["distinct_state_after"] = count_distinct(demo["state"])

    # Rule 4: impossible literacy -> median of valid values (computed before replacing)
    median_valid = demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median()
    r["median_valid_literacy"] = float(median_valid)
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = median_valid

    # Rule 5: blank digital indicators -> means of non-blank values (computed before filling)
    mean_internet = econ["internet_users_pct"].mean()
    mean_smartphone = econ["smartphone_users_pct"].mean()
    r["mean_internet_observed"] = float(mean_internet)
    r["mean_smartphone_observed"] = float(mean_smartphone)
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_internet)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smartphone)

    # Rule 6: inner join
    r["economy_rows"] = int(len(econ))
    df = demo.merge(econ, on="district_id", how="inner")
    r["inner_merge_rows"] = int(len(df))
    r["economy_only_rows"] = r["economy_rows"] - r["inner_merge_rows"]

    # Rule 7: drop zero 2021 population
    df = df[df["population_2021"] > 0].copy()
    r["rows_after_dropping_zero_population"] = int(len(df))

    # Rule 8: derived growth column
    df["growth_pct"] = (df["population_2021"] - df["population_2011"]) / df["population_2011"] * 100

    # Tier counts (after rule 7)
    for tier in ["Tier-1", "Tier-2", "Tier-3"]:
        r["districts_" + tier.replace("-", "_")] = int((df["city_tier"] == tier).sum())

    # Rule 9: the Tier-2 pool
    pool = df[df["city_tier"] == "Tier-2"].copy()
    r["tier2_mean_growth_pct"] = float(pool["growth_pct"].mean())
    r["tier2_mean_literacy_pct"] = float(pool["literacy_pct"].mean())
    r["tier2_mean_internet_pct"] = float(pool["internet_users_pct"].mean())
    r["tier2_mean_income_inr"] = float(pool["per_capita_income_inr"].mean())

    return r, df, pool


KEY_ORDER = [
    "raw_demographic_rows", "duplicate_rows", "demographic_rows_after_dedupe",
    "distinct_state_spellings_before", "distinct_state_after", "impossible_literacy",
    "zero_population_2021", "median_valid_literacy", "blank_internet", "blank_smartphone",
    "mean_internet_observed", "mean_smartphone_observed", "economy_rows", "inner_merge_rows",
    "economy_only_rows", "rows_after_dropping_zero_population", "districts_Tier_1",
    "districts_Tier_2", "districts_Tier_3", "tier2_mean_growth_pct", "tier2_mean_literacy_pct",
    "tier2_mean_internet_pct", "tier2_mean_income_inr",
]


if __name__ == "__main__":
    import os
    os.makedirs("outputs", exist_ok=True)

    # Fingerprint
    demo_raw = load_csv("data/demographics_raw.csv")
    econ_raw = load_csv("data/digital_economy_raw.csv")
    lines = [
        "demographics_raw.csv rows = " + str(len(demo_raw)),
        "digital_economy_raw.csv rows = " + str(len(econ_raw)),
        "sum of population_2011 = " + str(int(demo_raw["population_2011"].sum())),
        "sum of per_capita_income_inr = " + str(int(econ_raw["per_capita_income_inr"].sum())),
    ]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")

    # Part A results
    results, _, _ = clean()
    with open("outputs/part_a_results.txt", "w") as f:
        for key in KEY_ORDER:
            f.write(key + " = " + fmt(results[key]) + "\n")

    print("\n".join(lines))
    print()
    with open("outputs/part_a_results.txt") as f:
        print(f.read())
