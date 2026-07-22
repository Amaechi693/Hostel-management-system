import Database.database as db

def view_complaints():
    if not db.complaints:
        print("No complaints available")
        return

    for index, complaint in enumerate(db.complaints, start=1):

        print(f"\nComplaint #{index}")
        print(f"Student: {complaint['student_name']}")
        print(f"Message: {complaint['message']}")
        print(f"Status: {complaint['status']}")