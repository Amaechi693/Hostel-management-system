import Database.database as db

def logout():
    if db.current_user:
         print(f"{db.students[db.current_user]['name']} Logged out successfully")
         db.current_user = None
    else:
         print("No user logged in")