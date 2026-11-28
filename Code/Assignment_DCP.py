#importing neccesary librarys
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

#Connecting sql to csv 
conn = sqlite3.connect("study_data.db")
pd.read_csv("data/study_session_tracker.csv").to_sql("study", conn, if_exists="replace", index=False)

#Testing if it opens
"""test = pd.read_sql_query(
    "SELECT * FROM study;",
    conn
)

print(test)"""


df = pd.read_sql("SELECT * FROM study", conn)

#If you select a date it shows all study sessions on that date. Otherwise df stays to selecting everyhting from above
date = input("Enter Date (Enter Nothing for full data): ")
if date:
    df = df[df["date"] == date]
print(df.to_string())
