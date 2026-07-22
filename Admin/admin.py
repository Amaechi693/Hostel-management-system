import Database.database as db


from Admin.add_rooms import add_room
from Admin.allocate_room import allocate_room
from Admin.delete_rooms import delete_room
from Admin.remove_std_fr_room import remove_stduent_from_room
from Admin.view_complaints import view_complaints
from Admin.view_rooms import view_rooms
from Admin.search_rooms import search_rooms
from Admin.resolve_complaints import resolve_complaint



def admin_dashboard():
    if not db.current_user:
        print("Login required!")
        return
    
    if db.students[db.current_user]["role"] != "admin":
        print("Access denied, Admin only")
        return
    
    while True:
        print("=============== ADMIN DASHBOARD ==============")
        print(" ")
        print("1. Add room")
        print("2. Allocate Room")
        print("3. Remove student")
        print("4. View rooms")
        print("5. Search room")
        print("6. Delete room")
        print("7. View complaints")
        print("8. Resolve complaints")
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
            view_complaints()
        elif choice == "8":
            resolve_complaint()
        elif choice == "0":
            print("Exiting system...........")
            break

        else:
            print("Invalid option")