

import pandas as pd

# Load dataset
df = pd.read_excel("student_performance_dataset.csv")


# 1. Check missing values in each column
print("\n1. MISSING VALUES")
print(df.isnull().sum())


# 2. Identify columns containing missing values
print("\n2. COLUMNS WITH MISSING VALUES")
print(df.columns[df.isnull().any()])


# 3. Find all records where Marks is missing
print("\n3. RECORDS WHERE MARKS IS MISSING")
print(df[df["Marks"].isnull()])


# 4. Find duplicate records
print("\n4. DUPLICATE RECORDS")
print(df[df.duplicated()])


# 5. Count duplicate rows
print("\n5. TOTAL DUPLICATE ROWS")
print(df.duplicated().sum())


# 6. Remove duplicate records
df = df.drop_duplicates()

print("\n6. AFTER REMOVING DUPLICATES")
print(df.shape)


# 7. Check student names containing extra spaces
print("\n7. STUDENT NAMES WITH EXTRA SPACES")
print(df[df["Student_Name"] != df["Student_Name"].str.strip()])


# 8. Remove extra spaces from Student_Name
df["Student_Name"] = df["Student_Name"].str.strip()

print("\n8. STUDENT NAMES AFTER CLEANING")
print(df["Student_Name"].unique())


# 9. Remove extra spaces from City
df["City"] = df["City"].str.strip()

print("\n9. CITY AFTER CLEANING")
print(df["City"].unique())


# 10. Standardize Favourite_Activity values
df["Favourite_Activity"] = df["Favourite_Activity"].str.strip().str.title()

print("\n10. STANDARDIZED FAVOURITE ACTIVITY")
print(df["Favourite_Activity"].unique())


# 11. Standardize Attendance values
df["Attendance"] = df["Attendance"].str.strip().str.title()

print("\n11. STANDARDIZED ATTENDANCE")
print(df["Attendance"].unique())


# 12. Convert Marks into numeric data type
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

print("\n12. MARKS DATA TYPE")
print(df["Marks"].dtype)


# Final cleaned dataset
print("\nFINAL CLEANED DATASET")
print(df.head(10))

# Check missing values again
print("\nFINAL MISSING VALUES")
print(df.isnull().sum())


(NOW THIRD TASK NEED TO DONE)

