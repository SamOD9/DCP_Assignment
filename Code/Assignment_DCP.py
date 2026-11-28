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

while True:
    #The menu choice
    choice = input("\n1.Inspect \n2.Insert \n3.Graph \n4.Quit:\n ")
    df = pd.read_sql("SELECT * FROM study", conn)

    if choice == "1":
        #If you select a date it shows all study sessions on that date. Otherwise df stays to selecting everything from above
        date = input("Enter Date (Enter Nothing for full data): ")
        if date:
            df = df[df["date"] == date]
        print(df.to_string())

    #elif choice == "2":

    #elif choice == "3":

    elif choice == "4":
        print("Thank you for visiting my project")
        break