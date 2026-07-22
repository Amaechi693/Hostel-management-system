import Database.database as db
from Database.save_data import save_data

def remove_stduent_from_room():
    student_id = input("Enter student ID: ")

    if student_id not in db.students:
        print(f"{student_id} not found")
        return
    
    if db.students[student_id]["room"] == None:
        print(f"{student_id} is not assigned to a room")
        return
    
    room_no = db.students[student_id]["room"]
    db.rooms[room_no]["occupants"].remove(student_id)
    db.students[student_id]["room"] = None

    save_data()

    print("Student removed successfully")