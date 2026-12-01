# DCP_Assignment
## Study Session Tracker
I have chosen to do my dataset on my study sessions as its something i do most days and is easily measured

## Proof of data collection
<img width="600" height="600" alt="image" src="https://github.com/user-attachments/assets/7a249e92-9746-4f34-aaef-81a0091d844f" />
<img width="600" height="600" alt="image" src="https://github.com/user-attachments/assets/0807037a-2c60-4252-8a20-c18b0109c581" />

## Questions
Q1. Which subject gets my best focus, and which gets my worst?  
Q2. Does caffeine make a difference?  
Q3. Where do i focus best, and where do i get the most distractions?  

## Data Dictionary
| Column | Type | Unit / values | How I measure it |
|---|---|---|---|
| date | date | YYYY-MM-DD | Day of the session |
| start_time | time | 24h HH:MM | Read from the clock when I start |
| minutes_studied | numeric | minutes | Stopwatch, paused for breaks |
| subject | category | Fixed List | Fixed list, picked at the start |
| location | category | library ,home, other | Fixed list, where I sat |
| num_of_distractions | numeric | count | Pen tally during the session |
| focus | numeric | 1-5 | Rated immediately after (scale below) |
| caffeine | category | y / n | Tea or coffee in the 2 hours before |

### Subject List
-----------------
Maths  
DCP (Data Centric Programming)  
Databases  
HCD (Human Centered Design)  
ADM (Analytics for Desicion Making)  
WebDev (Web developement)  

### Location List
------------------
Library  
Home  
Other  

### Focus scale
----------------
| Rating | Meaning |
|---|---|
| 1 | Barely worked |
| 2 | Very distracted |
| 3 | Okay |
| 4 | Good  |
| 5 | Deep focus |

## Description of the project
This project is to track and analyse my study patterns. And see if there’s ways to optimise study for the future as sitting down and studying is something I struggle to do.

## Instructions for use
There is a menu when you run the code that asks the user to enter 1, 2, 3 or 4 and depending on you choice it will take you to a new page showing either 
1. The data,
2. Answering the questions,
3. graphs or
4. Exit the code
then you do whats prompted if there is anything to do.

## How it works
1. Load: pandas reads `data/study_session_tracker.csv` into a DataFrame, and `to_sql` copies it into a table called `study` in `StudySessions.db`. The table is replaced each time the program runs, so rows are never duplicated.
2. Menu: a `while True` loop shows four options: Inspect, Answer Questions, Graphs and Quit. The table is read back with `pd.read_sql` after each menu choice.
3. Inspect: entering a date (DD/MM/YYYY, like in the CSV) shows the sessions on that day. Pressing Enter without a date shows all the data.
4. Answer Questions: each question runs a SQL query and prints the result as a table.
   - Q1 averages focus for each subject, ordered from best to worst. `WHERE focus IS NOT NULL` leaves out sessions with no focus score.
   - Q2 averages focus with and without caffeine.
   - Q3 averages focus and number of distractions for each location.
5. Graphs: pandas `groupby` calculates the averages and matplotlib shows them as bar charts: focus by subject, focus by caffeine, and focus and distractions by location.
6. Quit: option 4 ends the loop.

## Findings
1. I found that i get the most focus at home and the most distractions at the library
2. I found that caffeine makes a slight difference in improving my focus but only by a small amount
3. And that databases got my best focus this year and Anlaytics for Decision Making got my worst
I found that if i have caffeine and study from home i have the best chance of being focused

## References
Notes form the github

https://www.w3schools.com/python/pandas/ref_df_groupby.asp For using `groupby()` to find the averages for graphing

## What i am most proud of
My Graphs


<img width="600" height="500" alt="image" src="https://github.com/user-attachments/assets/59660086-1c73-4a1d-a6a7-6c69b713a23f" />
<img width="600" height="500" alt="image" src="https://github.com/user-attachments/assets/89625310-2469-480c-a204-1e1d0700ed6e" />
<img width="600" height="500" alt="image" src="https://github.com/user-attachments/assets/236a1f79-85be-4ccf-b7d3-ca7a047f8d6e" />

## What i learnt
I learnt how to use SQL in python which i never knew was possible before this module which i think is very cool.
How to creat Graphs using matplotlib
I also learnt my best study is with caffeine at home
