# Verification Log – Baseline and Guided AI Runs

## 1. Verification of Guided Run Claims

| No. | Claim from Guided Reply | Source File | Verified Value | Verdict |
|---|---|---|---|---|
| 1 | The shortlist contains 10 districts. | outputs/part_c_top10.csv | 10 districts | Supported |
| 2 | Jainagar, ID 1225, is the first-ranked district. | outputs/part_c_top10.csv | Rank 1, ID 1225, score 1.9207 | Supported |
| 3 | Six districts are stable across all four tested models. | outputs/part_c_results.txt | stable_in_all_four_count = 6 | Supported |
| 4 | The six stable districts are Jainagar, Jaigarh, Surnagar, Shivgarh, Devora and Devganj. | outputs/part_c_results.txt and outputs/part_c_top10.csv | Stable IDs: 1123, 1130, 1146, 1148, 1150, 1225 | Supported |
| 5 | The remaining four districts are Bhaur, Lakpally, Laknagar and Ramwada. | outputs/part_c_top10.csv and outputs/part_c_results.txt | IDs 1210, 1125, 1142 and 1167 are outside the stable six | Supported |

## 2. Defects and Limitations Found

### Defect 1 – Baseline Run
The baseline reply contains stray HTML break tags (`<br>`) in the stability table and an unrelated trailing fragment ("a"). These are presentation and formatting defects that reduce report quality.

### Defect 2 – Guided Run
The guided reply omits the numerical scores for the ten ranked districts and does not state the base scoring weights (40% growth, 30% literacy and 30% internet). These details would make the ranking easier to audit.

### Additional limitation
The guided reply does not explicitly repeat that the dataset and district names are synthetic. This is important because readers could otherwise mistake the results for verified real-world market evidence.

## 3. Baseline vs Guided Comparison

The baseline reply provided a more detailed explanation and included district scores, but it contained formatting defects and an unrelated trailing fragment. The guided reply was more concise and clearly separated the six stable candidates from the four secondary candidates, but it omitted some useful numerical evidence. Grounding improved the consistency of the shortlist and stability claims, but it did not fully ensure that every important limitation and scoring detail appeared in the answer.
