import os
from huggingface_hub import snapshot_download

REPO = "nvidia/PhysicalAI-Robotics-Open-H-Embodiment"
FOLDER = "Surgical/virtual_incision/150_episodes_mira_needle_lift"

# Download only the kinematics tables (data) and column descriptions (meta).
# We skip the videos folder, which is where most of the 1.53 GB lives.
snapshot_download(
    repo_id=REPO,
    repo_type="dataset",
    allow_patterns=[f"{FOLDER}/meta/*", f"{FOLDER}/data/*"],
    local_dir="01_Raw_Data",
)

# Report what we got.
total = 0
count = 0
for root, _, files in os.walk("01_Raw_Data"):
    for name in files:
        total += os.path.getsize(os.path.join(root, name))
        count += 1
print(count, "files,", round(total / 1e6, 1), "MB")