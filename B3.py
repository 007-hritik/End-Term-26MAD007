import numpy as np

scores = np.array([
    [56, 78, 90],
    [45, 88, 67],
    [90, 92, 85],
    [33, 40, 58],
])

# a) Each student's average and the row indices with an average of at least 70
student_averages = scores.mean(axis=1)
qualifying_students = np.where(student_averages >= 70)[0]

# b) Add 5 to the first subject, capped at 100
updated_first_subject = np.minimum(scores[:, 0] + 5, 100)

# c) Highest score in each subject
subject_maxima = scores.max(axis=0)

print("Student averages:", student_averages)
print("Row indices with average >= 70:", qualifying_students)
print("Updated first-column scores:", updated_first_subject)
print("Highest mark in each subject:", subject_maxima)