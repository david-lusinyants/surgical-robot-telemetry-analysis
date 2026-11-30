# Learning Log: Surgical Robot Telemetry Project

## Entry 1: Getting and cleaning the data

### What I did
- Downloaded the metadata and data files for one dataset folder (150 needle-lift attempts): 311 files, about 178 MB. I skipped the videos.
- Combined the 150 files into one table of 39,463 frames and unpacked the list-valued columns (joint positions, actions) into one number per column.
- Built one row per attempt: duration, left and right travel, roughness, idle share, gripper share.

### What I found
- Attempts split into two groups. 96 of 150 have left-arm travel of 2,000 or less, and most of those sit in a narrow 1,000 to 1,500 band. The other 54 spread from 2,000 up to about 9,000.
- Some attempts needed review. Episodes 31 and 120 are about 3.5 times rougher than the median (1.57 and 1.53 against 0.44), and episode 119 is about 2.6 times rougher. Episode 146 lasts only 1.4 seconds with the gripper closed the whole time, which does not look like a normal needle lift. I flagged these and kept them in the data.

### What I learned
- The dataset uses the LeRobot layout: Parquet tables for the frames and a metadata folder that describes them.
- Travel is the sum of absolute changes in the joint values. Roughness is the "change of the change" (second difference) divided by travel.
- Flagging odd attempts is safer than deleting them when I cannot check them against video.

### Mistakes and fixes
- I pasted several commands at once and none ran. I now run one at a time.
- I saved a file inside a second `scripts` folder by accident. I moved it up one level and removed the empty folder.

### Questions I still have
- What are the units of the joint values?
- Is the order of attempts chronological?

## Entry 2: Grasps and long attempts

### What I did
- Counted a grasp each time the gripper signal went from open to closed.
- Split attempts into standard and extended at 2,000 units of left-arm travel, a cutoff I read off the travel histogram.
- Used SQL to compare the groups, rank the longest attempts with a window function, and list attempts to review.
- Built a four-chart Tableau dashboard and a written report.

### What I found
- All 96 standard attempts used exactly one grasp. 52 of the 54 extended attempts used two or more (40 with two, 9 with three, 3 with four).
- Median duration was 10.2 s for extended and 6.7 s for standard. Average duration was 11.8 s against 7.0 s.
- Average roughness (0.52 vs 0.46) and average idle share (14.8% vs 14.0%) were close, so the long attempts were not clumsier or more hesitant. They repeated the grasp.
- Extended attempts are 36% of attempts but 48.6% of all recorded time.
- Average time rises with grasp count: 7.0 s for 1 grasp, 11.4 s for 2, 12.0 s for 3, and 19.3 s for 4. Only 3 attempts used 4 grasps, so that last number is a hint, not a rule.
- All 14 attempts under 5 s used one grasp. The 10 attempts of 15 s or more averaged 2.4 grasps.

### What I learned
- A grouping built from one measure (travel) can partly explain itself, because extra grasps add travel. I counted grasps separately from the gripper signal and stated this in the report.
- Median and average can tell different stories, so I label which one I am using.
- A clear "Scope and limits" section makes the findings more credible, not less.
- "Re-grasp" is my interpretation of the gripper signal. Video would confirm it.

### Mistakes and fixes
- In Tableau, Episode Index and Timestamp were being summed, which gave 2 dots and 1 mark instead of 150 and a full line. Changing them to Dimension fixed it.
- I used a placeholder file name in a move command, and it failed. I now check the exact file name first.

### Questions I still have
- Were the extra grasps failed first tries or planned steps? The video could show this.
- Do the sudden jumps in travel in the example attempts correspond to the grasp and move, or to something else?
- Would the pattern hold in other procedures or on other robots?