import Database.database as db
from Admin.admin import admin_dashboard


def login():
     if db.current_user:
        print("You are already logged in")
        return
     
     student_id = input("Enter your student ID: ")
     password = input("Enter password: ")

     if student_id in db.students:
        if db.students[student_id]["password"] == password:
            db.current_user = student_id

            print(f"\n Welcome {db.students[student_id]['name']}")
            print("Login successfull")

            if db.students[student_id]["role"] == "admin":
                print("Redirecting to admin dashboard................")
                admin_dashboard()
                return
        else:
            print("Incorrect password")   
     else:
          print("Student not found")