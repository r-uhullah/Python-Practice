students = [
    {"name": "Alex", "marks": [85, 90, 78]},
    {"name": "Sam", "marks": [70, 65, 80]},
    {"name": "John", "marks": [95, 92, 88]},
    {"name": "Mike", "marks": [70, 80, 90]},
]


def process_students(students, operation):
    result = [operation(student) for student in students]
    return result


def get_average(student):
    marks_list = student["marks"]

    result = sum(marks_list) / len(marks_list)
    return result

def show_students(students):
    for index, student in enumerate(students, start=1):
        print(index, student["name"], get_average(student))

# show_students(students)
average = process_students(students, get_average)
print(average)

names = process_students(
    students,
    lambda student: student["name"]
)
print(names)


sorted_average = sorted(
    students,
    key=get_average,
)

my_list = [obj["name"] for obj in sorted_average]
print(my_list)
