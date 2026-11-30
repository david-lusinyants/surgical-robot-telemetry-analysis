# Learning Log: Surgical Robotics Telemetry Project

## Entry 1: First look at the attempts (Nov 30, 2026)

### What I found

The numbers already show a pattern, even without the charts:

Attempts split into two groups. 96 of 150 attempts have left-arm travel of 2,000 or less, and 75 of those sit in a narrow 1,000–1,500 band. The other 54 are spread out from 2,000 up to 10,000. Most attempts look alike, and about a third are longer and more varied.
Some attempts should be flagged for review. Episodes 31 and 120 are about 3.5 times rougher than the median (1.57 and 1.53 against 0.44), and episode 119 is about 2.6 times rougher. Episode 146 lasts only 1.4 seconds with the gripper on the entire time, which doesn't look like a normal needle lift. We'll list them as exceptions and not hide them.

All 96 standard attempts used exactly one grasp. The gripper closed once and the needle was lifted.
52 of the 54 extended attempts used two or more grasps (40 with two, 9 with three, 3 with four). Only 2 extended attempts used a single grasp.
The extra grasps cost time. The median extended attempt took 10.2 seconds against 6.7 seconds for a standard one, about 50% longer.
Smoothness and idle time were about the same (roughness 0.45 vs 0.42, idle share 13% vs 14%). So the long attempts aren't clumsier or hesitant. They repeat the grasp.

Some honest caveats for the report:

"Re-grasp" is an interpretation. The data shows the gripper closing more than once. The video would confirm what happened, and we skipped the video, so we'll word this as "consistent with re-grasping."
The grouping used travel, and extra grasps naturally add travel, so this explains the groups more than it independently proves them. With no outcome labels, we can't say whether the re-grasps were failures or planned.

What the SQL shows

Extended attempts take about 68% longer on average (11.8 s vs 7.0 s). They also use about 3x the travel (4,296 vs 1,415). Roughness (0.52 vs 0.46) and idle share (15% vs 14%) are close, so they aren't hesitant, just longer.
Time rises with grasp count: 1 grasp averages 7.0 s, 2 grasps 11.4 s, 3 grasps 12.0 s, and 4 grasps 19.3 s. Only 3 attempts used 4 grasps, so treat that last number as a hint.
Extended attempts are 36% of attempts but 48.6% of all recorded time. That's a good headline for the dashboard.
All 14 attempts under 5 s used a single grasp. The 10 attempts of 15 s or more averaged 2.4 grasps.
Episode 87 is the longest standard attempt (16.8 s, one grasp). It's worth a mention as a long attempt that isn't a re-grasp.
Review flags: episodes 31, 120, 119 and 141 are very rough, with the gripper closed only about 20% of the time. Episode 146 (1.43 s, gripper closed 100%) still looks anomalous. We'll flag these in the report rather than delete them, because we can't verify them without video.

Standard, episode 75: 6.7 s, 1 grasp, about 1,340 travel units
Extended, episode 10: 10.0 s, 2 grasps, about 2,790 travel units