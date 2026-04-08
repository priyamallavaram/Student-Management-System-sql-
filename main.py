from database import create_table
from models import Student
import services as s

def menu():
    create_table()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Dashboard")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                sid = int(input("Enter ID: "))
                name = input("Enter Name: ")

                # Name validation
                if not name.isalpha():
                    raise ValueError("Name must contain only letters!")

                age = int(input("Enter Age: "))
                course = input("Enter Course: ")
                marks = int(input("Enter Marks: "))
                attendance = int(input("Enter Attendance (%): "))

                student = Student(sid, name, age, course, marks, attendance)
                s.add_student(student)

            except Exception as e:
                print(" Error:", e)

        elif choice == "2":
            s.view_students()

        elif choice == "3":
            try:
                sid = int(input("Enter ID to search: "))
                s.search_student(sid)
            except:
                print(" Invalid ID")

        elif choice == "4":
            try:
                sid = int(input("Enter ID to update: "))

                print("\nWhat do you want to update?")
                print("1. Name")
                print("2. Age")
                print("3. Course")
                print("4. Marks")
                print("5. Attendance")

                update_choice = input("Enter choice: ")

                if update_choice == "1":
                    new_value = input("Enter new name: ")
                    s.update_name(sid, new_value)

                elif update_choice == "2":
                    new_value = int(input("Enter new age: "))
                    s.update_age(sid, new_value)

                elif update_choice == "3":
                    new_value = input("Enter new course: ")
                    s.update_course(sid, new_value)

                elif update_choice == "4":
                    new_value = int(input("Enter new marks: "))
                    s.update_marks(sid, new_value)

                elif update_choice == "5":
                    new_value = int(input("Enter new attendance: "))
                    s.update_attendance(sid, new_value)

                else:
                    print(" Invalid choice")

            except Exception as e:
                print(" Error:", e)

        elif choice == "5":
            try:
                sid = int(input("Enter ID to delete: "))
                s.delete_student(sid)
            except:
                print(" Invalid ID")

        elif choice == "6":
            s.dashboard()

        elif choice == "7":
            print(" Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


# ✅ IMPORTANT: This runs the program
if __name__ == "__main__":
    print("Program started successfully!")
    menu()
