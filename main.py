from student import Student
import database

database.create_table()

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        sid = int(input("ID: "))
        name = input("Name: ")
        age = int(input("Age: "))
        course = input("Course: ")

        s = Student(sid, name, age, course)
        database.add_student(s)
        print("Student Added")

    elif choice == "2":
        for s in database.view_students():
            print(s)

    elif choice == "3":
        sid = int(input("ID: "))
        name = input("New Name: ")
        database.update_student(sid, name)

    elif choice == "4":
        sid = int(input("ID: "))
        database.delete_student(sid)

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
