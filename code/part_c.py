
import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import drop_exact_duplicates, fmt, count_distinct

os.makedirs("outputs", exist_ok=True)

# STEP 1: Load datasets
demo = pd.read_csv("data/demographics_raw.csv")
econ = pd.read_csv(
    "data/digital_economy_raw.csv",
    keep_default_na=False
)

# STEP 2: Remove duplicates
demo = drop_exact_duplicates(demo)

# STEP 3: Standardize state names
state_map = {
    "m.p.": "Madhya Pradesh",
    "u.p.": "Uttar Pradesh",
    "tamilnadu": "Tamil Nadu",
    "w. bengal": "West Bengal"
}

def clean_state(value):
    value = value.strip().lower()
    return state_map.get(value, value.title())

demo["state"] = demo["state"].apply(clean_state)

# STEP 4: Fix impossible literacy values
demo["literacy_pct"] = pd.to_numeric(demo["literacy_pct"])

valid_median = demo.loc[
    demo["literacy_pct"] <= 100, "literacy_pct"
].median()

demo.loc[
    demo["literacy_pct"] > 100,
    "literacy_pct"
] = valid_median

# STEP 5: Convert economy columns
for col in [
    "per_capita_income_inr",
    "internet_users_pct",
    "smartphone_users_pct"
]:
    econ[col] = pd.to_numeric(econ[col], errors="coerce")

# STEP 6: Fill missing values
internet_mean = econ["internet_users_pct"].mean()
smartphone_mean = econ["smartphone_users_pct"].mean()

econ["internet_users_pct"] = econ[
    "internet_users_pct"
].fillna(internet_mean)

econ["smartphone_users_pct"] = econ[
    "smartphone_users_pct"
].fillna(smartphone_mean)

# STEP 7: Merge datasets
df = pd.merge(demo, econ, on="district_id", how="inner")

# STEP 8: Remove zero population
df = df[df["population_2021"] > 0].copy()

# STEP 9: Calculate population growth
df["growth_pct"] = (
    (df["population_2021"] - df["population_2011"])
    / df["population_2011"] * 100
)

# STEP 10: Select Tier-2 districts
tier2 = df[df["city_tier"] == "Tier-2"].copy()

# STEP 11: Calculate Z-Scores
tier2["z_growth"] = (
    tier2["growth_pct"] - tier2["growth_pct"].mean()
) / tier2["growth_pct"].std()

tier2["z_literacy"] = (
    tier2["literacy_pct"] - tier2["literacy_pct"].mean()
) / tier2["literacy_pct"].std()

tier2["z_internet"] = (
    tier2["internet_users_pct"]
    - tier2["internet_users_pct"].mean()
) / tier2["internet_users_pct"].std()

# STEP 12: Base score (40%, 30%, 30%)
tier2["score"] = (
    0.40 * tier2["z_growth"]
    + 0.30 * tier2["z_literacy"]
    + 0.30 * tier2["z_internet"]
)

# STEP 13: Sort and save Top 10
base_ranked = tier2.sort_values(
    "score", ascending=False
).reset_index(drop=True)

output_columns = [
    "district_id",
    "state",
    "district",
    "z_growth",
    "z_literacy",
    "z_internet",
    "score"
]

base_top10 = base_ranked.head(10)[output_columns].copy()

base_top10.to_csv(
    "outputs/part_c_top10.csv",
    index=False,
    float_format="%.4f"
)

# STEP 14: Alternative weight models
weight_sets = {
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50)
}

base_ids = set(base_top10["district_id"])
overlaps = {}

for name, weights in weight_sets.items():
    wg, wl, wi = weights
    alternative = tier2.copy()

    alternative["alternative_score"] = (
        wg * alternative["z_growth"]
        + wl * alternative["z_literacy"]
        + wi * alternative["z_internet"]
    )

    alternative = alternative.sort_values(
        "alternative_score", ascending=False
    )

    alternative_top10 = set(
        alternative.head(10)["district_id"]
    )

    overlaps[name] = len(base_ids.intersection(alternative_top10))

# STEP 15: Find stable districts
stable_ids = base_ids.copy()

for name, weights in weight_sets.items():
    wg, wl, wi = weights
    alternative = tier2.copy()

    alternative["alternative_score"] = (
        wg * alternative["z_growth"]
        + wl * alternative["z_literacy"]
        + wi * alternative["z_internet"]
    )

    alternative = alternative.sort_values(
        "alternative_score", ascending=False
    )

    alternative_top10 = set(
        alternative.head(10)["district_id"]
    )

    stable_ids = stable_ids.intersection(alternative_top10)

stable_list = sorted(stable_ids)

stable_text = (
    "; ".join(str(x) for x in stable_list)
    if stable_list else "none"
)

# STEP 16: Prepare results
results = {
    "rank_1_district_id": base_ranked.iloc[0]["district_id"],
    "rank_1_score": base_ranked.iloc[0]["score"],
    "rank_2_district_id": base_ranked.iloc[1]["district_id"],
    "rank_2_score": base_ranked.iloc[1]["score"],
    "rank_3_district_id": base_ranked.iloc[2]["district_id"],
    "rank_3_score": base_ranked.iloc[2]["score"],
    "rank_10_district_id": base_ranked.iloc[9]["district_id"],
    "rank_10_score": base_ranked.iloc[9]["score"],
    "rank_11_score": base_ranked.iloc[10]["score"],
    "overlap_with_base_growth": overlaps["growth"],
    "overlap_with_base_literacy": overlaps["literacy"],
    "overlap_with_base_digital": overlaps["digital"],
    "stable_in_all_four_count": len(stable_list),
    "stable_in_all_four_ids": stable_text,
    "top10_states_distinct": count_distinct(base_top10["state"])
}

# STEP 17: Save results
with open("outputs/part_c_results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")

# STEP 18: Save sensitivity analysis
sensitivity_rows = []

for name, weights in weight_sets.items():
    wg, wl, wi = weights
    alternative = tier2.copy()

    alternative["alternative_score"] = (
        wg * alternative["z_growth"]
        + wl * alternative["z_literacy"]
        + wi * alternative["z_internet"]
    )

    alternative = alternative.sort_values(
        "alternative_score", ascending=False
    )

    alternative_top10 = alternative.head(10)

    sensitivity_rows.append({
        "model": name,
        "growth_weight": wg,
        "literacy_weight": wl,
        "internet_weight": wi,
        "top10_district_ids": "; ".join(
            alternative_top10["district_id"].astype(str)
        )
    })

sensitivity_df = pd.DataFrame(sensitivity_rows)

sensitivity_df.to_csv(
    "outputs/part_c_sensitivity.csv",
    index=False
)

print("Part C completed successfully!")
print("Total Tier-2 Districts:", len(tier2))
print("Top 10 Districts:", len(base_top10))
print("Alternative Models:", len(weight_sets))
print("Stable Districts:", len(stable_list))

import sys
sys.path.insert(0, "/content")

import os
import pandas as pd
from helpers import drop_exact_duplicates, fmt, count_distinct

os.makedirs("/content/outputs", exist_ok=True)

# STEP 1: Load datasets
demo = pd.read_csv("/content/data/demographics_raw.csv")
econ = pd.read_csv(
    "/content/data/digital_economy_raw.csv",
    keep_default_na=False
)

# STEP 2: Remove duplicates
demo = drop_exact_duplicates(demo)

# STEP 3: Standardize state names
state_map = {
    "m.p.": "Madhya Pradesh",
    "u.p.": "Uttar Pradesh",
    "tamilnadu": "Tamil Nadu",
    "w. bengal": "West Bengal"
}

def clean_state(value):
    value = value.strip().lower()
    return state_map.get(value, value.title())

demo["state"] = demo["state"].apply(clean_state)

# STEP 4: Fix impossible literacy values
demo["literacy_pct"] = pd.to_numeric(demo["literacy_pct"])

valid_median = demo.loc[
    demo["literacy_pct"] <= 100, "literacy_pct"
].median()

demo.loc[
    demo["literacy_pct"] > 100, "literacy_pct"
] = valid_median

# STEP 5: Convert economy columns
for col in [
    "per_capita_income_inr",
    "internet_users_pct",
    "smartphone_users_pct"
]:
    econ[col] = pd.to_numeric(econ[col], errors="coerce")

# STEP 6: Fill missing values
internet_mean = econ["internet_users_pct"].mean()
smartphone_mean = econ["smartphone_users_pct"].mean()

econ["internet_users_pct"] = econ[
    "internet_users_pct"
].fillna(internet_mean)

econ["smartphone_users_pct"] = econ[
    "smartphone_users_pct"
].fillna(smartphone_mean)

# STEP 7: Merge datasets
df = pd.merge(demo, econ, on="district_id", how="inner")

# STEP 8: Remove zero population
df = df[df["population_2021"] > 0].copy()

# STEP 9: Calculate population growth
df["growth_pct"] = (
    (df["population_2021"] - df["population_2011"])
    / df["population_2011"] * 100
)

# STEP 10: Select Tier-2 districts
tier2 = df[df["city_tier"] == "Tier-2"].copy()

# STEP 11: Calculate Z-Scores
indicators = [
    "growth_pct",
    "literacy_pct",
    "internet_users_pct"
]

tier2["z_growth"] = (
    tier2["growth_pct"] - tier2["growth_pct"].mean()
) / tier2["growth_pct"].std()

tier2["z_literacy"] = (
    tier2["literacy_pct"] - tier2["literacy_pct"].mean()
) / tier2["literacy_pct"].std()

tier2["z_internet"] = (
    tier2["internet_users_pct"]
    - tier2["internet_users_pct"].mean()
) / tier2["internet_users_pct"].std()

# STEP 12: Base score (40%, 30%, 30%)
tier2["score"] = (
    0.40 * tier2["z_growth"]
    + 0.30 * tier2["z_literacy"]
    + 0.30 * tier2["z_internet"]
)

# STEP 13: Sort and save Top 10
base_ranked = tier2.sort_values(
    "score", ascending=False
).reset_index(drop=True)

output_columns = [
    "district_id",
    "state",
    "district",
    "z_growth",
    "z_literacy",
    "z_internet",
    "score"
]

base_top10 = base_ranked.head(10)[output_columns].copy()

base_top10.to_csv(
    "/content/outputs/part_c_top10.csv",
    index=False,
    float_format="%.4f"
)

# STEP 14: Alternative weight models
weight_sets = {
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50)
}

base_ids = set(base_top10["district_id"])
overlaps = {}

for name, weights in weight_sets.items():

    wg, wl, wi = weights

    alternative = tier2.copy()

    alternative["alternative_score"] = (
        wg * alternative["z_growth"]
        + wl * alternative["z_literacy"]
        + wi * alternative["z_internet"]
    )

    alternative = alternative.sort_values(
        "alternative_score", ascending=False
    )

    alternative_top10 = set(
        alternative.head(10)["district_id"]
    )

    overlaps[name] = len(base_ids.intersection(alternative_top10))

# STEP 15: Find stable districts
stable_ids = base_ids.copy()

for name, weights in weight_sets.items():

    wg, wl, wi = weights

    alternative = tier2.copy()

    alternative["alternative_score"] = (
        wg * alternative["z_growth"]
        + wl * alternative["z_literacy"]
        + wi * alternative["z_internet"]
    )

    alternative = alternative.sort_values(
        "alternative_score", ascending=False
    )

    alternative_top10 = set(
        alternative.head(10)["district_id"]
    )

    stable_ids = stable_ids.intersection(alternative_top10)

stable_list = sorted(stable_ids)

stable_text = (
    "; ".join(str(x) for x in stable_list)
    if stable_list else "none"
)

# STEP 16: Prepare results
results = {
    "rank_1_district_id": base_ranked.iloc[0]["district_id"],
    "rank_1_score": base_ranked.iloc[0]["score"],
    "rank_2_district_id": base_ranked.iloc[1]["district_id"],
    "rank_2_score": base_ranked.iloc[1]["score"],
    "rank_3_district_id": base_ranked.iloc[2]["district_id"],
    "rank_3_score": base_ranked.iloc[2]["score"],
    "rank_10_district_id": base_ranked.iloc[9]["district_id"],
    "rank_10_score": base_ranked.iloc[9]["score"],
    "rank_11_score": base_ranked.iloc[10]["score"],
    "overlap_with_base_growth": overlaps["growth"],
    "overlap_with_base_literacy": overlaps["literacy"],
    "overlap_with_base_digital": overlaps["digital"],
    "stable_in_all_four_count": len(stable_list),
    "stable_in_all_four_ids": stable_text,
    "top10_states_distinct": count_distinct(base_top10["state"])
}

# STEP 17: Save results
with open("/content/outputs/part_c_results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")



# STEP 18: Save sensitivity analysis

sensitivity_rows = []

for name, weights in weight_sets.items():
    wg, wl, wi = weights

    alternative = tier2.copy()
    alternative["alternative_score"] = (
        wg * alternative["z_growth"]
        + wl * alternative["z_literacy"]
        + wi * alternative["z_internet"]
    )

    alternative = alternative.sort_values(
        "alternative_score", ascending=False
    )

    alternative_top10 = alternative.head(10)

    sensitivity_rows.append({
        "model": name,
        "growth_weight": wg,
        "literacy_weight": wl,
        "internet_weight": wi,
        "top10_district_ids": "; ".join(
            alternative_top10["district_id"].astype(str)
        )
    })

sensitivity_df = pd.DataFrame(sensitivity_rows)

sensitivity_df.to_csv(
    "/content/outputs/part_c_sensitivity.csv",
    index=False
)

print("Part C script created successfully!")
print("Total Tier-2 Districts:", len(tier2))
print("Top 10 Districts:", len(base_top10))
print("Alternative Models:", len(weight_sets))
