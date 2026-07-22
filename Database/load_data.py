import json


def load_data():
    global students, rooms, complaints

    try:
        with open("hostel_data.json", "r") as file:
            data = json.load(file)

            students = data.get("students", {})
            rooms = data.get("rooms", {})
            complaints = data.get("complaints", [])

    except (FileNotFoundError, json.JSONDecodeError):
        students = {}
        rooms = {}
        complaints = []