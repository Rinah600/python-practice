# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# age = age * 2
# # print(f"Hello {name}, you are {age} years old.")
# if age > 18:
#     print("You are an adult.")
# else:
#     print("You are a minor.")

# def greet(name):
#     print(f"My name is {name}")
# greet("Rinah")
# greet("Namanya")

# def area_of_circle(radius):
#     pi = 3.14159
#     area = pi * radius ** 2
#     return area
# def area_of_rectangle(length, width):
#     area = length * width
#     return area

# area_circle = area_of_circle(5)
# area_rectangle = area_of_rectangle(4, 6)
# print(f"Area of circle: {area_circle}")
# print(f"Area of rectangle: {area_rectangle}")

# evens = [1,2,3,9,3,3,4,5,5,6,7,6]
# # for x in range(10):
# #     if x % 2 == 0:
# #         evens.append(x)
# # evens.remove(2)
# # evens.append(10)
# even_nums = list(set(evens))
# # evens.remove(3)
# even_nums.sort()
# print(even_nums)

students = []


# Function to add a student
def add_student():
    name = input("Enter your name: ")
    registration_number = input("Enter your registration number: ")
    course = input("Enter your course: ")
    year = input("Enter your year of study: ")

    student = {
        'name' : name,
        'registration_number': registration_number,
        'course': course,
        'year': year
    }

    students.append(student)
    print("Student added successfully!")


# Function to view students
def view_students():
    if not students:
        print("No students registered.")

    else:
        print("\nRegistered Students:")

        for student in students:
            print(student)


# Update student


def update_student():
    reg_number = input("Enter registration number of student to update: ")

    for student in students:
        if reg_number == student['registration_number']:

            print("\nStudent found!")
            print(student)

            print("\nEnter new details (press Enter to keep the current value)")

            name = input(f"Enter new name [{student['name']}]: ")
            course = input(f"Enter new course [{student['course']}]: ")
            year = input(f"Enter new year [{student['year']}]: ")

            if name:
                student['name'] = name

            if course:
                student['course'] = course

            if year:
                student['year'] = year

            print("\nStudent updated successfully!")
            print(student)
            return

    print("Student not found!")




# Function to delete a student
def delete_student():
    reg_number = input("Enter registration number of student to delete: ")
    for student in students:
        if student[1] == reg_number:
            students.remove(student)
            print("Student deleted successfully!")
            return
    else:
        print("Student not found!")


# Main menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. View students")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Try again.")
        