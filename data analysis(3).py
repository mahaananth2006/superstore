

import pandas as pd

# Load dataset
df = pd.read_excel("student_performance_dataset.csv")


# 1. Display students in ascending order by Student_Name
print("\n1. STUDENTS IN ASCENDING ORDER BY NAME")
print(df.sort_values(by="Student_Name", ascending=True))


# 2. Sort students by Marks in descending order
print("\n2. STUDENTS IN DESCENDING ORDER BY MARKS")
print(df.sort_values(by="Marks", ascending=False))


# 3. Display students who scored more than 80
print("\n3. STUDENTS WHO SCORED MORE THAN 80")
print(df[df["Marks"] > 80])


# 4. Display students who scored less than 40
print("\n4. STUDENTS WHO SCORED LESS THAN 40")
print(df[df["Marks"] < 40])


# 5. Display students from Chennai
print("\n5. STUDENTS FROM CHENNAI")
print(df[df["City"].str.strip() == "Chennai"])


# 6. Display students from Coimbatore
print("\n6. STUDENTS FROM COIMBATORE")
print(df[df["City"].str.strip() == "Coimbatore"])


# 7. Display students studying in Class 10
print("\n7. STUDENTS STUDYING IN CLASS 10")
print(df[df["Class"] == 10])


# 8. Display students studying Science
print("\n8. STUDENTS STUDYING SCIENCE")
print(df[df["Subject"] == "Science"])


# 9. Display students who are absent
print("\n9. STUDENTS WHO ARE ABSENT")
print(df[df["Attendance"].str.strip().str.title() == "Absent"])


# 10. Display students who play Cricket
print("\n10. STUDENTS WHO PLAY CRICKET")
print(df[df["Favourite_Activity"].str.strip().str.title() == "Cricket"])


# 11. Find students from Chennai who scored above 75
print("\n11. CHENNAI STUDENTS WHO SCORED ABOVE 75")
print(df[
    (df["City"].str.strip() == "Chennai") &
    (df["Marks"] > 75)
])


# 12. Find Class 10 students who scored above 80 in Maths
print("\n12. CLASS 10 STUDENTS WHO SCORED ABOVE 80 IN MATHS")
print(df[
    (df["Class"] == 10) &
    (df["Marks"] > 80) &
    (df["Subject"] == "Maths")
])

