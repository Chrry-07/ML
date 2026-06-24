import pandas as pd

# Create the dictionary with the student data
data = {
    'Roll No': [101, 102, 103, 104, 105],
    'Name': ['Ravi', 'Priya', 'Kiran', 'Anu', 'Sita'],
    'Marks': [85, 92, 78, 88, 95]
}

# Create the DataFrame
df = pd.DataFrame(data)

# 1. Display the DataFrame
print("1. Full DataFrame:")
print(df)
print("-" * 30)

# 2. Display the first three records
print("2. First three records:")
print(df.head(3))
print("-" * 30)

# 3. Find the average marks
average_marks = df['Marks'].mean()
print(f"3. Average Marks: {average_marks}")
print("-" * 30)

# 4. Find the student with the highest marks
highest_student = df.loc[df['Marks'].idxmax()]
print("4. Student with highest marks:")
print(highest_student[['Name', 'Marks']])
print("-" * 30)

# 5. Find the student with the lowest marks
lowest_student = df.loc[df['Marks'].idxmin()]
print("5. Student with lowest marks:")
print(lowest_student[['Name', 'Marks']])
print("-" * 30)

# 6. Add a new column called "Grade"
# We define a quick function to apply the grading rules
def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 80:
        return 'B'
    else:
        return 'C'

# Apply the function to the Marks column to create the Grade column
df['Grade'] = df['Marks'].apply(get_grade)

print("6. DataFrame with the new 'Grade' column:")
print(df)