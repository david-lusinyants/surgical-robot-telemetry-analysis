import sqlite3
import pandas as pd

db = sqlite3.connect("03_Analysis/telemetry.db")
pd.read_csv("02_Cleaned_Data/episode_metrics.csv").to_sql("episode_metrics", db, if_exists="replace", index=False)
pd.read_csv("02_Cleaned_Data/telemetry_frames.csv").to_sql("frames", db, if_exists="replace", index=False)

queries = {
    "1. Standard vs extended attempts": """
        SELECT attempt_type, COUNT(*) AS attempts,
               ROUND(AVG(duration_s), 2) AS avg_seconds,
               ROUND(AVG(left_travel)) AS avg_travel,
               ROUND(AVG(roughness), 3) AS avg_roughness,
               ROUND(AVG(idle_share), 3) AS avg_idle_share
        FROM episode_metrics
        GROUP BY attempt_type
    """,
    "2. Average length by number of grasps": """
        SELECT grasp_count, COUNT(*) AS attempts,
               ROUND(AVG(duration_s), 2) AS avg_seconds
        FROM episode_metrics
        GROUP BY grasp_count
        ORDER BY grasp_count
    """,
    "3. Share of all recorded time by type": """
        SELECT attempt_type, SUM(frames) AS total_frames,
               ROUND(100.0 * SUM(frames) / (SELECT SUM(frames) FROM episode_metrics), 1) AS pct_of_all_time
        FROM episode_metrics
        GROUP BY attempt_type
    """,
    "4. Length bands": """
        SELECT CASE WHEN duration_s < 5 THEN '1: under 5 s'
                    WHEN duration_s < 10 THEN '2: 5 to 10 s'
                    WHEN duration_s < 15 THEN '3: 10 to 15 s'
                    ELSE '4: 15 s or more' END AS length_band,
               COUNT(*) AS attempts,
               ROUND(AVG(grasp_count), 2) AS avg_grasps
        FROM episode_metrics
        GROUP BY length_band
        ORDER BY length_band
    """,
    "5. Three longest attempts in each type (window function)": """
        SELECT * FROM (
            SELECT attempt_type, episode_index, ROUND(duration_s, 1) AS seconds, grasp_count,
                   ROW_NUMBER() OVER (PARTITION BY attempt_type ORDER BY duration_s DESC) AS rank_in_type
            FROM episode_metrics
        )
        WHERE rank_in_type <= 3
    """,
    "6. Attempts flagged for review": """
        SELECT episode_index, ROUND(duration_s, 2) AS seconds,
               ROUND(roughness, 2) AS roughness, ROUND(gripper_share, 2) AS gripper_share
        FROM episode_metrics
        WHERE roughness > 0.8 OR gripper_share >= 0.99 OR duration_s < 2
        ORDER BY roughness DESC
    """,
}

for title, sql in queries.items():
    print("\n" + title)
    print(pd.read_sql_query(sql, db).to_string(index=False))

db.close()