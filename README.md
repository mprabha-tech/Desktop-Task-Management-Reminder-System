#Desktop Task Management and Reminder System
A Python-based desktop application for organizing daily tasks, managing deadlines, and receiving automated popup reminders.

1. Project Overview
The Desktop Task Management and Reminder System is designed to simplify everyday task organization and time management. It provides a user-friendly graphical interface that allows users to create, update, delete, search, and monitor their tasks.
The system stores task information in an SQLite database and checks scheduled deadlines to provide popup notifications when pending tasks reach their due time.

2. Objectives
- Simplify daily task management.
- Help users organize tasks with scheduled deadlines.
- Reduce the possibility of missing important tasks.
- Provide timely popup reminder notifications.
- Maintain task records using a database.
- Offer a simple and user-friendly desktop interface.

3. Key Features

Task Management
- Add new tasks with relevant details.
- Edit existing task information.
- Delete unwanted tasks.
- View saved tasks.

Search Functionality
- Search for specific tasks.
- Find task information easily.

Deadline Management
- Set deadlines using date and time.
- Track scheduled tasks.
- Identify tasks that have reached their deadlines.

Automatic Reminder System
- Periodically check pending tasks.
- Display popup notifications when deadlines are reached.
- Show the relevant task name in the reminder message.

Database Management
- Store task records using SQLite.
- Maintain task information between application sessions.

4. Technologies Used
Technology| Purpose
Python| Application development
Tkinter| Graphical User Interface
SQLite| Database management
Datetime| Date and time handling
Messagebox| Popup notifications
Visual Studio Code| Development environment

5. System Requirements
Hardware Requirements
- Computer or laptop
- Minimum 4 GB RAM recommended
- Basic storage space

Software Requirements
- Windows operating system
- Python 3.x
- Tkinter library
- SQLite database support
- Visual Studio Code (optional)

6. Application Workflow
1. Launch the application.
2. Enter the task details.
3. Set the required deadline.
4. Save the task information.
5. View, search, edit, or delete tasks.
6. The reminder system checks pending tasks against their scheduled deadlines.
7. When a deadline is reached, a popup notification displays the task name.

7. Database Details
Database: SQLite
The database stores task-related information, such as:
- Task ID – Unique identifier for each task.
- Task Name – Name or description of the task.
- Due Date – Scheduled deadline date.
- Due Time – Scheduled deadline time.
The database allows task information to be retained when the application is closed and reopened.

8. Project Structure

Desktop-Task-Management-Reminder-System/
│
├── Task_Scheduling_App.py
├── tasks.db
└── README.md

The database file is generated automatically when the application runs, if it does not already exist.

9. Installation and Execution
Step 1: Clone the Repository
git clone https://github.com/mprabha-tech/Desktop-Task-Management-Reminder-System.git

Step 2: Navigate to the Project Folder
cd Desktop-Task-Management-Reminder-System

Step 3: Run the Application
python Task_Scheduling_App.py

10. Expected Outcome
The application provides a simple and effective way to manage daily activities, track deadlines, and receive timely reminders. It helps users organize their work and improve task completion through an integrated desktop-based management system.

11. Author
Chandra Prabha M
GitHub: "mprabha-tech" (https://github.com/mprabha-tech)
LinkedIn: "Chandra Prabha M" (https://www.linkedin.com/in/chandra-prabha-m-12aa863b7/)

---

Project Title: Desktop Task Management and Reminder System

Programming Language: Python

Project Type: Desktop Application


## Application Screenshots

### 1. Main Application
![Main Application](Screenshots/Application.png)

### 2. Task Added
![Task Added](Screenshots/Task-Added.png)

### 3. Task Completion
![Task Completion](Screenshots/Task-Completion.png)

### 4. Deadline Reminder
![Deadline Reminder](Screenshots/Deadline.png)
