import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. Bar chart of marks per student
# ==============================
# Example students.csv
# Name,Math,English,Science
# Alice,80,90,85
# Bob,70,60,75
# Charlie,85,95,100
# David,90,88,92

# Load CSV
df = pd.read_csv("students.csv")

# Calculate total marks for each student
df["Total"] = df[["Math", "English", "Science"]].sum(axis=1)

# Plot bar chart
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Total"], color="skyblue")
plt.title("Total Marks per Student")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.show()


# ==============================
# 2. Line chart of monthly sales (dummy data)
# ==============================
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = [1000, 1200, 900, 1500, 2000, 1800, 2200, 2100, 2500, 2400, 2300, 3000]

plt.figure(figsize=(10,5))
plt.plot(months, sales, marker="o", linestyle="-", color="green")
plt.title("Monthly Sales of Company")
plt.xlabel("Months")
plt.ylabel("Sales (in USD)")
plt.grid(True)
plt.show()