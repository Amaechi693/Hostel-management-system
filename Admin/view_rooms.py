import Database.database as db

def view_rooms():
    if not db.current_user:
     print("You need to login first")
     return

    if not db.rooms:
     print("No rooms available")
     return

    for room_no, room_info in db.rooms.items():
        print("========= ALL ROOMS ============")
        print(f"\n Room number: {room_no}")
        print(f" Room capacity: {room_info['capacity']}")
        print(f"Occupants: {room_info['occupants']}")
        print("======================================")