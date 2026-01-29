
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("StudentsPerformance.csv")

df["total_score"] = df["math score"] + df["reading score"] + df["writing score"]
df["avg_score"] = df["total_score"] / 3

print(df.head())
print("Shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nData types:\n", df.dtypes)

# Analysis
gender_avg = df.groupby("gender")["avg_score"].mean()
prep_avg = df.groupby("test preparation course")["avg_score"].mean()
lunch_avg = df.groupby("lunch")["avg_score"].mean()

print("\nAverage score by gender:\n", gender_avg)
print("\nAverage score by test preparation:\n", prep_avg)
print("\nAverage score by lunch type:\n", lunch_avg)

# Visualization
gender_avg.plot(kind="bar")
plt.title("Average Score by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
gender_avg.plot(kind="bar")
plt.title("Average Score by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.savefig("gender_avg.png")
plt.clf()

prep_avg.plot(kind="bar")
plt.title("Average Score by Test Preparation")
plt.xlabel("Test Preparation")
plt.ylabel("Average Score")
prep_avg.plot(kind="bar")
plt.title("Average Score by Test Preparation")
plt.xlabel("Test Preparation")
plt.ylabel("Average Score")
plt.savefig("prep_avg.png")
plt.clf()

lunch_avg.plot(kind="bar")
plt.title("Average Score by Lunch Type")
plt.xlabel("Lunch Type")
plt.ylabel("Average Score")
lunch_avg.plot(kind="bar")
plt.title("Average Score by Lunch Type")
plt.xlabel("Lunch Type")
plt.ylabel("Average Score")
plt.savefig("lunch_avg.png")
plt.clf()

# 4) Average score by ethnicity
ethnicity_avg = df.groupby("race/ethnicity")["avg_score"].mean()
print("\nAverage score by ethnicity:\n", ethnicity_avg)

# 5) Top 10 students by total score
top10 = df.sort_values(by="total_score", ascending=False).head(10)
print("\nTop 10 students:\n", top10[["gender", "race/ethnicity", "total_score"]])

# 6) Correlation between scores
print("\nCorrelation between scores:\n", df[["math score","reading score","writing score"]].corr())

# 7) Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

