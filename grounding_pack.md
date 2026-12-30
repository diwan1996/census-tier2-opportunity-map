# Grounding Pack – Tier-2 District Opportunity

## 1. Grounding Data

The assistant must treat the following project results as the authoritative facts.

| No. | Fact | Value | Source File |
|---|---|---|---|
| 1 | Raw demographic rows | 248 | outputs/part_a_results.txt |
| 2 | Demographic duplicate rows | 12 | outputs/part_a_results.txt |
| 3 | Demographic rows after deduplication | 236 | outputs/part_a_results.txt |
| 4 | Tier-1 districts | 12 | outputs/part_a_results.txt |
| 5 | Tier-2 districts | 107 | outputs/part_a_results.txt |
| 6 | Tier-3 districts | 115 | outputs/part_a_results.txt |
| 7 | Tier-2 mean population growth | 11.3003% | outputs/part_a_results.txt |
| 8 | Tier-2 mean literacy | 75.5271% | outputs/part_a_results.txt |
| 9 | Tier-2 mean internet usage | 27.3951% | outputs/part_a_results.txt |
| 10 | Tier-2 mean per-capita income | INR 85,338.1682 | outputs/part_a_results.txt |
| 11 | Correlation between internet usage and income | 0.8077 | outputs/part_b_correlation.csv |
| 12 | Highest state mean growth | Tamil Nadu: 15.7766% | outputs/part_b_results.txt |
| 13 | Highest state mean literacy | Tamil Nadu: 81.8444% | outputs/part_b_results.txt |
| 14 | Highest state mean internet usage | Kerala: 46.9667% | outputs/part_b_results.txt |
| 15 | Base scoring weights | Growth 40%, Literacy 30%, Internet 30% | code/part_c.py |
| 16 | Top-ranked district | Jainagar, West Bengal, score 1.9207 | outputs/part_c_top10.csv |
| 17 | Second-ranked district | Jaigarh, Tamil Nadu, score 1.5845 | outputs/part_c_top10.csv |
| 18 | Third-ranked district | Surnagar, Kerala, score 1.5521 | outputs/part_c_top10.csv |
| 19 | Top 10 districts represent | 5 states | outputs/part_c_results.txt |
| 20 | Districts stable in all four models | 6 | outputs/part_c_results.txt |
| 21 | Stable district IDs | 1123, 1130, 1146, 1148, 1150, 1225 | outputs/part_c_results.txt |
| 22 | Top 10 overlap with growth-focused model | 9 out of 10 | outputs/part_c_results.txt |
| 23 | Top 10 overlap with literacy-focused model | 9 out of 10 | outputs/part_c_results.txt |
| 24 | Top 10 overlap with digital-focused model | 7 out of 10 | outputs/part_c_results.txt |

## 2. Decision Guidelines

1. Use the base scoring model as the primary ranking, not as proof of commercial success.
2. Treat districts appearing in all four tested models as relatively robust candidates, not guaranteed safe launch locations.
3. Consider the correlation of 0.8077 between internet usage and income. Do not double-count income as a separate score indicator.
4. A small score gap near the Top 10 cut-off means the next-ranked district may also deserve review.
5. Validate consumer demand, competition, purchasing power, logistics and operating costs before recommending an actual launch.
6. Correlation does not establish causation. If the data cannot establish a cause, state "cause unknown".

## 3. Data Limitations

- The district-level data is synthetic and constructed for this exercise.
- The district names and indicators do not describe verified real-world locations.
- Z-scores show relative standing within this dataset, not absolute market size.
- The rankings depend on the selected indicators and weighting assumptions.
- No real consumer demand or commercial sales data is available.

The assistant must not present these results as verified real-world market opportunities.
