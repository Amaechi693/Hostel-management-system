import Database.database as db
from Database.save_data import save_data


def delete_room():
    if not db.current_user:
        print("You need to login first")
        return
    
    if db.students[db.current_user]["role"] != "admin":
        print("Access denied, Admin's only")
        return

    room_no = input("Enter room number: ")

    if room_no in db.rooms:
        db.rooms.pop(room_no)

        print(f"{room_no} Is no longer available")

        save_data()
    else:
        print(f"{room_no} does not exist")