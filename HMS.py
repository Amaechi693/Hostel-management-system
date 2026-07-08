import json
import random

students = {}
rooms = {}
complaints = []
current_user = None

def save_data():
    data = {
        "students": students,
        "rooms": rooms,
        "complaints": complaints
    }

    with open("hostel_data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    global students, rooms, complaints

    try:
        with open("hostel_data.json", "r") as file:
            data = json.load(file)

            students = data.get("students", {})
            rooms = data.get("rooms", {})
            complaints = data.get("complaints", [])

    except (FileNotFoundError, json.JSONDecodeError):
        students = {}
        rooms = {}
        complaints = []


def register_student():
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

def login():
     global current_user

     if current_user:
        print("You are already logged in")
        return
     
     student_id = input("Enter your student ID: ")
     password = input("Enter password: ")

     if student_id in students:
        if students[student_id]["password"] == password:
            current_user = student_id

            print(f"\n Welcome {students[student_id]['name']}")
            print("Login successfull")

            if students[student_id]["role"] == "admin":
                print("Redirecting to admin dashboard................")
                admin_dashboard()
                return
        else:
            print("Incorrect password")   
     else:
          print("Student not found")
          

def logout():
    global current_user

    if current_user:
         print(f"{students[current_user]['name']} Logged out successfully")
         current_user = None
    else:
         print("No user logged in")


def add_room():
     if not current_user:
        print("Login required")
        return

     if students[current_user]["role"] != "admin":
        print("Access denied: Admin only")
        return


     room_no = input("Enter room number: ")
     capacity = int(input("Enter room capacity (0-6): "))

     if room_no in rooms:
        print("Room number already exist")
        return
    
     while True:
        room_no = "BU" + str(random.randint(1111, 9999))
        if room_no not in rooms:
             break
        
        rooms[room_no] = {
            "room number" : room_no,
            "capacity" : capacity,
            "occupants" : []
        }

        save_data()

        print(F"Room No: {room_no} Added successfully")
        print("====================================")

def view_rooms():
    if not current_user:
     print("You need to login first")
     return

    if not rooms:
     print("No rooms available")
     return

    """for room_no, room_info in rooms.items():
        print("========= ALL ROOMS ============")
        print(f"\n Room number: {room_no}")
        print(f" Room capacity: {room_info['capacity']}")
        print(f"Occupants: {room_info['occupants']}")
        print("======================================")"""

def search_rooms():
    room_no = input("Enter Room number: ")

    if room_no in rooms:
        room = rooms[room_no]

        print("========= Room Found ============")
        print(f"Room number: {room_no}")
        print(f"Room capacity: {room['capacity']}")
        print(f"Occupants: {room['occupants']}")

    else:
        print("Room not found")

def delete_room():
    if not current_user:
        print("You need to login first")
        return
    
    if students[current_user]["role"] != "admin":
        print("Access denied, Admin's only")
        return

    room_no = input("Enter room number: ")

    if room_no in rooms:
        rooms.pop(room_no)

        print(f"{room_no} Is no longer available")

        save_data()
    else:
        print(f"{room_no} does not exist")


def create_default_admin():
    if "00000" not in students:
        students["00000"] = {
            "name" : "admin",
            "password" : "admin123",
            "role" : "admin"
        }
        save_data()

def admin_dashboard():
    if not current_user:
        print("Login required!")
        return
    
    if students[current_user]["role"] != "admin":
        print("Access denied, Admin only")
        return
    
    while True:
        print("=============== ADMIN DASHBOARD ==============")
        print("1. Add room")
        print("2. Allocate Room")
        print("3. Remove student")
        print("4. View rooms")
        print("5. Search room")
        print("6. Delete room")
        print("7. Check fee balance")
        print("8. View complaints")
        print("9. Resolve complaints")
        print("0. Exit")
        print("===============================================")


        choice = input("Enter option (0-7): ")

        if choice == "1":
            add_room()
        elif choice == "2":
            allocate_room()
        elif choice == "3":
            remove_stduent_from_room
        elif choice == "4":
           view_rooms
        elif choice == "5":
            search_rooms()
        elif choice == "6":
            delete_room()
        elif choice == "7":
            check_fee_balance()
        elif choice == "8":
            view_complaints()
        elif choice == "9":
            resolve_complaint()
        elif choice == "0":
            print("Exiting system...........")
            break

        else:
            print("Invalid option")

def allocate_room():    
    student_id = input("Enter your student ID: ")
    room_no = input("Enter Room numner: ")

    if student_id not in students:
        print("No student found!")
        return
    
    if room_no not in rooms:
        print("Room not found!")
        return
    
    if students[student_id]["room"] is not None:
        print("Student already has a room")
        return
    
    if len(rooms[room_no]["occupants"]) >= rooms[room_no]["capacity"]:
        print("Room is full")
        return
    
    rooms[room_no]["occupants"].append(student_id)

    students[student_id]["room"] = room_no
    save_data()

    print("=========== ROOM ALLOCATION SUCCESSFULL ===========")
    print(f"Student: {students[student_id]['name']} allocated.")
    print(f"Room: {room_no}")
    print("===================================================")

def remove_stduent_from_room():
    student_id = input("Enter student ID: ")

    if student_id not in students:
        print(f"{student_id} not found")
        return
    
    if students[student_id]["room"] == None:
        print(f"{student_id} is not assigned to a room")
        return
    
    room_no = students[student_id]["room"]
    rooms[room_no]["occupants"].remove(student_id)
    students[student_id]["room"] = None

    save_data()

    print("Student removed successfully")

def pay_fee():
    if not current_user:
        print("Login required")
        return
    
    try:
        amount = float(input("Enter amount to pay: "))

        if amount <= 0:
            print("Amount cannot be less than zero")
            return
        
    except ValueError:
        print("Invalid input")
        return

    students[current_user]["fee_balance"] -= amount

    if students[current_user]["fee_balance"] < 0:
        students[current_user]["fee_balance"] = 0

    save_data()

    print("Payment successfull")
    print(f"Remaning balance: {students[current_user]['fee_balance']:,.2f}")


def check_fee_balance():
    if not current_user:
        print("Login required")
        return
    
    print("========= Balance ============")
    print(f"Student: {students[current_user]['name']}")
    print(f"Outstanding balance: {students[current_user]['fee_balance']:,.2f}")
    print("============================")

def submit_complaints():
    if not current_user:
        print("Login required")
        return
    
    complaint = input("Enter complaint message: ")

    complaint = [
        {
        "student_id": current_user,
        "student_name": students[current_user]["name"],
        "message": complaint,
        "status": "Pending"
        }
    ]
    complaints.append(complaint)
    save_data()

    print("Complaint sent, you will be attended shortly")

def view_complaints():
    if not complaints:
        print("No complaints available")
        return

    for index, complaint in enumerate(complaints, start=1):

        print(f"\nComplaint #{index}")
        print(f"Student: {complaint['student_name']}")
        print(f"Message: {complaint['message']}")
        print(f"Status: {complaint['status']}")

def resolve_complaint():
    view_complaints()

    try:
        complaint_number = int(input("Enter complaint number: "))

    except ValueError:
        print("Invalid input")
        return

    if complaint_number < 1 or complaint_number > len(complaints):
        print("Complaint not found")
        return

    complaints[complaint_number - 1]["status"] = "Resolved"

    save_data()

    print("Complaint resolved successfully")
    

def menu():
    print("=========== Hostel Management System Dashboard (HMS) ==============")
    print("1. Register")
    print("2. Login")
    print("3. Logout")
    print("4. Pay fees")
    print("5. Check fee balance")
    print("6. Submit Complaint")
    print("7. View rooms")
    print("8. Search rooms")
    print("0. Exit")
    print("===================================================")

load_data()
create_default_admin()

while True:
        menu()

        choice = input("Enter option (0-8): ")

        if choice == "1":
            register_student()
        elif choice == "2":
            login()
        elif choice == "3":
            logout()
        elif choice == "4":
            pay_fee()
        elif choice == "5":
            check_fee_balance()
        elif choice == "6":
            submit_complaints()
        elif choice == "7":
            view_rooms()
        elif choice == "8":
            search_rooms()
        elif choice == "0":
            print("Exiting program...............")
            break
        else:
            print("Invalid option")

        

    