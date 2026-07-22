import Database.database as db
from Database.save_data import save_data

def allocate_room():    
    student_id = input("Enter your student ID: ")
    room_no = input("Enter Room numner: ")

    if student_id not in db.students:
        print("No student found!")
        return
    
    if room_no not in db.rooms:
        print("Room not found!")
        return
    
    if db.students[student_id]["room"] is not None:
        print("Student already has a room")
        return
    
    if len(db.rooms[room_no]["occupants"]) >= db.rooms[room_no]["capacity"]:
        print("Room is full")
        return
    
    db.rooms[room_no]["occupants"].append(student_id)

    db.students[student_id]["room"] = room_no
    save_data()

    print("=========== ROOM ALLOCATION SUCCESSFULL ===========")
    print(f"Student: {db.students[student_id]['name']} allocated.")
    print(f"Room: {room_no}")
    print("===================================================")