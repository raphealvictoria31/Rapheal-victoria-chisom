"""
Exercise 3 — Student Performance Ranking System
Topics: Functions · Lists · Nested Loops · If statements

Create these functions:
- `calculate_average(scores_list)` — returns average of a list of scores.
- `get_grade(average)` — returns letter grade + remark using if-elif.
- `rank_students(student_data)` — where `student_data` is a list of tuples `(name, [score1, score2, score3, score4])`.

The ranking function should:
- Calculate average and grade for each student.
- Sort students by average (descending) using nested loops (no built-in sort).
- Print a ranked table with position, name, average, and grade"""

student_data = [
    ("Alice",    [85, 90, 88, 92]),
    ("Brian",    [78, 82, 80, 75]),
    ("Cynthia",  [95, 91, 97, 94]),
    ("David",    [68, 72, 70, 65]),
    ("Ella",     [88, 84, 90, 86]),
    ("Frank",    [55, 60, 58, 62]),
    ("Grace",    [73, 77, 75, 79]),
    ("Henry",    [92, 89, 94, 90]),
    ("Ivy",      [81, 85, 83, 87]),
    ("Jack",     [64, 69, 66, 70])
]

#my_list = [ 20, 30, 40, 60, 30, 10]
def calculate_average(score_list):
    return round(sum(score_list)/len(score_list), 2)


#print(calculate_average(my_list))
def get_grade(my_average):
    if my_average >= 70:
        return "A, Excellent grade!!"
    elif my_average >= 60 and my_average <= 69:
        return "B, Very Good!"
    elif my_average >= 50 and my_average <= 59:
        return "C, Fair"
    elif my_average >= 45 and my_average <= 49:
        return "D, Pass"
    else:
        return "F, Fail"
    
def my_sort(this_list):
    n = len (this_list)
    for i in range( n - 1):
        max_index = i
        for j in range (i + 1, n):
            if this_list [j] > this_list [max_index]:
                max_index = j
        this_list [i], this_list [max_index] = this_list [max_index], this_list[i]
    return this_list

def rank_students(student_data):
    average_list = []
    dict_name_score = {}
    for data in student_data:
        dict_name_score[calculate_average(data[1])] = data[0]
        average = calculate_average(data[1])
        average_list.append(average)
    print(dict_name_score)
    sorted_average_list = my_sort(average_list)
    for average in average_list:
        my_index = sorted_average_list.index(average)
        position = my_index + 1
        print(f"{position:<7}{dict_name_score[average]:<15}{average:>8.3f} {get_grade(average):^8}")

print(rank_students(student_data))
