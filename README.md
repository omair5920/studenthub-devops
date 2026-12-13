# StudentHub - Student Management System

StudentHub is a web-based Student Management System developed
using Python, Flask and SQLite as part of a DevOps assignment.

The application allows users to manage student information
through a responsive web dashboard.

## Features

- Register new students
- View all registered students
- Update student information
- Delete student records
- Prevent duplicate email addresses
- Validate student information
- Display total registered students

## Technology Stack

| Technology | Purpose                     |
| ---------- | --------------------------- |
| Python     | Backend programming         |
| Flask      | Web application framework   |
| SQLite     | Database management         |
| HTML       | Webpage structure           |
| CSS        | User interface styling      |
| JavaScript | Interactive functionality   |
| Git        | Version control             |
| GitHub     | Source code hosting         |
| Pytest     | Automated testing framework |

## Project Structure

```text
student-management-system/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/omair5920/studenthub-devops.git
cd studenthub-devops
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment on Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Start the application

```powershell
python app.py
```

### 6. Access the application

Open the following URL in a web browser:

http://127.0.0.1:5000

The SQLite database is created automatically when the
application starts.

## Application Routes

| Route        | Method | Description                |
| ------------ | ------ | -------------------------- |
| /            | GET    | Display student dashboard  |
| /add         | POST   | Register a student         |
| /update/<id> | POST   | Update student information |
| /delete/<id> | POST   | Delete a student           |
| /health      | GET    | Check application health   |
