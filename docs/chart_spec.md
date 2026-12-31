# Chart Specification – Tier-2 Opportunity Dashboard

## Chart 1: Top 10 District Opportunity Scores

**Question:** Which ten districts have the highest composite opportunity scores?

**Chart type:** Horizontal bar chart.

**Rule:** Comparison.

**X-axis:** Composite opportunity score (unitless z-score).

**Y-axis:** District name and state.

**Baseline:** Start the score axis at zero because the chart compares positive composite scores. A zero baseline prevents exaggerating differences in bar lengths.

**Lie factor:** Keep the axis scale consistent and do not truncate the zero baseline.

**Colour usage:** Use one colour for all districts, with a colour-blind-friendly palette. Do not use rainbow colours.

**Data table:**

| Rank | District | State | Score |
|---|---|---|---:|
| 1 | Jainagar | West Bengal | 1.9207 |
| 2 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | Surnagar | Kerala | 1.5521 |
| 4 | Shivgarh | Kerala | 1.3984 |
| 5 | Devora | Tamil Nadu | 1.2279 |
| 6 | Devganj | Kerala | 1.1946 |
| 7 | Bhaur | Odisha | 1.0724 |
| 8 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | Laknagar | Kerala | 0.9229 |
| 10 | Ramwada | Punjab | 0.8868 |

**Source:** outputs/part_c_top10.csv

## Chart 2: Correlation Between Business Indicators

**Question:** How strongly are growth, literacy, internet usage and income related?

**Chart type:** Correlation heatmap.

**Rule:** Relationship.

**X-axis:** Business indicators.

**Y-axis:** Business indicators.

**Cell value:** Pearson correlation coefficient (unitless, ranging from -1 to +1).

**Baseline:** Zero is the neutral point. Use a diverging colour scale centred at zero to distinguish positive and negative relationships.

**Lie factor:** Keep the colour scale fixed from -1 to +1. Do not exaggerate small correlations.

**Colour usage:** Use a colour-blind-friendly diverging palette. Avoid rainbow colours.

**Data table:**

| Indicator | Growth | Literacy | Internet | Income |
|---|---:|---:|---:|---:|
| Growth | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| Literacy | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| Internet | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| Income | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

**Source:** outputs/part_b_correlation.csv

## Chart 3: Sensitivity Model Overlap

**Question:** How many districts from the baseline Top 10 remain in each alternative model?

**Chart type:** Vertical bar chart.

**Rule:** Comparison.

**X-axis:** Alternative weighting model.

**Y-axis:** Number of overlapping districts (districts out of 10).

**Baseline:** Start the Y-axis at zero because the chart compares counts.

**Lie factor:** Use a zero baseline and a fixed scale from 0 to 10.

**Colour usage:** Use a consistent colour for all bars. Highlight categories only if needed, using a colour-blind-friendly palette. Do not use rainbow colours.

**Data table:**

| Weighting model | Overlap with baseline Top 10 |
|---|---:|
| Growth-focused | 9 |
| Literacy-focused | 9 |
| Digital-focused | 7 |

**Source:** outputs/part_c_results.txt

## Dashboard Layout and Interaction

Place the Top 10 opportunity score chart at the top of the dashboard. Place the correlation heatmap and sensitivity overlap chart beneath it. A state filter should allow readers to focus on districts from a selected state and update the Top 10 chart. The selected district should also be highlighted in the other views where applicable. Give readers control of the state filter, while keeping the underlying scores and correlation values visible for auditability.
