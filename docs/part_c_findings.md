
# Part C: Opportunity Scoring and Ranking

## 1. Scoring Methodology

The project evaluates 107 Tier-2 districts using three indicators:

- Population Growth: 40%
- Literacy: 30%
- Internet Usage: 30%

Each indicator was standardized using a Z-score.

The base opportunity score is calculated as:

Score = (0.40 × Z-Growth) + (0.30 × Z-Literacy) + (0.30 × Z-Internet)

Per capita income was excluded as a separate scoring indicator because Part B identified a strong correlation of 0.8077 between internet usage and income.

## 2. Top 10 Districts

| Rank | District ID | State | District | Score |
|---|---:|---|---|---:|
| 1 | 1225 | West Bengal | Jainagar | 1.9207 |
| 2 | 1130 | Tamil Nadu | Jaigarh | 1.5845 |
| 3 | 1150 | Kerala | Surnagar | 1.5521 |
| 4 | 1146 | Kerala | Shivgarh | 1.3984 |
| 5 | 1123 | Tamil Nadu | Devora | 1.2279 |
| 6 | 1148 | Kerala | Devganj | 1.1946 |
| 7 | 1210 | Odisha | Bhaur | 1.0724 |
| 8 | 1125 | Tamil Nadu | Lakpally | 1.0523 |
| 9 | 1142 | Kerala | Laknagar | 0.9229 |
| 10 | 1167 | Punjab | Ramwada | 0.8868 |

Jainagar ranks first with an opportunity score of 1.9207.

The selected Top 10 districts represent five different states.

## 3. Sensitivity Analysis

Three alternative weighting models were tested.

| Model | Growth | Literacy | Internet |
|---|---:|---:|---:|
| Growth Focus | 60% | 20% | 20% |
| Literacy Focus | 20% | 50% | 30% |
| Digital Focus | 25% | 25% | 50% |

Top 10 overlap with the base model:

- Growth-focused model: 9 out of 10.
- Literacy-focused model: 9 out of 10.
- Digital-focused model: 7 out of 10.

Six districts remain in the Top 10 under all four models:

- District ID 1123
- District ID 1130
- District ID 1146
- District ID 1148
- District ID 1150
- District ID 1225

These six districts are relatively robust candidates under the tested weighting assumptions.

## 4. Ranking Cut-off and Stability

The Rank 10 score is 0.8868.

The Rank 11 score is 0.7915.

The difference is 0.0953.

This relatively small gap suggests that the boundary between the Top 10 and the next district is not very strong. The 11th-ranked district should also be considered for further evaluation.

## 5. Weighting Decision

The base model gives equal emphasis to literacy and internet usage, while population growth receives a slightly higher weight.

The alternative models show that rankings are sensitive to the selected priorities, particularly when internet usage receives a higher weight.

The six stable districts provide a stronger shortlist than relying only on one ranking model.

## 6. Business Interpretation

The Top 10 districts are potential candidates for further business opportunity research.

A business should not select a district based only on its composite score. Actual consumer demand, competition, household purchasing power, logistics, operating costs, and e-commerce adoption should also be investigated.

## 7. Limitations

- District averages do not represent every household or individual consumer.
- Z-scores show relative standing within this dataset, not absolute market size.
- Correlation does not establish causation.
- The results depend on the selected indicators and weights.
- The analysis uses synthetic or constructed district-level data, so rankings should not be treated as verified real-world market opportunities.

Further validation with reliable household-level, consumer spending, and market demand data is required before making an investment decision.
