import Database.database as db

def search_rooms():
    room_no = input("Enter Room number: ")

    if room_no in db.rooms:
        room = db.rooms[room_no]

        print("========= Room Found ============")
        print(f"Room number: {room_no}")
        print(f"Room capacity: {room['capacity']}")
        print(f"Occupants: {room['occupants']}")

    else:
        print("Room not found")