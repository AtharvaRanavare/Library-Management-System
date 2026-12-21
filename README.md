# Library-Management-System
Act as an experienced full-stack Django developer.

I want to develop a beginner-friendly web application called "Smart Library Management System".

PROJECT OBJECTIVE:
Create a web-based library management system for a college library. The application should help librarians manage books, students, book issuing, book returns and library records.

TECHNOLOGY STACK:
- Frontend: HTML5, CSS3, JavaScript
- Backend: Python Django
- Database: SQLite
- Version Control: Git and GitHub

DESIGN REQUIREMENTS:
1. Create a modern, clean and attractive user interface.
2. Use a professional library-themed design.
3. Use a sidebar navigation menu.
4. Create a responsive layout for desktop and mobile.
5. Use attractive dashboard cards, tables and forms.
6. Use consistent colors, spacing, typography and buttons.
7. Keep the UI simple and user-friendly.

MAIN FEATURES:

1. DASHBOARD
- Display total books.
- Display total registered students.
- Display currently issued books.
- Display returned books.
- Display overdue books.
- Show recently issued books.
- Provide quick navigation to all modules.

2. BOOK MANAGEMENT
- Add new books.
- View all available books.
- Update book details.
- Delete books.
- Search books by title, author or ISBN.
- Display available book quantities.

3. STUDENT MANAGEMENT
- Register new students.
- View registered students.
- Update student details.
- Delete student records.
- Search students by name or student ID.

4. BOOK ISSUE AND RETURN
- Issue books to registered students.
- Select a book and student.
- Record issue date and due date.
- Return previously issued books.
- Automatically update available book quantities.
- Display currently issued books.
- Identify overdue books.

5. REPORTS AND HISTORY
- Display complete book issue history.
- Display returned book history.
- Display overdue book records.
- Show basic library statistics.
- Provide a simple date-based filtering option.

DATABASE REQUIREMENTS:

Create appropriate Django models for:
- Book
- Student
- BookIssue

Use proper relationships between models.

FUNCTIONAL REQUIREMENTS:
- All forms should have proper validation.
- CRUD operations must work correctly.
- Data must be stored in SQLite.
- Search functionality should work.
- Display meaningful success and error messages.
- Prevent issuing unavailable books.
- Prevent returning a book that has already been returned.
- Maintain accurate book quantities.

PROJECT STRUCTURE:

Organize the Django project using separate Django applications wherever appropriate.

Keep the code modular, readable and beginner-friendly.

IMPORTANT TEAM DEVELOPMENT REQUIREMENTS:

This project will be developed by five team members using GitHub.

Each member will work on an individual feature branch.

The project must support independent development of:
1. Dashboard
2. Book Management
3. Student Management
4. Issue and Return
5. Reports and History

Do not unnecessarily modify another member's module.

Before implementing the project:
1. Create a proper Django project structure.
2. Define database models and relationships.
3. Establish common URL conventions.
4. Create reusable base templates.
5. Define consistent naming conventions.
6. Explain how each module will communicate with the others.

DEVELOPMENT APPROACH:

Develop the project step by step.

First establish the common project structure and database design. Then implement the individual modules.

Do not introduce unnecessary technologies such as React, REST APIs, Docker, Redis or microservices.

Keep the project suitable for a college-level team project and make sure it can be demonstrated easily.                                                            Member 2 – Book Management
Responsibilities:
- Add new books.
- View all books.
- Update book details.
- Delete books.
- Search books by title, author and ISBN.
- Display available book quantities.
- Validate book information.
Member 3 – Student Management
Responsibilities:
- Register new students.
- View all students.
- Update student details.
- Delete student records.
- Search students.
- Display student borrowing information.
Member 4 – Issue and Return Management
Responsibilities:
- Issue books to students.
- Select books and students.
- Automatically generate issue dates.
- Set return due dates.
- Return issued books.
- Update available book quantities.
- Identify overdue books.
Member 5 – Reports and History
Responsibilities:
- Display complete issue history.
- Display returned book history.
- Display overdue book records.
- Show student-wise borrowing history.
- Create basic library statistics.
- Implement date-based filtering.
