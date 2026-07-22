# Hostel Management System (HMS)

A command-line Hostel Management System built with Python that helps hostel administrators manage students, room allocation, hostel fees, and student complaints efficiently.

This project demonstrates practical use of:

- Python Functions
- Dictionaries
- Lists
- Loops
- Conditional Statements
- File Handling
- JSON Data Storage
- Role-Based Access Control (RBAC)
- Error Handling
- Data Persistence

---

# Features

## Student Features

### Student Registration
Students can create an account and receive a unique Student ID and Hostel ID.

### Student Login
Students can log in securely using their Student ID and password.

### Student Logout
Allows students to safely end their session.

### Fee Payment
Students can pay part or all of their hostel fees.

### Check Fee Balance
Students can view their remaining hostel fee balance.

### Submit Complaints
Students can submit complaints to hostel management.

### View Available Rooms
Students can view hostel rooms and occupancy information.

### Search Rooms
Students can search for a specific room by room number.

---

## Admin Features

### Admin Dashboard
Dedicated dashboard for hostel administrators.

### Room Management
- Add rooms
- View rooms
- Search rooms
- Delete rooms

### Room Allocation
Assign hostel rooms to students.

### Remove Students From Rooms
Remove students from assigned rooms.

### Complaint Management
- View all complaints
- Resolve complaints

### Student Monitoring
View fee balances and room allocations.

---

# Technologies Used

- Python 3
- JSON
- Random Module

---


---
# Data Storage

All system data is stored inside:

```json
hostel_data.json
```

The file stores:

```json
{
    "students": {},
    "rooms": {},
    "complaints": []
}
```

This ensures data remains available even after the program is closed.

---

# User Roles

## Student

Students can:

- Register
- Login
- Logout
- Pay Fees
- Check Balance
- Submit Complaints
- View Rooms
- Search Rooms

---

## Admin

Admins can:

- Login
- Add Rooms
- Delete Rooms
- Allocate Rooms
- Remove Students
- View Complaints
- Resolve Complaints
- Monitor Hostel Activities

---

# Default Admin Account

The system automatically creates an administrator account.

### Admin Credentials

```text
Student ID: 00000
Password: admin123
```
---

---
# Learning Objectives

This project was built to strengthen understanding of:

### Functions
Creating reusable blocks of code.

### Dictionaries
Storing student and room records.

### Lists
Managing complaints and room occupants.

### JSON
Saving and loading data.

### Loops
Displaying rooms, students, and complaints.

### Conditional Statements
Controlling system flow and permissions.

### Error Handling
Managing invalid user input.

### Role-Based Access Control
Restricting admin-only actions.

---
# Future Improvements

Possible future upgrades:

- Password hashing
- Student profile editing
- Hostel fee receipts
- Multiple hostel blocks
- Room capacity analytics
- Complaint timestamps
- Complaint categories
- Search students
- View all students
- Export reports to CSV
- GUI version using Tkinter
- Web version using Flask or Django
- Database integration using SQLite or MySQL
---

# How to Run the application:

```bash
python HMS.py
```
---
# Project Status

🚧 Currently In Development

This project is actively being improved as part of my Python learning journey. New features and bug fixes are continuously being added.

