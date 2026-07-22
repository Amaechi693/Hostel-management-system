from menu import menu
from Database.load_data import load_data
from Auth.create_default_admin import create_default_admin

from Auth.create_account import create_account
from Auth.login import login
from Auth.logout import logout
from Students.pay_fee import pay_fee
from Students.check_fee_balance import check_fee_balance
from Students.submit_complaints import submit_complaints
from Students.view_rooms import view_rooms
from Students.search_rooms import search_rooms


load_data()
create_default_admin()

while True:
        menu()

        choice = input("Enter option (0-8): ")

        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "3":
            logout()
        elif choice == "4":
            pay_fee()
        elif choice == "5":
            check_fee_balance()
        elif choice == "6":
            submit_complaints()
        elif choice == "7":
            view_rooms()
        elif choice == "8":
            search_rooms()
        elif choice == "0":
            print("Exiting program...............")
            break
        else:
            print("Invalid option")

        

    