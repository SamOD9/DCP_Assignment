import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("study_data.db")
pd.read_csv("data/study_session_tracker.csv").to_sql("study", conn, if_exists="replace", index=False)

#Testing if it opens
"""count = pd.read_sql_query(
    "SELECT * FROM study;",
    conn
)

print(count)"""