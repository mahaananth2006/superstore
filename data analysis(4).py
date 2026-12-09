
import pandas as pd

# Load dataset
df = pd.read_excel("student_performance_dataset.csv")


# 1. Create Result column (Pass / Fail)
df["Result"] = df["Marks"].apply(
    lambda x: "Pass" if pd.notna(x) and x >= 35 else
    ("Fail" if pd.notna(x) else "Not Available")
)

print("\n1. RESULT")
print(df[["Student_Name", "Marks", "Result"]])


# 2. Create Grade column
def grade(marks):
    if pd.isna(marks):
        return "Not Available"
    elif marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "E"

df["Grade"] = df["Marks"].apply(grade)

print("\n2. GRADE")
print(df[["Student_Name", "Marks", "Grade"]])


# 3. Create Attendance_Status column
df["Attendance_Status"] = df["Attendance"].str.strip().str.title()

print("\n3. ATTENDANCE STATUS")
print(df[["Student_Name", "Attendance_Status"]])


# 4. Create Marks_Category column
def marks_category(marks):
    if pd.isna(marks):
        return "Not Available"
    elif marks >= 90:
        return "Excellent"
    elif marks >= 75:
        return "Good"
    elif marks >= 50:
        return "Average"
    else:
        return "Needs Improvement"

df["Marks_Category"] = df["Marks"].apply(marks_category)

print("\n4. MARKS CATEGORY")
print(df[["Student_Name", "Marks", "Marks_Category"]])


# 5. Rename Favourite_Activity to Hobby
df.rename(columns={"Favourite_Activity": "Hobby"}, inplace=True)

print("\n5. RENAME FAVOURITE_ACTIVITY TO HOBBY")
print(df.columns)


# 6. Rename Student_Name to Name
df.rename(columns={"Student_Name": "Name"}, inplace=True)

print("\n6. RENAME STUDENT_NAME TO NAME")
print(df.columns)


# 7. Create Bonus_Marks by adding 5 marks
df["Bonus_Marks"] = df["Marks"] + 5

print("\n7. BONUS MARKS")
print(df[["Name", "Marks", "Bonus_Marks"]])


# 8. Create Final_Marks with maximum 100
df["Final_Marks"] = (df["Marks"] + 5).clip(upper=100)

print("\n8. FINAL MARKS")
print(df[["Name", "Marks", "Final_Marks"]])


# Display final transformed dataset
print("\nFINAL TRANSFORMED DATASET")
print(df.head(10))


# Save the transformed dataset
df.to_excel("transformed_student_dataset.xlsx", index=False)

print("\nDataset saved successfully!")

