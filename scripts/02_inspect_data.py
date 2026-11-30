import glob
import json
import os
import pandas as pd

ROOT = "01_Raw_Data/Surgical/virtual_incision/150_episodes_mira_needle_lift"

print("META FILES:")
for name in sorted(os.listdir(f"{ROOT}/meta")):
    print(" ", name)

with open(f"{ROOT}/meta/info.json") as f:
    info = json.load(f)

print("\nINFO:")
for key in ["total_episodes", "total_frames", "fps", "robot_type"]:
    print(" ", key, ":", info.get(key))

print("\nFEATURES (the columns in each recording):")
for name, spec in info.get("features", {}).items():
    print(" ", name, "-", spec.get("dtype"), spec.get("shape"))

files = sorted(glob.glob(f"{ROOT}/data/**/*.parquet", recursive=True))
print("\nPARQUET FILES:", len(files))

df = pd.read_parquet(files[0])
print("First file:", files[0])
print("Rows and columns:", df.shape)
print(df.columns.tolist())
print(df.head())