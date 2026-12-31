# Guided Run

## 1. Agent Specification and Grounding Pack

The Agent Specification and Grounding Pack were provided to the assistant as the first message in a fresh chat.

## 2. Exact User Prompt

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## 3. Exact Assistant Reply

# **Part C – Final Tier-2 District Shortlist**

**Recommendation: Shortlist 10 districts, with 6 priority launch candidates.**

## **1. Top 10 districts – Baseline model**

| Rank | District ID | District | State       |
| ---- | ----------- | -------- | ----------- |
| 1    | 1225        | Jainagar | West Bengal |
| 2    | 1130        | Jaigarh  | Tamil Nadu  |
| 3    | 1150        | Surnagar | Kerala      |
| 4    | 1146        | Shivgarh | Kerala      |
| 5    | 1123        | Devora   | Tamil Nadu  |
| 6    | 1148        | Devganj  | Kerala      |
| 7    | 1210        | Bhaur    | Odisha      |
| 8    | 1125        | Lakpally | Tamil Nadu  |
| 9    | 1142        | Laknagar | Kerala      |
| 10   | 1167        | Ramwada  | Punjab      |

## **2. Six robust launch candidates**

Stable across all 4 tested models

| District | State       | Decision |
| -------- | ----------- | -------- |
| Jainagar | West Bengal | Priority |
| Jaigarh  | Tamil Nadu  | Priority |
| Surnagar | Kerala      | Priority |
| Shivgarh | Kerala      | Priority |
| Devora   | Tamil Nadu  | Priority |
| Devganj  | Kerala      | Priority |

These six remain in the Top 10 under all four weighting scenarios.

## **3. Four secondary candidates**

| District | State      | Decision |
| -------- | ---------- | -------- |
| Bhaur    | Odisha     | Backup   |
| Lakpally | Tamil Nadu | Backup   |
| Laknagar | Kerala     | Backup   |
| Ramwada  | Punjab     | Backup   |

## **4. Final business decision**

# **6**

**Robust candidates**

# **4**

**Secondary candidates**

# **10 districts**

**Final evaluation shortlist**

**Important conclusion:** The six priority districts are robust under the four weighting models tested. They should not be described as guaranteed winners under every conceivable weighting. Actual market demand, competition, distribution costs and purchasing power must also be validated before launch.

**Suggested report conclusion:**

"The sensitivity analysis identifies six consistently high-performing Tier-2 districts across all four weighting scenarios. These districts represent the most robust launch opportunities, while the remaining four districts should be retained as secondary candidates for further market validation."
