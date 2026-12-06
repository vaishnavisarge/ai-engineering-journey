def calculate_avg(marks):
    return sum(marks)/ len(marks)

def check_result(average):
    if average >=40:
        return "Pass"
    else:
        return "Fail"
