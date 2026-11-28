
from pathlib import Path
import pandas as pd

csv_file = Path(__file__).resolve().parent.parent / "data" / "study_session_tracker.csv"

print(csv_file)
print(csv_file.exists())

df = pd.read_csv(csv_file)

print(df.head())