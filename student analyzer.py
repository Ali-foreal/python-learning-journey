students =[]

def add_student():
    
    student = {
    "name" : input("enter name: "),
    "age" : input("enter age: "),
    "ID" : input("enter ID: ")    
    }
    grades =list(map(int , input("grades: ").split(" ")))
    student["grades"] = grades
    
    majmoo = 0
    tedad = 0
    
    for i in grades :
        tedad += 1
        majmoo += i
        
    moadel = round(majmoo / tedad , 2)
    student["moadel"] = moadel
    
    students.append(student)

    add_again = input("do you whant to add student?(yes/no) ")
    if add_again.lower()=="yes" :
        add_student()
    else:        
        print(students)
#------------------------------------------------------------------------------
def find_top(students):
    top = 0 
    for student in students:
        if student["moadel"]>top:
            top = student["moadel"]
    print(f"top moadel ={top}")
#------------------------------------------------------------------------------
def find_last(students):
    last = 20 
    for student in students:
        if student["moadel"]<last:
            last = student["moadel"]
    print(f"worst moadel ={last}")
#------------------------------------------------------------------------------
def search(students):
    search_goal = input("search a name...")
    for student in students:    
        if search_goal.lower() in student["name"].lower():
            print(student["name"])
            print(student["age"])
            print(student["ID"])
#------------------------------------------------------------------------------
def get_top_students(students):
    top_students = []
    for student in students :
        if student["moadel"] >= 17:
            top_students.append(student["name"])

    if len(top_students) == 0:
        print("No student has an average above 17.")
        return

    for i in top_students:
        print(i)
#------------------------------------------------------------------------------          
def name_extractor(students):
    students_names = []
    for student in students:
        students_names.append(student["name"])
    return students_names
#------------------------------------------------------------------------------            

def main_meniu():
    while True:
        choice = int(input(
            "\n1. Add student\n"
            "2. Search student\n"
            "3. Show top student\n"
            "4. Show worst student\n"
            "5. Show students with average > 17\n"
            "6. Show all student names\n"
            "7. Exit"
            "Choose: "
        ))
            
        
            
        
        if choice == 1:
            print(add_student())
        elif choice == 2:
            print(search(students))
        elif choice == 3:
            print(find_top(students))
        elif choice == 4:
            print(find_last(students))
        elif choice == 5:
            print(get_top_students(students))
        elif choice == 6:
            print(name_extractor(students))
        elif choice == 7:
            print("Please start again choose between 1 and 7.")
            break

            
    
main_meniu()