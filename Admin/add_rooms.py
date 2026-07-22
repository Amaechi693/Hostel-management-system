import Database.database as db
from Database.save_data import save_data

import random

def add_room():
     if not db.current_user:
        print("Login required")
        return

     if db.students[db.current_user]["role"] != "admin":
        print("Access denied: Admin only")
        return


     room_no = input("Enter room number: ")
     capacity = int(input("Enter room capacity (0-6): "))

     if room_no in db.rooms:
        print("Room number already exist")
        return
    
     while True:
        room_no = "BU" + str(random.randint(1111, 9999))
        if room_no not in db.rooms:
             break
        
        db.rooms[room_no] = {
            "room number" : room_no,
            "capacity" : capacity,
            "occupants" : []
        }

        save_data()

        print(F"Room No: {room_no} Added successfully")
        print("====================================")