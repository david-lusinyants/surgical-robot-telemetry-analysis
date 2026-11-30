import pandas as pd

df = pd.read_csv("02_Cleaned_Data/telemetry_frames.csv")
m = pd.read_csv("02_Cleaned_Data/episode_metrics.csv")

df = df.sort_values(["episode_index", "frame_index"])
previous = df.groupby("episode_index")["action_gripper"].shift(1, fill_value=0)
df["grasp_start"] = (df["action_gripper"] == 1) & (previous == 0)

grasps = df.groupby("episode_index")["grasp_start"].sum().rename("grasp_count")
first_grasp = (
    df[df["action_gripper"] == 1]
    .groupby("episode_index")["timestamp"].min()
    .rename("first_grasp_s")
)
m = m.merge(grasps, on="episode_index").merge(first_grasp, on="episode_index", how="left")

# Split at 2,000, where the histogram counts drop sharply (75 -> 20 -> 14)
m["attempt_type"] = (m["left_travel"] > 2000).map({False: "standard", True: "extended"})

print("Attempts per type:")
print(m["attempt_type"].value_counts())

print("\nTypical (median) values by type:")
cols = ["duration_s", "left_travel", "roughness", "idle_share", "gripper_share", "grasp_count", "first_grasp_s"]
print(m.groupby("attempt_type")[cols].median().round(2))

print("\nNumber of grasps per attempt, by type:")
print(pd.crosstab(m["attempt_type"], m["grasp_count"]))

m.to_csv("02_Cleaned_Data/episode_metrics.csv", index=False)
print("\nUpdated 02_Cleaned_Data/episode_metrics.csv")