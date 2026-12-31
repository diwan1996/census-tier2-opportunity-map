
import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import drop_exact_duplicates, fmt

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

# STEP 11: State-level analysis
state_table = tier2.groupby("state").agg(
    districts=("district_id", "count"),
    mean_growth_pct=("growth_pct", "mean"),
    mean_literacy_pct=("literacy_pct", "mean"),
    mean_internet_pct=("internet_users_pct", "mean")
).reset_index()

state_table = state_table.sort_values(
    "mean_growth_pct", ascending=False
)

state_table.to_csv(
    "outputs/part_b_state_table.csv",
    index=False,
    float_format="%.4f"
)

# STEP 12: Top states
growth_row = state_table.loc[state_table["mean_growth_pct"].idxmax()]
literacy_row = state_table.loc[state_table["mean_literacy_pct"].idxmax()]
internet_row = state_table.loc[state_table["mean_internet_pct"].idxmax()]

# STEP 13: Correlation analysis
indicators = [
    "growth_pct",
    "literacy_pct",
    "internet_users_pct",
    "per_capita_income_inr"
]

corr = tier2[indicators].corr()

corr.to_csv(
    "outputs/part_b_correlation.csv",
    index_label="indicator",
    float_format="%.4f"
)

# STEP 14: Correlations above 0.70
pairs = []

for i in range(len(indicators)):
    for j in range(i + 1, len(indicators)):
        value = corr.iloc[i, j]

        if abs(value) > 0.70:
            pairs.append(
                f"{indicators[i]} & {indicators[j]}"
            )

pairs_text = "; ".join(pairs) if pairs else "none"

# STEP 15: Results
results = {
    "state_count_tier2": len(state_table),
    "top_state_by_growth": growth_row["state"],
    "top_state_growth_pct": growth_row["mean_growth_pct"],
    "top_state_by_literacy": literacy_row["state"],
    "top_state_literacy_pct": literacy_row["mean_literacy_pct"],
    "top_state_by_internet": internet_row["state"],
    "top_state_internet_pct": internet_row["mean_internet_pct"],
    "corr_growth_literacy": corr.loc["growth_pct", "literacy_pct"],
    "corr_growth_internet": corr.loc["growth_pct", "internet_users_pct"],
    "corr_literacy_internet": corr.loc["literacy_pct", "internet_users_pct"],
    "corr_internet_income": corr.loc["internet_users_pct", "per_capita_income_inr"],
    "corr_literacy_income": corr.loc["literacy_pct", "per_capita_income_inr"],
    "pairs_above_0_70": pairs_text,
    "pairs_above_0_70_count": len(pairs)
}

# STEP 16: Save results
with open("outputs/part_b_results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")

print("Part B completed successfully!")
print("Total Tier-2 Districts:", len(tier2))
print("State Count:", len(state_table))
print("Correlation Analysis Completed")

import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import drop_exact_duplicates, fmt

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

# STEP 11: State-level analysis
state_table = tier2.groupby("state").agg(
    districts=("district_id", "count"),
    mean_growth_pct=("growth_pct", "mean"),
    mean_literacy_pct=("literacy_pct", "mean"),
    mean_internet_pct=("internet_users_pct", "mean")
).reset_index()

state_table = state_table.sort_values(
    "mean_growth_pct", ascending=False
)

state_table.to_csv(
    "/content/outputs/part_b_state_table.csv",
    index=False,
    float_format="%.4f"
)

# STEP 12: Top states
growth_row = state_table.loc[state_table["mean_growth_pct"].idxmax()]
literacy_row = state_table.loc[state_table["mean_literacy_pct"].idxmax()]
internet_row = state_table.loc[state_table["mean_internet_pct"].idxmax()]

# STEP 13: Correlation analysis
indicators = [
    "growth_pct",
    "literacy_pct",
    "internet_users_pct",
    "per_capita_income_inr"
]

corr = tier2[indicators].corr()

corr.to_csv(
    "/content/outputs/part_b_correlation.csv",
    index_label="indicator",
    float_format="%.4f"
)

# STEP 14: Correlations above 0.70
pairs = []

for i in range(len(indicators)):
    for j in range(i + 1, len(indicators)):
        value = corr.iloc[i, j]

        if abs(value) > 0.70:
            pairs.append(
                f"{indicators[i]} & {indicators[j]}"
            )

pairs_text = "; ".join(pairs) if pairs else "none"

# STEP 15: Results
results = {
    "state_count_tier2": len(state_table),
    "top_state_by_growth": growth_row["state"],
    "top_state_growth_pct": growth_row["mean_growth_pct"],
    "top_state_by_literacy": literacy_row["state"],
    "top_state_literacy_pct": literacy_row["mean_literacy_pct"],
    "top_state_by_internet": internet_row["state"],
    "top_state_internet_pct": internet_row["mean_internet_pct"],
    "corr_growth_literacy": corr.loc["growth_pct", "literacy_pct"],
    "corr_growth_internet": corr.loc["growth_pct", "internet_users_pct"],
    "corr_literacy_internet": corr.loc["literacy_pct", "internet_users_pct"],
    "corr_internet_income": corr.loc["internet_users_pct", "per_capita_income_inr"],
    "corr_literacy_income": corr.loc["literacy_pct", "per_capita_income_inr"],
    "pairs_above_0_70": pairs_text,
    "pairs_above_0_70_count": len(pairs)
}

# STEP 16: Save results
with open("/content/outputs/part_b_results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")

print("Part B completed successfully!")
print("Total Tier-2 Districts:", len(tier2))
print("State Count:", len(state_table))
print("Correlation Analysis Completed")
