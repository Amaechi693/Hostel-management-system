from Database.database import students
from Database.save_data import save_data

def create_default_admin():
    if "00000" not in students:
        students["00000"] = {
            "name" : "admin",
            "password" : "admin123",
            "role" : "admin"
        }
        save_data()