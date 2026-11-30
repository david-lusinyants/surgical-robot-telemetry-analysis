# Surgical Robot Telemetry: Why Some Attempts Take Longer

Analysis of 150 recorded needle-lift attempts from a surgical robot (Virtual Incision MIRA), using the public NVIDIA Open-H-Embodiment dataset. The question: what separates short attempts from long ones?

**Interactive dashboard:** [Tableau Public](https://public.tableau.com/app/profile/david.lusinyants/viz/Surgical_Robot_Telemetry/Dashboard1)

**Written report:** [Surgical_Robot_Telemetry_Report.pdf](05_Final_Report/Surgical_Robot_Telemetry_Report.pdf)

## Key findings

- 96 attempts used a single grasp (the gripper closed once). 52 of the other 54 used two or more grasps.
- Attempts with extra grasps took longer: median 10.2 s vs 6.7 s (mean 11.8 s vs 7.0 s).
- Those 54 attempts are 36% of all attempts but 48.6% of all recorded time.
- Average time rises with grasp count: 7.0 s (1 grasp), 11.4 s (2), 12.0 s (3), 19.3 s (4). Only 3 attempts used 4 grasps.
- Smoothness and idle time were similar in both groups, so the longer attempts were not clumsier or more hesitant. They repeated the grasp.
- Five attempts were flagged for review (episodes 31, 119, 120, 141, 146) and kept in the data, not deleted.

## What this data can't say

- There are no outcome or skill labels, so we cannot say whether an extra grasp was a failure or a planned step.
- Units are not documented, so travel is reported "as recorded".
- Episode order may not be chronological, so no learning-curve claims are made.
- "Extended" means left-arm travel above 2,000, a cutoff chosen from the data. Extra grasps add travel, so the grouping partly follows from grasp count.
- "Re-grasp" is an interpretation. It was not checked against the video.

## Method

1. Downloaded only the metadata and data files for one dataset folder (about 178 MB, 311 files).
2. Combined 150 attempt files into one table of 39,463 frames and unpacked the joint columns.
3. Built per-attempt measures: duration, left and right travel, roughness (second-difference total divided by travel), idle share, gripper share, grasp count, and time to first grasp.
4. Grouped attempts into standard and extended, then counted grasps by detecting the gripper going from open to closed.
5. Queried the results with SQL (SQLite): group summaries, length bands, window-function rankings, and review flags.
6. Built the dashboard in Tableau Public.

## Folder guide

- `scripts/` numbered Python scripts, run in order (01 to 08)
- `02_Cleaned_Data/` frame-level and per-attempt tables
- `03_Analysis/` exploratory charts
- `04_Dashboard/` dashboard exports
- `05_Final_Report/` written report
- `learning_log.md` notes on what I learned at each step

## How to re-run

```
pip install huggingface_hub pandas numpy matplotlib
python scripts/01_download_data.py
python scripts/03_clean_data.py
python scripts/04_build_metrics.py
python scripts/06_grasp_analysis.py
python scripts/07_sql_analysis.py
python scripts/08_example_attempts.py
```

## Tools

Python (pandas, NumPy, matplotlib), SQL (SQLite), Tableau Public, Git.

## Data

NVIDIA Open-H-Embodiment on Hugging Face, folder `Surgical/virtual_incision/150_episodes_mira_needle_lift`. See the dataset page for its license and terms. The raw files are not stored in this repo.