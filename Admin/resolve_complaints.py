import Database.database as db
from Admin.view_complaints import view_complaints
from Database.save_data import save_data

def resolve_complaint():
    view_complaints()

    try:
        complaint_number = int(input("Enter complaint number: "))

    except ValueError:
        print("Invalid input")
        return

    if complaint_number < 1 or complaint_number > len(db.complaints):
        print("Complaint not found")
        return

    db.complaints[complaint_number - 1]["status"] = "Resolved"

    save_data()

    print("Complaint resolved successfully")
    