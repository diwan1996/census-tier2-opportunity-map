
# KPI Tree – Census India Tier-2 Opportunity Map

## North Star Metric

Top 10 Tier-2 districts average weighted opportunity score.

## Main Drivers

1. Population Growth – Weight 40%
2. Literacy Rate – Weight 30%
3. Internet Users – Weight 30%

## Score Formula

Opportunity Score =
(0.40 × Z-score of Growth)
+ (0.30 × Z-score of Literacy)
+ (0.30 × Z-score of Internet)

## Guardrail Metrics

1. Average Per Capita Income
2. Missing Internet Data Imputation Rate
3. Economy-only Records
4. Districts Removed Due to Zero Population

## Metric Classification

- Descriptive: Population growth, literacy, internet usage and income.
- Predictive: None. This project does not build a forecasting model.
- Prescriptive: Ranking the top 10 districts using weighted scores.

## Important Limitation

A higher Tier-2 average does not automatically mean a higher opportunity score because district indicators are standardized using Z-scores.
