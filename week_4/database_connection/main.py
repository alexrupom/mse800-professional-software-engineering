from database import create_tables
from user_manager import add_user, view_users, search_user, delete_user, advance_search_user, enroll_to_course, search_user_and_courser
from course_manager import add_course, view_courses

def menu():
    print("\n==== User Manager ====")
    print("1. Add User")
    print("2. View All Users")
    print("3. Search User by Name")
    print("4. Advance Search by ID and Name")
    print("5. Delete User by ID")
    print("6. Add Course")
    print("7. View All Courses")
    print("8. Enrol User to Course")
    print("9. Seach Users by Name and Course ID")
    print("0. Exit")

def main():
    create_tables()
    while True:
        menu()
        choice = input("Select an option (0-7): ")
        if choice == '1':
            name = input("Enter name: ")
            email = input("Enter email: ")
            add_user(name, email)
        elif choice == '2':
            users = view_users()
            for user in users:
                print(user)
        elif choice == '3':
            name = input("Enter name to search: ")
            users = search_user(name)
            for user in users:
                print(user)
        elif choice == '4':
            id = input("Enter ID to search: ")
            name = input("Enter name to search: ")
            users = advance_search_user(id, name)
            for user in users:
                print(user)
        elif choice == '5':
            user_id = int(input("Enter user ID to delete: "))
            delete_user(user_id)
        elif choice == '6':
            name = input("Enter name: ")
            unit = input("Enter unit: ")
            add_course(name, unit)
        elif choice == '7':
            courses = view_courses()
            for course in courses:
                print(course)
        elif choice == '8':
            user_id = input("Enter User ID: ")
            course_id = input("Enter Course ID: ")
            enroll_to_course(user_id, course_id)
        elif choice == '9':
            user_name = input("Enter User Name: ")
            course_id = input("Enter Course ID: ")
            search_user_and_courser(user_name, course_id)
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
