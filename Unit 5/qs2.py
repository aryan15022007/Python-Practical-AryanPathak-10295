


import pandas as pd
import matplotlib.pyplot as plt

# Student dataset (20 students, 5 subjects)

data = {
    "Name": [
        "Aman", "Ravi", "Neha", "Priya", "Rahul",
        "Ankit", "Pooja", "Karan", "Simran", "Mohit",
        "Riya", "Arjun", "Sneha", "Vikas", "Nisha",
        "Rohit", "Kavya", "Aditya", "Meena", "Varun"
    ],

    "Python": [
        85, 70, 95, 60, 45, 78, 88, 55, 92, 80,
        65, 75, 90, 58, 82, 72, 86, 68, 94, 77
    ],

    "Java": [
        80, 75, 90, 65, 50, 82, 85, 60, 95, 78,
        70, 80, 88, 55, 84, 74, 89, 72, 91, 76
    ],

    "Math": [
        90, 65, 85, 70, 40, 80, 92, 50, 96, 75,
        68, 82, 87, 60, 89, 73, 84, 71, 93, 79
    ],

    "DSA": [
        75, 72, 92, 62, 48, 85, 90, 58, 94, 82,
        66, 78, 89, 57, 86, 76, 91, 69, 95, 80
    ],

    "AI_ML": [
        88, 68, 94, 72, 42, 79, 87, 53, 98, 84,
        63, 81, 90, 59, 83, 75, 88, 70, 92, 78
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Math", "DSA", "AI_ML"]

# Calculate subject averages

averages = df[subjects].mean()

# Calculate total and percentage

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5

# Grade calculation

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(grade)

print("Student Performance:")
print(df)

print("\nSubject Averages:")
print(averages)

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# 1. Bar Chart

plt.figure(figsize=(9, 5))

bars = plt.bar(subjects, averages, label="Average Marks")

plt.bar_label(bars, fmt="%.1f")

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()


# 2. Pie Chart

grade_counts = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

explode = [
    0.1 if grade == grade_counts.idxmax() else 0
    for grade in grade_counts.index
]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png", dpi=300)
plt.show()


# 3. Histogram

plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Student Percentage"
)

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()


print("\nAll three charts saved successfully.")
