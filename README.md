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
pip install -r requirements.txt# Census – India Tier-2 Opportunity Map

## Project Overview
This project analyzes synthetic district-level demographic and digital economy data to identify promising Tier-2 districts for a consumer-brand launch.

## Objectives
- Clean and validate raw datasets.
- Analyze Tier-2 district opportunities.
- Compare state-level indicators.
- Rank districts using a weighted opportunity score.
- Prepare evidence-based recommendations.

## Dataset
The datasets are synthetic and generated using `generate_data.py`. They are not official government census data.

## Repository Structure
- `generate_data.py` – Generates raw datasets.
- `helpers.py` – Reusable helper functions.
- `code/` – Analysis scripts.
- `outputs/` – Generated results.
- `docs/` – Project documentation.
- `requirements.txt` – Python dependencies.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
