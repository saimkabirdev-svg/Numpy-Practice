import numpy as np

names = np.array([
    "Ali", "Ahmed", "Sara", "Ayesha",
    "Usman", "Fatima", "Bilal", "Hassan"
])

marks = np.array([
    [85, 90, 88],
    [70, 75, 80],
    [95, 92, 98],
    [60, 65, 70],
    [78, 82, 85],
    [92, 88, 95],
    [55, 60, 58],
    [88, 85, 90]
])

print("Student Names:")
print(names)

print("-------------")

print("Student Marks:")
print(marks)

print("-------------")

print("Student average marks : ")
student_avg = np.mean(marks, axis = 1)
print(student_avg)

print("-------------")

print("Average Subject marks : ")
marks_avg = np.mean(marks, axis = 0)
print(marks_avg)

print("-------------")

print("Overall statistics ")
print("Overall mean : ", np.mean(marks))
print("Overall median : ", np.median(marks))
print("Highest marks : ", np.max(marks))
print("Lowest marks : ", np.min(marks))
print("Standard Deviation : ", np.std(marks))

print("-------------")

print("Highest and lowest marks in each subject")
print("Highest Marks : ", np.max(marks, axis=0))
print("Lowest Marks : ", np.min(marks, axis=0))

print("-------------")

condition1 = student_avg >= 80
condition2 = np.all(marks >= 70, axis=1)

filtered_students = names[condition1 & condition2]

print("Qualified Students:")
print(filtered_students)

print("-------------")

print("Normalization of data using statistics")

normalized = ((marks - np.min(marks))/(np.max(marks) - np.min(marks)))
print(normalized)

print("-------------")

highest_index = np.argmax(student_avg)

print("Top Student:", names[highest_index])
print("Average Marks:", student_avg[highest_index])

print("-------------")

lowest_index = np.argmin(student_avg)

print("Lowest Performing Student:", names[lowest_index])
print("Average Marks:", student_avg[lowest_index]) 

print("-------------")
print("Complete ranking")

ranking = np.argsort(student_avg)[::-1]

for index in ranking:
    print(names[index], ":", round(student_avg[index], 2))