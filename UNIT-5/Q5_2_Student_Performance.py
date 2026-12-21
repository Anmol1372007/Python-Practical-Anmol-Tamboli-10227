
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 5
# Question No: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Student data
data = {
    "Name": [
        "Aman", "Riya", "Rahul", "Priya", "Neha",
        "Rohit", "Simran", "Karan", "Meena", "Arjun",
        "Sahil", "Pooja", "Vikas", "Anjali", "Nisha",
        "Varun", "Isha", "Manish", "Tina", "Kabir"
    ],
    "Python": [85, 90, 55, 95, 70, 60, 88, 76, 65, 92,
               80, 72, 58, 89, 94, 67, 83, 75, 91, 62],
    "Java": [80, 85, 50, 90, 75, 65, 82, 78, 60, 96,
             77, 70, 55, 87, 92, 69, 85, 73, 89, 64],
    "DBMS": [90, 88, 60, 92, 72, 58, 85, 80, 68, 94,
             82, 75, 62, 91, 89, 70, 86, 78, 93, 66],
    "Maths": [75, 80, 45, 88, 68, 55, 90, 72, 62, 85,
              79, 74, 50, 84, 91, 65, 88, 70, 86, 60],
    "English": [82, 86, 58, 94, 74, 62, 87, 79, 70, 90,
                84, 76, 60, 88, 95, 72, 81, 77, 92, 68]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ["Python", "Java", "DBMS", "Maths", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("Student Performance:")
print(df)

# Subject-wise average
average = df[subjects].mean()

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    average.index,
    average.values,
    color=["skyblue", "orange", "green", "pink", "purple"],
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.1f")
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.legend()
plt.tight_layout()
plt.savefig("subject_bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
grade_count = df["Grade"].value_counts().sort_index()

plt.figure(figsize=(7, 7))

explode = [0.1 if grade == grade_count.idxmax() else 0
           for grade in grade_count.index]

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Save student data
df.to_csv("student_performance.csv", index=False)

print("\nAll three charts saved successfully!")
print("Student data saved in student_performance.csv")
