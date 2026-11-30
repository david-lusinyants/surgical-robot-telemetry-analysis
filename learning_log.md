# Learning Log: Surgical Robot Telemetry Project

## Entry 1: Getting and cleaning the data

### What I did
- Used the NVIDIA Open-H-Embodiment MIRA needle-lift dataset: 150 recorded attempts, stored in Hugging Face's LeRobot v2.1 format (Parquet files for the data, JSON and JSONL files for the metadata).
- Downloaded only the files I needed with `snapshot_download` and `allow_patterns`, instead of pulling the whole dataset.
- Combined the data into one table of 39,463 rows, one row per frame, and saved it as `telemetry_frames.csv` (8.4 MB).

### What I learned
- Each joint reading was stored as a list inside a single cell. I had to unpack those lists into separate columns before I could do any math on them.
- Frame-by-frame change needs `groupby` on the episode plus `diff`. Without grouping, the first frame of one attempt gets compared to the last frame of the previous attempt.
- Large raw files shouldn't go on GitHub (100 MB per-file limit). I added the raw data folder, the virtual environment, and the SQLite database to `.gitignore` and kept only the cleaned CSVs.

## Entry 2: Building the metrics

### What I did
- Calculated one row per attempt in `episode_metrics.csv`:
  - duration
  - left and right arm travel (the sum of absolute joint changes)
  - roughness (total second-difference divided by travel)
  - idle share
  - gripper share
  - grasp count (each 0→1 gripper transition)
  - time of the first grasp
- Loaded the metrics into SQLite through pandas and ran SQL: `GROUP BY`, `CASE WHEN`, subqueries, and `ROW_NUMBER() OVER (PARTITION BY ...)` to rank attempts within a group.
- Labeled each attempt "standard" if left travel was 2,000 or less, otherwise "extended." I chose that cutoff from where the data separated, not from a rule I was given.

### What I learned
- A grasp isn't a column in the data. I defined it myself as a gripper going from open to closed, so my definition affects every result.
- The same attempt can be described by travel, by grasp count, or by duration, and these overlap. I needed to be careful about which one I was using to split the groups.

## Entry 3: What I found

- 150 attempts: 96 standard (all with a single grasp) and 54 extended. Of the extended attempts, 40 had two grasps, 9 had three, and 3 had four. Two had a single grasp.
- Standard attempts: median 6.7 seconds, mean 7.0. Extended attempts: median 10.2 seconds, mean 11.8.
- Average left travel was 1,415 for standard and 4,296 for extended.
- Roughness (0.46 vs 0.52) and idle share (14.0% vs 14.8%) were close. So the extra time in extended attempts isn't explained by being rougher or more idle.
- Extended attempts are 36% of all attempts but 48.6% of all recorded time.
- Average time rises with grasp count: 7.0 s for one grasp (98 attempts), 11.4 s for two (40), 12.0 s for three (9), and 19.3 s for four (3).
- Five episodes stood out as unusual (31, 120, 119, 141, 146), including one that lasted only 1.4 seconds and was idle 100% of the time.

## Entry 4: Tableau, the report, and publishing

### What I did
- Built a Tableau Public dashboard from the cleaned CSVs, wrote a report, wrote the README, and published the repo with `git init`, `add`, `commit`, `branch -M main`, `remote add`, and `push -u`.
- Wrote `08_example_attempts.py` to pick one typical standard attempt (episode 75) and one typical extended attempt (episode 10), each close to its group's median duration, so the dashboard can show them side by side.

### What I learned
- In Tableau, a number can be a measure (it gets summed) or a dimension (it splits the data). I had to set Episode Index as a dimension to get one mark per attempt.
- Dashboard sizing is a tradeoff. Dragging a border only moves space between its neighbors, so I set a fixed size first and then adjusted the layout.
- A live Tableau link is different from the authoring link. I had to publish and copy the public `/app/profile/.../viz/` address.

## Mistakes and fixes
- Tableau scatter showed 2 dots instead of 150. Fix: set Episode Index to Dimension.
- The line chart showed 1 mark. Fix: set Timestamp to Dimension, then Continuous.
- The dashboard was far too tall, and one chart got squished. Fix: reset browser zoom, set a fixed size, then adjusted the borders.
- I pasted the Tableau authoring URL instead of the public one. Fix: publish and copy the public link.
- My README ended up in the `scripts` folder, and one script ended up in a nested `scripts\scripts` folder. Fix: `Move-Item` to the right place, and remove the empty extra folder.
- The README link to the report was split across two lines, which broke it. Fix: put `[text](url)` on one line.
- The report PDF showed an `@` mention instead of my name. Fix: replaced it with plain text and re-exported.

## What the data can't say
- The data has no outcome or skill labels, so I can't say whether an extended attempt is worse, only that it takes longer.
- Units aren't documented, so travel and roughness are comparable between attempts but not in real-world terms.
- The episodes may not be in chronological order, so I can't say anything about learning over time.
- Defining "extended" by travel, then comparing it to grasp count, is partly circular. The groups are connected by construction.
- "Re-grasp" is my interpretation of the gripper signal. I haven't confirmed it against video.

## Questions I still have
- Do the extended attempts match re-grasps when I watch the video for a few episodes?
- Would the same pattern show up in a different dataset?
- What is behind the five unusual episodes, especially the 1.4-second one that was idle the whole time?

## Deliverables
- GitHub repo with scripts 01 to 08, cleaned data, charts, README, and this log
- Tableau Public dashboard
- Written report (PDF)