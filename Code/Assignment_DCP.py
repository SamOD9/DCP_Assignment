#importing neccesary librarys
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

#Read the CSV file and load it into sql
df = pd.read_csv("data/study_session_tracker.csv")          

conn = sqlite3.connect("StudySessions.db")

#Copied into table
df.to_sql("study", conn, if_exists="replace", index=False)

#Testing
#result = pd.read_sql("SELECT * FROM study", conn)
#print(result)


while True:
    #The menu choice
    choice = input("\n1.Inspect \n2.Answer Questions \n3.Graphs \n4.Quit:\n\nAnswer: ")
    df = pd.read_sql("SELECT * FROM study", conn)

    if choice == "1":
        #If you select a date it shows all study sessions on that date. Otherwise df stays to selecting everything from above
        date = input("Enter Date (Enter Nothing for full data): ")
        if date:
            df = df[df["date"] == date]
        print(df.to_string())

    #Answering questions
    elif choice == "2":
        print("""
        Which question would you like to be answered? \n
        \nQ1. Which subject gets my best focus, and which gets my worst? 
        \nQ2. Does caffeine make a difference?
        \nQ3. Where do i focus best, and where do i get the most distractions?
        """)
    
        question = input("\n\nAnswer (Enter 1 2 or 3): ")

        if question == "1":
            print("Q1: Focus by subject\n")
            q1 =pd.read_sql("""
                            SELECT subject_focus, AVG(focus) 
                            FROM study 
                            WHERE focus IS NOT NULL 
                            GROUP BY subject_focus 
                            ORDER BY AVG(focus) DESC
                            """,conn)
            print(q1)

        elif question == "2":
                print("Q2: Does caffeine make a difference?")
                q2 =pd.read_sql("""SELECT caffeine, AVG(focus)
                                    FROM study 
                                    GROUP BY caffeine
                                    """,conn)
                print(q2)

        elif question == "3":
            print("Q3: Where do i focus the best, and where do i get the most distractions")
            q3 =pd.read_sql("""SELECT location, AVG(focus), AVG(num_of_distractions)
                            FROM study 
                            GROUP BY location
                            """,conn)
            print(q3)

    #Graphs
    elif choice == "3":
        print("\n\nWhich graph would you like to see?")
        graph = input("\n1.Focus by Subject \n2.Caffeine \n3.Location:\n\nAnswer: ")
        if graph == "1":
            df.groupby("subject_focus")["focus"].mean().sort_values().plot.bar(title="Average Focus by Subject")
        elif graph == "2":
            df.groupby("caffeine")["focus"].mean().plot.bar(title="Average Focus: Caffeine (y) vs None (n)")
        elif graph == "3":
            df.groupby("location")[["focus", "num_of_distractions"]].mean().plot.bar(title="Focus and Distractions by Location")
        else:
            print("Please enter 1, 2 or 3")
            continue
        plt.show()

    #Exit
    elif choice == "4":
        print("Thank you for visiting my project")
        break