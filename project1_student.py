#Month 2:
#Week 1:
#PROJECT 1: Student Record Management System
#Objective
#Build a system to store, retrieve, and manage student records using Python.

#Requirements
#Your program should:
#Display a menu with options:


#Add a new student


#View all students

#Allow editing and deleting a student record.


#Prevent duplicate student names.


#Use a CSV file instead of a text file.


#Search for a student by name


#Exit the program


#Store student records in a file called students.csv.


#Use functions for each operation.


#Use exception handling to manage:


#Invalid input


#Missing file errors


#Use the with keyword for file operations.

import csv

FILE_NAME = "students.csv"


# Function to read students from CSV
def read_students():
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader, None) 
            for row in reader:
                students.append(row)
    except FileNotFoundError:
        print("students.csv file not found. A new one will be created.")
    return students


# Function to write students to CSV
header = ["Name", "Age", "Course", "Program",]
def write_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(students)


# Add a new student
def add_student():
    name = input("Enter student name here: ")

    students = read_students()

    for student in students:
        if student[0].lower() == name.lower():
            print("Student already exists!")
            return

    age = input("Enter student age here: ")
    course = input("Enter student course here: ")
    program = input("Enter student program here: ")

    students.append([name, age, course, program])
    write_students(students)

    print("Student added successfully.")


# View all students
def view_students():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    print("\nStudent Records:")
    for student in students:
        print("Name:", student[0], "Age:", student[1], "Course:", student[2])


# Search student
def search_student():
    name = input("Enter student name here to search: ").lower()

    students = read_students()

    for student in students:
        if student[0].lower() == name:
            print("Student Found:", student)
            return

    print("Student not found.")


# Edit student
def edit_student():
    name = input("Enter student name here to edit: ").lower()

    students = read_students()

    for student in students:
        if student[0].lower() == name:
            student[0] = input("Enter student new name here: ")
            student[1] = input("Enter student new age here: ")
            student[2] = input("Enter student new course here: ")
            student[3] = input("Enter student new program here: ")
            write_students(students)
            print("Student record updated.")
            return

    print("Student not found.")


# Delete student
def delete_student():
    name = input("Enter student name to delete: ").lower()

    students = read_students()

    new_students = []

    for student in students:
        if student[0].lower() != name:
            new_students.append(student)

    if len(new_students) == len(students):
        print("Student not found.")
    else:
        write_students(students)
        print("Student deleted successfully.")


# Menu system
def menu():
    while True:
        print("\n---- Student Record System ----")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Edit Student")
        print("5. Delete Student")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()
            elif choice == 2:
                view_students()
            elif choice == 3:
                search_student()
            elif choice == 4:
                edit_student()
            elif choice == 5:
                delete_student()
            elif choice == 6:
                print("Program exited.")
                break
            else:
                print("Invalid option.")

        except ValueError:
            print("Invalid input! Please enter a number.")
menu()