import Database.database as db
from Database.save_data import save_data

def submit_complaints():
    if not db.current_user:
        print("Login required")
        return
    
    complaint = input("Enter complaint message: ")

    complaint = [
        {
        "student_id": db.current_user,
        "student_name": db.students[db.current_user]["name"],
        "message": complaint,
        "status": "Pending"
        }
    ]
    db.complaints.append(complaint)
    save_data()

    print("Complaint sent, you will be attended shortly")