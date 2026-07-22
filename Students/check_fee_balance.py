import Database.database as db
from Database.save_data import save_data

def check_fee_balance():
    if not db.current_user:
        print("Login required")
        return
    
    print("========= Balance ============")
    print(f"Student: {db.students[db.current_user]['name']}")
    print(f"Outstanding balance: {db.students[db.current_user]['fee_balance']:,.2f}")
    print("============================")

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