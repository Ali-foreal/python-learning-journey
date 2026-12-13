students = []


def add_student():

    student = {
        "name": input("Enter name: "),
        "age": input("Enter age: "),
        "ID": input("Enter ID: ")
    }

    grades = list(map(int, input("Grades: ").split(" ")))
    student["grades"] = grades

    majmoo = 0
    tedad = 0

    for i in grades:
        tedad += 1
        majmoo += i

    moadel = round(majmoo / tedad, 2)
    student["moadel"] = moadel

    students.append(student)

    print("Student added successfully!")


def find_top(students):

    if len(students) == 0:
        print("There are no students.")
        return

    top = students[0]["moadel"]

    for student in students:
        if student["moadel"] > top:
            top = student["moadel"]

    print(f"Top moadel = {top}")


def find_last(students):

    if len(students) == 0:
        print("There are no students.")
        return

    last = students[0]["moadel"]

    for student in students:
        if student["moadel"] < last:
            last = student["moadel"]

    print(f"Worst moadel = {last}")


def search(students):

    search_goal = input("Search a name... ")

    found = False

    for student in students:

        if search_goal.lower() in student["name"].lower():

            print("\nName:", student["name"])
            print("Age:", student["age"])
            print("ID:", student["ID"])
            print("Moadel:", student["moadel"])

            found = True

    if not found:
        print("Student not found.")


def get_top_students(students):

    top_students = list(
        filter(
            lambda student: student["moadel"] > 17,
            students
        )
    )

    if len(top_students) == 0:
        print("No student has an average above 17.")
        return

    for student in top_students:
        print(student["name"])


def name_extractor(students):

    students_names = [
        student["name"]
        for student in students
    ]

    return students_names


def main_menu():

    while True:

        choice = int(input(
            "\n1. Add student\n"
            "2. Search student\n"
            "3. Show top student\n"
            "4. Show worst student\n"
            "5. Show students with average > 17\n"
            "6. Show all student names\n"
            "7. Exit\n"
            "Choose: "
        ))

        if choice == 1:
            add_student()

        elif choice == 2:
            search(students)

        elif choice == 3:
            find_top(students)

        elif choice == 4:
            find_last(students)

        elif choice == 5:
            get_top_students(students)

        elif choice == 6:
            print(name_extractor(students))

        elif choice == 7:
            print("Goodbye!")
            break

        else:
            print("Please choose between 1 and 7.")


main_menu()