# Blood Bank System - Django

A comprehensive Blood Bank Management System Website developed using the Django Web Application Framework and Python.

This project is a real-time web application akin to hospital systems, designed to manage blood donation requests and deliveries efficiently. It tracks usage, donors, and general operations, ensuring efficient updates, data retrieval, and clean categorization of blood groups in the Blood Bank.

## Key Features

*   **Dual Dashboard Panels:** Dedicated interfaces for both **Users** (Donors/Requesters) and **Admin**.
*   **Dynamic Pages:** Backend built with Django Web API, utilizing AJAX, JavaScript, Python, HTML/CSS, and Bootstrap to render dynamic web pages.
*   **Donation Management:** Users can request to donate or accept blood. The system manages records continuously to save vital data securely.

## Technology Stack

*   **Backend:** Python, Django
*   **Frontend:** HTML, CSS, JavaScript, Bootstrap, AJAX, XML
*   **Database:** SQLite

## Operating System

*   Tested and supported on Windows OS.

## Local Setup & Installation Instructions

Follow these steps to set up the project on your local machine:

**1. Create a virtual environment and activate it:**
```bash
python -m venv venv
venv\Scripts\activate  # For Windows
```

**2. Install the requirements:**
```bash
pip install -r requirements.txt
```

**3. Apply database migrations:**
Before running the system, set up your SQLite database.
```bash
python manage.py makemigrations
python manage.py migrate
```

**4. Create a Superuser (Admin account):**
Run this command to create an administration account so you can manage the application.
```bash
python manage.py createsuperuser
```
*(Follow the prompts to enter a username, email, and password).*

**5. Run the Local Development Server:**
Start the application to see it running!
```bash
python manage.py runserver
```

Open your browser and navigate to: `http://127.0.0.1:8000/`

To access the admin panel, navigate to: `http://127.0.0.1:8000/admin/` or `http://127.0.0.1:8000/admin_login`


## License

Distributed under the MIT License.

----------------------

cd Blood-Bank-System-main  


dir


python manage.py runserver



