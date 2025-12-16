# Event Scheduling and Resource Allocation System

## Project Overview
The Event Scheduling and Resource Allocation System is a web-based application designed to help organizations schedule events such as workshops, seminars, and classes. The system allows shared resources like rooms, instructors, and equipment to be allocated efficiently while preventing scheduling conflicts using custom validation logic.

This project demonstrates backend development, database design, and validation handling in a real-world scheduling scenario.

---

## Technologies Used
- Backend: Python (Flask)
- Database: MySQL
- ORM: SQLAlchemy
- Frontend: HTML and CSS
- Version Control: Git and GitHub

---

## Key Features
- Create, view, edit, and delete events
- Allocate shared resources to events
- Prevent resource conflicts using validation logic
- View event listings and reports
- Clean and user-friendly interface

---

## Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Allocate Page
![Add Event Page](screenshots/allocate.png)

### Event List Page
![Event List Page](screenshots/event_list.png)

### Resource Page
![Edit Event Page](screenshots/resource.png)

### Reports / Validation Output
![Reports](screenshots/report.png)

---

## Screen Recording 
The complete working demonstration of the application, including screens and reports, is available at the link below:

Application Demo Video:  
https://drive.google.com/file/d/19FAmFb-sHFSPLIT6JOHrhx2syu_u6cgD/view?usp=sharing

Ensure the video shows:
- Application navigation
- Event creation
- Resource conflict handling
- Editing and deleting events
- Viewing reports

---

## Project Structure
event_app  
- app.py : Main Flask application  
- db.py : Database models and configuration  
- templates/ : HTML templates  
- static/ : CSS and static files  
- screenshots/ : Application screenshots  
- README.md : Project documentation  

---

## Validation Logic
The application includes logic to ensure that resources are not double-booked for overlapping time slots. If a conflict is detected, the system prevents event creation or modification and displays an appropriate message.

---

## Conclusion
This project provides a practical solution for event scheduling and resource allocation. It demonstrates the use of backend frameworks, ORM-based database interaction, and validation logic to handle real-world constraints in scheduling systems.

---

## Author
Developed as part of an academic / technical evaluation to demonstrate web application development and database management skills.
