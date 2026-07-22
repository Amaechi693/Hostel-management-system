import Database.database as db
from Database.save_data import save_data

def pay_fee():
    if not db.current_user:
        print("Login required")
        return
    
    try:
        amount = float(input("Enter amount to pay: "))

        if amount <= 0:
            print("Amount cannot be less than zero")
            return
        
    except ValueError:
        print("Invalid input")
        return

    db.students[db.current_user]["fee_balance"] -= amount

    if db.students[db.current_user]["fee_balance"] < 0:
        db.students[db.current_user]["fee_balance"] = 0

    save_data()

    print("Payment successfull")
    print(f"Remaning balance: {db.students[db.current_user]['fee_balance']:,.2f}")