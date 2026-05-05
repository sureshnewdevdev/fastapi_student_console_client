"""
FastAPI Student API - Python Console Consumer App

This console application consumes the following FastAPI endpoints:

GET     /
GET     /students
GET     /students/{student_id}
POST    /students
PUT     /students/{student_id}
DELETE  /students/{student_id}

Before running this client, make sure your FastAPI API is running:

    uvicorn main:app --reload

Default API URL:
    http://127.0.0.1:8000
"""

import requests


BASE_URL = "http://127.0.0.1:8000"


def print_line():
    print("-" * 60)


def check_api_home():
    """Call the default API route."""
    try:
        response = requests.get(f"{BASE_URL}/")
        response.raise_for_status()
        print("\nAPI Home Response:")
        print(response.json())
    except requests.exceptions.RequestException as error:
        print("\nError: Could not connect to FastAPI server.")
        print("Please make sure the API is running using:")
        print("uvicorn main:app --reload")
        print(f"Details: {error}")


def get_all_students():
    """Call GET /students."""
    try:
        response = requests.get(f"{BASE_URL}/students")
        response.raise_for_status()

        students = response.json()

        print("\nAll Students:")
        print_line()

        if not students:
            print("No students found.")
            return

        for student in students:
            print(f"ID     : {student['id']}")
            print(f"Name   : {student['name']}")
            print(f"Course : {student['course']}")
            print(f"Email  : {student['email']}")
            print_line()

    except requests.exceptions.RequestException as error:
        print(f"\nError while fetching students: {error}")


def get_student_by_id():
    """Call GET /students/{student_id}."""
    try:
        student_id = int(input("\nEnter student ID: "))

        response = requests.get(f"{BASE_URL}/students/{student_id}")

        if response.status_code == 404:
            print("Student not found.")
            return

        response.raise_for_status()
        student = response.json()

        print("\nStudent Details:")
        print_line()
        print(f"ID     : {student['id']}")
        print(f"Name   : {student['name']}")
        print(f"Course : {student['course']}")
        print(f"Email  : {student['email']}")
        print_line()

    except ValueError:
        print("Invalid input. Student ID must be a number.")
    except requests.exceptions.RequestException as error:
        print(f"\nError while fetching student: {error}")


def create_student():
    """Call POST /students."""
    try:
        print("\nEnter New Student Details")
        print_line()

        student = {
            "id": int(input("Student ID: ")),
            "name": input("Name: "),
            "course": input("Course: "),
            "email": input("Email: ")
        }

        response = requests.post(f"{BASE_URL}/students", json=student)

        if response.status_code == 400:
            print(response.json().get("detail", "Student already exists."))
            return

        if response.status_code == 422:
            print("Validation error. Please check the input values.")
            print(response.json())
            return

        response.raise_for_status()

        print("\nStudent created successfully:")
        print(response.json())

    except ValueError:
        print("Invalid input. Student ID must be a number.")
    except requests.exceptions.RequestException as error:
        print(f"\nError while creating student: {error}")


def update_student():
    """Call PUT /students/{student_id}."""
    try:
        student_id = int(input("\nEnter existing student ID to update: "))

        print("\nEnter Updated Student Details")
        print_line()

        updated_student = {
            "id": int(input("New Student ID: ")),
            "name": input("New Name: "),
            "course": input("New Course: "),
            "email": input("New Email: ")
        }

        response = requests.put(f"{BASE_URL}/students/{student_id}", json=updated_student)

        if response.status_code == 404:
            print("Student not found.")
            return

        if response.status_code == 422:
            print("Validation error. Please check the input values.")
            print(response.json())
            return

        response.raise_for_status()

        print("\nStudent updated successfully:")
        print(response.json())

    except ValueError:
        print("Invalid input. Student ID must be a number.")
    except requests.exceptions.RequestException as error:
        print(f"\nError while updating student: {error}")


def delete_student():
    """Call DELETE /students/{student_id}."""
    try:
        student_id = int(input("\nEnter student ID to delete: "))

        response = requests.delete(f"{BASE_URL}/students/{student_id}")

        if response.status_code == 404:
            print("Student not found.")
            return

        response.raise_for_status()

        print("\nDelete Response:")
        print(response.json())

    except ValueError:
        print("Invalid input. Student ID must be a number.")
    except requests.exceptions.RequestException as error:
        print(f"\nError while deleting student: {error}")


def show_menu():
    print("\nFastAPI Student API - Console Client")
    print_line()
    print("1. Check API Home")
    print("2. Get All Students")
    print("3. Get Student By ID")
    print("4. Create New Student")
    print("5. Update Student")
    print("6. Delete Student")
    print("0. Exit")
    print_line()


def main():
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            check_api_home()
        elif choice == "2":
            get_all_students()
        elif choice == "3":
            get_student_by_id()
        elif choice == "4":
            create_student()
        elif choice == "5":
            update_student()
        elif choice == "6":
            delete_student()
        elif choice == "0":
            print("Thank you. Exiting console app.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()