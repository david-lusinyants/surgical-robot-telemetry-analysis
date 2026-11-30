import glob
import json
import numpy as np
import pandas as pd

ROOT = "01_Raw_Data/Surgical/virtual_incision/150_episodes_mira_needle_lift"

# 1. Read all 150 episode files into one table
files = sorted(glob.glob(f"{ROOT}/data/**/*.parquet", recursive=True))
raw = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
print("Rows:", len(raw), "| Episodes:", raw["episode_index"].nunique())

# 2. Unpack list columns into one number per column
clean = raw[["episode_index", "frame_index", "timestamp", "task_index", "action_gripper"]].copy()

def unpack(column, prefix, size):
    values = np.vstack(raw[column].to_numpy())
    for i in range(size):
        clean[f"{prefix}_{i + 1}"] = values[:, i]

unpack("action", "action", 6)
unpack("observation.state.joint_positions_left", "left_joint", 6)
unpack("observation.state.joint_positions_right", "right_joint", 6)
unpack("observation.state.camera_pose", "camera_pose", 2)

# 3. Quality checks
print("\nMissing values:", int(clean.isna().sum().sum()))

episodes = clean.groupby("episode_index").agg(
    frames=("frame_index", "count"),
    max_frame=("frame_index", "max"),
    seconds=("timestamp", "max"),
)
print("Episodes with skipped frames:", int((episodes["max_frame"] + 1 != episodes["frames"]).sum()))
print("\nEpisode length in seconds:")
print(episodes["seconds"].describe().round(2))

step = clean.groupby("episode_index")["timestamp"].diff().dropna()
print("\nTime between frames (expected about 0.033):")
print(step.describe().round(4))

# 4. What the task is
with open(f"{ROOT}/meta/tasks.jsonl") as f:
    print("\nTasks:", [json.loads(line) for line in f])
with open(f"{ROOT}/meta/episodes.jsonl") as f:
    print("First two episode records:", [json.loads(next(f)) for _ in range(2)])

# 5. Save
clean.to_csv("02_Cleaned_Data/telemetry_frames.csv", index=False)
print("\nSaved 02_Cleaned_Data/telemetry_frames.csv")