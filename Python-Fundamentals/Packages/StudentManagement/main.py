from student.marks import calculate_avg, check_result
from student.details import student_info

student_info("Vaishnavi",101)

marks=[90,85,68,30]
average= calculate_avg(marks)

print("Average: ", average)
print("Result: ",check_result(average))

