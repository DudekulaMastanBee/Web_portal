
# WebPortal for Students

## Project Overview

WebPortal for Students is a Python-based academic management system designed to simplify student record management and academic performance tracking. It provides separate functionalities for teachers and students through a simple menu-driven interface.

Teachers can assign student IDs, enter subject-wise marks, view student records and update marks. Students can register using their teacher-assigned ID, log in using their ID and password, and view their academic performance.

The system also provides a study timetable and a Python practice test to support student learning.

## Key Features

### Teacher Module
- Teacher registration and login
- Assign student IDs
- Enter subject-wise marks
- View student records and marks
- Update student marks
- Manage multiple subjects for each student

### Student Module
- Student registration using teacher-assigned ID
- Student login using ID and password
- View subject-wise marks
- Calculate percentage and performance category
- View overall academic performance

### Learning Support
- Study timetable for effective learning
- Random Python practice questions
- Automatic answer evaluation
- Test score and percentage calculation
- Store test results during program execution

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Dictionaries
- Random Module

## Python Concepts Used

- Classes and Objects
- Constructor (`__init__`)
- `self` keyword
- Functions and Methods
- Dictionaries
- Conditional Statements
- Loops
- Random Question Selection

## Project Workflow

1. Teacher registers with teacher ID and details.
2. Teacher assigns student IDs and enters marks for each subject.
3. Student registers using the ID assigned by the teacher.
4. Student logs in using student ID and password.
5. Student views subject-wise marks and performance.
6. Student can view a study timetable or take a Python practice test.

## Performance Categories

| Percentage | Performance |
|---|---|
| 90% and above | Excellent |
| 80%–89% | Good |
| 70%–79% | Need to be Improved |
| Below 70% | Critical |

## How to Run the Project

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder.
4. Run the Python file.

```bash
python main.py
```

## Data Storage

The project uses Python dictionaries to store teacher details, student records, subject-wise marks and test results.

**Note:** Data is stored temporarily in memory and will be lost when the program is closed. Permanent file or database storage can be added in future versions.

## Future Enhancements

- Permanent data storage using files or a database
- Graphical user interface
- More subjects and question categories
- Detailed student progress reports
- Improved password security
- Additional quiz levels and questions

## Project Purpose

This project demonstrates the use of Python and Object-Oriented Programming to develop a basic academic management system with student performance tracking and learning support.
