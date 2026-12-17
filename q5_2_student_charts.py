# Name: Rachit | Roll No: <YourRollNo> | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")                  # save files without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
subjects = ["Python", "Maths", "Physics", "English", "Data Science"]
n = 24
df = pd.DataFrame(rng.integers(35, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"

df["Grade"] = df["Percentage"].apply(grade)
print(df.head(10).round(2).to_string(index=False))
avg = df[subjects].mean()
print("\nSubject averages:\n", avg.round(2).to_string())
print("\nGrade counts:\n", df["Grade"].value_counts().to_string())
df.to_csv("student_results.csv", index=False)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg.values, color=plt.cm.viridis(np.linspace(0.15, 0.85, 5)),
              label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig("bar_subject_avg.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True,
       startangle=90, colors=plt.cm.Set2.colors[:len(counts)])
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="lower right")
fig.savefig("pie_grades.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="steelblue", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
ax.grid(linestyle="--", alpha=0.6)
ax.legend()
fig.savefig("hist_percentages.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("\nSaved: bar_subject_avg.png, pie_grades.png, hist_percentages.png")
