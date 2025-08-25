# Calculate percentage of 5 subjects

marks = []
total_subjects = 5

for i in range(1, total_subjects + 1):
    m = float(input(f"Enter marks of subject {i}: "))
    marks.append(m)

total_marks = sum(marks)
percentage = total_marks / total_subjects

print("\nTotal Marks:", total_marks)
print("Percentage:", percentage, "%")
