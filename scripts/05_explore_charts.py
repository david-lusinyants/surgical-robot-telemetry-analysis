import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

m = pd.read_csv("02_Cleaned_Data/episode_metrics.csv")

# 1. Attempt length
plt.figure(figsize=(8, 5))
plt.hist(m["duration_s"], bins=20)
plt.xlabel("Attempt length (seconds)")
plt.ylabel("Number of attempts")
plt.title("Attempt length across 150 needle-lift attempts")
plt.savefig("03_Analysis/duration_histogram.png", dpi=150, bbox_inches="tight")
plt.close()

# 2. Left-arm movement
plt.figure(figsize=(8, 5))
plt.hist(m["left_travel"], bins=25)
plt.xlabel("Left-arm travel (joint units as recorded)")
plt.ylabel("Number of attempts")
plt.title("Left-arm movement per attempt")
plt.savefig("03_Analysis/travel_histogram.png", dpi=150, bbox_inches="tight")
plt.close()

# 3. Length vs movement, colored by roughness
plt.figure(figsize=(8, 5))
points = plt.scatter(m["duration_s"], m["left_travel"], c=m["roughness"], cmap="viridis", vmax=0.8)
plt.colorbar(points, label="Roughness (lower = smoother)")
plt.xlabel("Attempt length (seconds)")
plt.ylabel("Left-arm travel")
plt.title("Longer attempts move more")
plt.savefig("03_Analysis/length_vs_travel.png", dpi=150, bbox_inches="tight")
plt.close()

# 4. Attempt number vs length
plt.figure(figsize=(8, 5))
plt.scatter(m["episode_index"], m["duration_s"])
plt.xlabel("Attempt number")
plt.ylabel("Attempt length (seconds)")
plt.title("Attempt length by attempt number")
plt.savefig("03_Analysis/attempt_number_vs_length.png", dpi=150, bbox_inches="tight")
plt.close()

print("Left-arm travel, number of attempts per range:")
print(pd.cut(m["left_travel"], [0, 1000, 1500, 2000, 3000, 4000, 6000, 10000]).value_counts().sort_index())
print("\nRoughest attempts:")
print(m.nlargest(5, "roughness")[["episode_index", "duration_s", "roughness"]].round(2))
print("\nGripper on the longest share of the attempt:")
print(m.nlargest(5, "gripper_share")[["episode_index", "duration_s", "gripper_share"]].round(2))