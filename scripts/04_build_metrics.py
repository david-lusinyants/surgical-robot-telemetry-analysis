import pandas as pd

df = pd.read_csv("02_Cleaned_Data/telemetry_frames.csv")
left_cols = [f"left_joint_{i}" for i in range(1, 7)]
right_cols = [f"right_joint_{i}" for i in range(1, 7)]

print("Gripper signal values:")
print(df["action_gripper"].round(2).value_counts().head(8))

# Movement per frame = total change across the 6 joints (units as recorded)
left_change = df.groupby("episode_index")[left_cols].diff()
right_change = df.groupby("episode_index")[right_cols].diff()
df["left_step"] = left_change.abs().sum(axis=1, min_count=1)
df["right_step"] = right_change.abs().sum(axis=1, min_count=1)

# Jerkiness = change of the change (second difference)
left_change2 = left_change.groupby(df["episode_index"]).diff()
df["left_jerk"] = left_change2.abs().sum(axis=1, min_count=1)

# A frame is "idle" if the left arm barely moved (10% of the typical step)
idle_cutoff = 0.1 * df["left_step"].median()
df["left_idle"] = df["left_step"] < idle_cutoff
df["gripper_on"] = df["action_gripper"] != 0

m = df.groupby("episode_index").agg(
    frames=("frame_index", "count"),
    duration_s=("timestamp", "max"),
    left_travel=("left_step", "sum"),
    right_travel=("right_step", "sum"),
    left_jerk=("left_jerk", "sum"),
    idle_frames=("left_idle", "sum"),
    gripper_share=("gripper_on", "mean"),
).reset_index()

m["left_share"] = m["left_travel"] / (m["left_travel"] + m["right_travel"])
m["roughness"] = m["left_jerk"] / m["left_travel"]
m["idle_share"] = m["idle_frames"] / m["frames"]
m["speed"] = m["left_travel"] / m["duration_s"]

cols = ["duration_s", "left_travel", "left_share", "roughness", "idle_share", "speed", "gripper_share"]
print("\nMetric summary across 150 attempts:")
print(m[cols].describe().round(3))

print("\nDoes anything change with attempt number? (Spearman, -1 to 1)")
print(m[["episode_index"] + cols].corr(method="spearman")["episode_index"].round(2))

print("\n5 longest attempts:")
print(m.nlargest(5, "duration_s")[["episode_index", "duration_s"]].round(2))
print("\n5 shortest attempts:")
print(m.nsmallest(5, "duration_s")[["episode_index", "duration_s"]].round(2))

m.to_csv("02_Cleaned_Data/episode_metrics.csv", index=False)
print("\nSaved 02_Cleaned_Data/episode_metrics.csv")