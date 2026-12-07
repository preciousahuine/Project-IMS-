

# Inventory Management System (IMS)

## Project Information

- Developer: Ahuine Precious Okoeguale
- University: Bowie State University
- Course: COSC 565 - Software Engineering

## Project Overview

The Inventory Management System is a web-based application designed to help businesses manage products, track inventory, record sales, receive incoming stock, and generate reports.

The system automatically updates stock quantities when transactions occur and provides management with information about inventory levels and business activities.

## System Features

- User registration and authentication
- Role-based access control
- Product management
- Product search
- Sales recording
- Incoming stock management
- Automatic inventory updates
- Stock audit log
- Inventory dashboard
- Low-stock notifications
- Sales, purchase, and stock level reports
- PDF and CSV report downloads

## User Roles

- Owner
- Manager
- Storekeeper
- Sales Personnel

Each user has access to system features based on their assigned responsibilities.

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS
- Jinja
- Git and GitHub
- Visual Studio Code

## System Requirements

Before running the application, install the following:

- Python 3
- MySQL Server
- MySQL Workbench (recommended)
- Visual Studio Code (optional)
- A web browser

## Installation and Setup

### Step 1: Download the Project

Download the project ZIP file from GitHub:

https://github.com/preciousahunie/Project-IMS-

Extract the ZIP file and open the project folder in Visual Studio Code or a terminal.

### Step 2: Create a Virtual Environment

Open PowerShell in the project folder and run:

```powershell
python -m venv .venv
```

### Step 3: Install Dependencies

Run the following command:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

This installs the Python libraries required by the application.

### Step 4: Create the MySQL Database

1. Start MySQL Server.
2. Open MySQL Workbench.
3. Connect to your local MySQL server.
4. Open the Database/schema.sql file.
5. Execute the entire SQL script.

The script creates the ims_db database and its defined tables.

### Step 5: Configure Environment Variables

Create a copy of the .env.example file and name it .env.

Update the file with your MySQL credentials:

```ini
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=ims_db
FLASK_SECRET_KEY=your_generated_secret_key
```

To generate a secure Flask secret key, run:

```powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated key into the .env file.

Do not upload the .env file to GitHub because it contains private credentials.

### Step 6: Test the Database Connection

Run:

```powershell
.\.venv\Scripts\python.exe db.py
```

If the connection is successful, the following message should appear:

Successfully connected to MySQL!


### Step 6A: Create the Initial Owner Account

For a fresh installation, run the following command:

```powershell
.\.venv\Scripts\python.exe create_owner.py
```

Enter the Owner's name, email address, and password when prompted.

The script securely hashes the password and creates the initial Owner account in the MySQL database.

If an Owner account already exists, the script displays:

An Owner account already exists.

After creating the Owner account, log in to the application using the registered email address and password.

The Owner can then create Manager, Storekeeper, and Sales Personnel accounts through the registration page.


### Step 7: Run the Application

Run the following command:

```powershell
.\.venv\Scripts\python.exe app.py
```

The Flask development server should start at:

http://127.0.0.1:5000

### Step 8: Access the Application

Open a web browser and navigate to:

http://127.0.0.1:5000/login

The registration page is available at:

http://127.0.0.1:5000/register

An authorized user account is required to access protected system features.

## Project Structure

- Database/ - MySQL database schema
- Static/ - CSS and static resources
- Templates/ - HTML and Jinja templates
- UML-Diagrams/ - System design diagrams
- app.py - Main Flask application
- db.py - Database connection
- requirements.txt - Python dependencies
- Requirements.md - System requirements
- .env.example - Environment configuration template
- test_sales_validation.py - Sales validation tests
- README.md - Project documentation and setup instructions

## Security Features

The application implements the following security mechanisms:

- Password hashing
- Session-based authentication
- Role-based access control
- CSRF protection
- Parameterized SQL queries
- Input validation

## Application Testing

The following features were tested during development:

- Product management
- Sales transactions
- Incoming stock transactions
- Automatic stock updates
- Stock audit logging
- Low-stock notifications
- Report generation
- PDF and CSV downloads
- Storekeeper reporting access restrictions

## Project Documentation

The UML-Diagrams folder contains the system modeling diagrams.

The Requirements.md file describes the system requirements.

## Project Scope

The implemented application covers the selected user stories through User Story 13. Bulk CSV product import is reserved for a future iteration.

## Conclusion

The Inventory Management System provides a centralized platform for managing inventory and tracking business transactions. It reduces manual inventory tracking, improves accountability, and supports management decisions through dashboards and reports.

This project was developed for academic purposes as part of the Software Engineering course at Bowie State University.
