import pandas as pd

import matplotlib.pyplot as plt

file_path = "data/students.csv"

students = pd.read_csv(file_path)

required_columns = ["Student_ID", "Name", "Math", "Python", "Database"]

if not all(column in students.columns for column in required_columns):
    print("Error: Missing required columns.")
    exit()
if students.isnull().values.any():
    print("Error: Missing values found in the dataset.")
    exit()
if students.duplicated(subset=["Student_ID"]).any():
    print("Error: Duplicate Student IDs found.")
    exit()
if ((students[["Math", "Python", "Database"]] < 0) |
    (students[["Math", "Python", "Database"]] > 100)).any().any():
    print("Error: Grades must be between 0 and 100.")
    exit()

students["Average"] = (
    students["Math"] +
    students["Python"] +
    students["Database"]
) / 3

students["Status"] = "Fail"

students.loc[students["Average"] >= 50, "Status"] = "Pass"

print("\nStudent Performance Report")
print("-" * 40)

print(students[["Student_ID", "Name", "Average", "Status"]].to_string(index=False))

print("\nGeneral Statistics")
print("-" * 40)

total_students = len(students)
passed_students = (students["Status"] == "Pass").sum()
failed_students = (students["Status"] == "Fail").sum()

print(f"Total Students: {total_students}")
print(f"Passed Students: {passed_students}")
print(f"Failed Students: {failed_students}")
print(f"Class Average: {students['Average'].mean():.2f}")

print("\nTop Student")
print("-" * 40)

top_student = students.loc[students["Average"].idxmax()]

print(f"Name: {top_student['Name']}")
print(f"Average: {top_student['Average']:.2f}")  

students.to_csv("output/student_report.csv", index=False)

print("\nReport Saved Successfully!")


plt.figure(figsize=(10, 6))

plt.bar(students["Name"], students["Average"])

plt.title("Student Average Grades")
plt.xlabel("Student Name")
plt.ylabel("Average Grade")

plt.ylim(0, 100)
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/student_averages.png")
plt.close()

print("Chart Saved Successfully!")


plt.figure(figsize=(6, 6))

status_counts = students["Status"].value_counts()

plt.pie(
    status_counts,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass and Fail Distribution")

plt.tight_layout()

plt.savefig("charts/pass_fail_distribution.png")
plt.close()

print("Second Chart Saved Successfully!")