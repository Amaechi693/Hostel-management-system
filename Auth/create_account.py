from Database.database import students
from Database.save_data import save_data
import random

def create_account():
    name = input("Enter your full name: ")
    department = input("Enter department: ")
    password = input("Enter password: ")

    for student in students.values():
        if student["name"] == name:
            print("Student already exists")
            return

    while True:
        hostel_id = "H" + str(random.randint(111, 999))
        if hostel_id not in students:
            break

    while True:
        student_id = "A" + str(random.randint(1000, 9999))
        if student_id not in students:
            break

    students[student_id] = {
        "name": name,
        "department": department,
        "password": password,
        "room": None,
        "role": "user",
        "fee_balance": 5000000
    }

    save_data()

    print("\n=============== Registration Successful ======================")
    print(f"HOSTEL ID: {hostel_id}")
    print(f"STUDENT ID: {student_id}")