import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load CSV file
data = pd.read_csv("student_data.csv")
# Display the dataset
print("STUDENT DATASET")
print(data)
# Basic Data Analysis
print("\nBASIC DATA ANALYSIS")
average_math = data["Math"].mean()
average_science = data["Science"].mean()
average_english = data["English"].mean()
average_attendance = data["Attendance"].mean()
print("Average Math Marks:", average_math)
print("Average Science Marks:", average_science)
print("Average English Marks:", average_english)
print("Average Attendance:", average_attendance)
# Bar Chart - Math Marks of Students
plt.figure(figsize=(10, 6))
plt.bar(data["Name"], data["Math"])
plt.title("Math Marks of Students")
plt.xlabel("Student Name")
plt.ylabel("Math Marks")
plt.xticks(rotation=45)
plt.tight_layout()
# Save Bar Chart
plt.savefig("bar_chart.png")
plt.show()
# Scatter Plot - Attendance vs Math Marks
plt.figure(figsize=(8, 6))
plt.scatter(data["Attendance"], data["Math"])
plt.title("Attendance vs Math Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Math Marks")
plt.grid(True)
plt.tight_layout()
# Save Scatter Plot
plt.savefig("scatter_plot.png")
plt.show()
# Heatmap - Correlation Between Numeric Columns
numeric_data = data[
    ["Age", "Math", "Science", "English", "Attendance"]
]

correlation = numeric_data.corr()

plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True)

plt.title("Correlation Heatmap of Student Data")
plt.tight_layout()

# Save Heatmap
plt.savefig("heatmap.png")
plt.show()

# Insights and Observations
print("\nINSIGHTS AND OBSERVATIONS")

highest_math_student = data.loc[
    data["Math"].idxmax(), "Name"
]
highest_math_marks = data["Math"].max()

lowest_math_student = data.loc[
    data["Math"].idxmin(), "Name"
]
lowest_math_marks = data["Math"].min()

print(
    f"1. {highest_math_student} scored the highest Math marks "
    f"with {highest_math_marks} marks."
)

print(
    f"2. {lowest_math_student} scored the lowest Math marks "
    f"with {lowest_math_marks} marks."
)

print(
    f"3. The average Math marks of students are "
    f"{average_math:.2f}."
)

print(
    f"4. The average Science marks of students are "
    f"{average_science:.2f}."
)

print(
    f"5. The average English marks of students are "
    f"{average_english:.2f}."
)

print(
    f"6. The average attendance of students is "
    f"{average_attendance:.2f}%."
)

print(
    "7. The scatter plot shows the relationship between "
    "attendance and Math marks."
)

print(
    "8. The heatmap shows the correlation between "
    "numeric columns."
)

print("\nPROJECT COMPLETED SUCCESSFULLY")