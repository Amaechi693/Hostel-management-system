from Database.database import (
    students,
    rooms,
    complaints
)

import json


def save_data():
    data = {
        "students": students,
        "rooms": rooms,
        "complaints": complaints
    }

    with open("hostel_data.json", "w") as file:
        json.dump(data, file, indent=4)