import pandas as pd

# 1. Load the dataset
df = pd.read_excel("student_performance_dataset.csv")

print("DATASET LOADED SUCCESSFULLY")

# 2. Display first 10 records
print("\n1. FIRST 10 RECORDS")
print(df.head(10))

# 3. Display last 5 records
print("\n2. LAST 5 RECORDS")
print(df.tail(5))

# 4. Find total number of rows and columns
print("\n3. TOTAL ROWS AND COLUMNS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 5. Display all column names3
print("\n4. COLUMN NAMES")
print(df.columns.tolist())

# 6. Check data types of each column
print("\n5. DATA TYPES")
print(df.dtypes)

# 7. Display dataset information
print("\n6. DATASET INFORMATION")
df.info()

# 8. Find number of unique students
print("\n7. UNIQUE STUDENTS")
print("Total Unique Students:", df["Student_ID"].nunique())

# 9. Find unique subjects
print("\n8. UNIQUE SUBJECTS")
print(df["Subject"].unique())

# 10. Find unique cities
print("\n9. UNIQUE CITIES")
print(df["City"].unique())


