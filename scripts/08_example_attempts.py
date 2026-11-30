import pandas as pd

m = pd.read_csv("02_Cleaned_Data/episode_metrics.csv")
f = pd.read_csv("02_Cleaned_Data/telemetry_frames.csv")

def pick(df):
    target = df["duration_s"].median()
    return int(df.loc[(df["duration_s"] - target).abs().idxmin(), "episode_index"])

standard_ep = pick(m[m["attempt_type"] == "standard"])
extended_ep = pick(m[(m["attempt_type"] == "extended") & (m["grasp_count"] == 2)])
print("Standard example:", standard_ep)
print("Extended example:", extended_ep)
    
joints = [f"left_joint_{i}" for i in range(1, 7)]
c = f[f["episode_index"].isin([standard_ep, extended_ep])].copy()
c = c.sort_values(["episode_index", "frame_index"])
c["left_step"] = c.groupby("episode_index")[joints].diff().abs().sum(axis=1, min_count=1).fillna(0)
c["cumulative_travel"] = c.groupby("episode_index")["left_step"].cumsum()

c = c.merge(m[["episode_index", "attempt_type", "grasp_count"]], on="episode_index")
c["label"] = c["attempt_type"].str.capitalize() + " (episode " + c["episode_index"].astype(str) + ")"

cols = ["label", "episode_index", "attempt_type", "grasp_count", "timestamp", "left_step", "cumulative_travel", "action_gripper"]
c[cols].to_csv("02_Cleaned_Data/example_attempts.csv", index=False)
print(c[cols].groupby("label").agg(rows=("timestamp", "count"), seconds=("timestamp", "max"), total_travel=("cumulative_travel", "max")))