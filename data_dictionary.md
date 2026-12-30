
# Data Dictionary – Census India Tier-2 Opportunity Map

| Column | Meaning | Unit / Values | Data Quality Risk |
|---|---|---|---|
| district_id | Unique district identifier | Integer | Duplicate or unmatched IDs |
| state | State name | Text | Inconsistent spelling and spaces |
| district | District name | Text | Inconsistent naming |
| population_2011 | Population in 2011 | People | Missing or incorrect values |
| population_2021 | Population in 2021 | People | Zero population values |
| literacy_pct | Literacy percentage | Percentage | Values above 100 |
| city_tier | City classification | Tier-1, Tier-2, Tier-3 | Incorrect tier classification |
| per_capita_income_inr | Income per person | INR | Extreme or unrealistic values |
| internet_users_pct | Internet users percentage | Percentage | 14 blank values |
| smartphone_users_pct | Smartphone users percentage | Percentage | 11 blank values |
| online_shoppers_pct | Online shoppers percentage | Percentage | Missing or unrealistic values |
| digital_payment_pct | Digital payment usage percentage | Percentage | Missing or unrealistic values |

## Data Ownership

- Demographics columns: Demographics Data Team.
- Digital economy columns: Digital Economy Data Team.

## Cleaning Decisions

1. Exact duplicate demographic rows were removed.
2. State names were standardized.
3. Literacy values above 100 were replaced with the valid median.
4. Blank internet and smartphone values were replaced with their observed column means.
5. Economy and demographics data were inner joined using district_id.
6. Zero population_2021 rows were removed after joining.
