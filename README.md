# Census – India Tier-2 Opportunity Map

## Project Overview
This project analyzes synthetic district-level demographic and digital economy data to identify promising Tier-2 districts for a consumer-brand launch.

## Objectives
- Clean and validate raw datasets.
- Analyze Tier-2 district opportunities.
- Compare state-level indicators.
- Rank districts using a weighted opportunity score.
- Test ranking stability using sensitivity analysis.
- Prepare evidence-based recommendations.

## Dataset
The datasets are synthetic and generated using `generate_data.py`. They are not official government census data.

## Repository Structure
- `generate_data.py` – Generates raw datasets.
- `helpers.py` – Reusable helper functions.
- `code/` – Part A, Part B and Part C analysis scripts.
- `outputs/` – Analysis results and CSV files.
- `docs/` – Findings, documentation and executive memo.
- `agent/` – AI agent specification, grounding and verification files.
- `requirements.txt` – Python dependencies.

## How to Run

Run these commands from the repository root directory.

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate datasets
```bash
python generate_data.py
```

### 3. Run Part A
```bash
python code/part_a.py
```

### 4. Run Part B
```bash
python code/part_b.py
```

### 5. Run Part C
```bash
python code/part_c.py
```

## Important Note
This project uses synthetic data for educational and analytical purposes. The district names and results should not be interpreted as verified official government statistics.
