University Course Rgistration System

1. Project Description

The University Course Registration System is a Python-based application develop using Object-Oriented Programming (OOP).

The system helps manage university students, courses, lecturers, registrations, prerequisites, and class schedules. It uses CSV files to store and manage data.

2 Features

--> Student Management: Add, display, search, and update student information.
--> Course Management: Manage course information, including course ID, course name, credits, aand prerequisites.
--> Lecturer Management: Add, display, search, and update lecturer information.
--> Registration Management: Register students for courses and manage course registration status.
--> Prerequisite Checking: Check whether students have completed the required prerequisite courses.
--> Student Schedule: Display the registered courses and their schedules for each student.
--> Schedule Management: Add, display, search, and update class schedules.

3. Technologies Used

- Python
- Object-Oriented Programming (OOP)
- CSV(Comma-Separated Values)
- Visual Studio Code
- Git and GitHub

4. Project Structure

University_Course_Registration_System/
│
├── data/
│   ├── students.csv
│   ├── courses.csv
│   ├── lecturers.csv
│   ├── registrations.csv
│   └── schedules.csv
│
├── person.py
├── student.py
├── lecturer.py
├── course.py
├── registration.py
├── schedule.py
├── prerequisite.py
├── university.py
├── data_manager.py
├── main.py
└── README.md

5. Installation and Setup

    1. Install Python on your computer.
    2. Download or clone this project from GitHub
    3. Open the project folder in Visual Studio Code
    4. Make sure all required Python files and the data folder are present.

6. How to Run the Program

Open the terminal in the project folder and run:

    python main.py

7. How to Use the Program

After running the program, the main menu will appear.

Choose a number from 1 to 7 and 0 for exit the program:

    1. Student Management
    2. Course Management
    3. Lecturer Management
    4. Registration Management
    5. Check Course Prerequisites
    6. Display Student Schedule
    7. Schedule Management
    0. Exit

Follow the instructions displayed in the terminal.

8. Data Storage

The system uses CSV files to store student, course, lecturer, registration, and schedule information.

Data is loaded from CSV files when the program starts and saved when information is added, updated, or changed.

9. Project Objective

The objective of this project is to apply Object-Oriented Programming concepts in Python to develop a simple university course registraion and management system.