import pandas as pd

# 1. Load the CSV file
df = pd.read_csv("students.csv")

print("Raw Data:")
print(df.head())

# 2. Clean the data (remove missing values, duplicates, etc.)
df = df.dropna()           # remove rows with missing values
df = df.drop_duplicates()  # remove duplicate rows

print("\nCleaned Data:")
print(df.head())

# 3. Calculate average marks per subject (assuming subjects are columns like Math, English, Science)
print("\nAverage marks for each subject:")
print(df.mean(numeric_only=True))