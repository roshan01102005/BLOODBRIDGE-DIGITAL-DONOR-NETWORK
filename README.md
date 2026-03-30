# 🩸 Blood-Bridge. — Smart Blood Bank System 2026

<div align="center">

![Blood-Bridge Banner](https://img.shields.io/badge/Blood--Bridge-Smart%20Blood%20Bank-c0392b?style=for-the-badge&logo=heart&logoColor=white)
![Django](https://img.shields.io/badge/Django-4.0.4-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**A comprehensive, AI-powered Blood Bank Management System built with Django.**

</div>

---

## 📋 Table of Contents

- [About](#-about)
- [Key Features](#-key-features)
- [Technology Stack](#️-technology-stack)
- [Screenshots](#-screenshots)
- [Local Setup & Installation](#-local-setup--installation)
- [Environment Variables](#-environment-variables)
- [Running the Project](#-running-the-project)
- [Project Structure](#-project-structure)
- [Usage Guide](#-usage-guide)
- [License](#-license)

---

## 🏥 About

**Blood-Bridge** is a real-time web application that modernizes blood bank operations. Designed to connect donors with recipients efficiently, it provides a clean, dark-themed interface for managing blood donations, requests, and inventory — all backed by a Django REST-style backend.

The system features an integrated **AI Doctor Chatbot** that can answer blood health questions, donation eligibility queries, and first-aid guidance 24/7.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🧑‍💼 **Dual Dashboards** | Separate interfaces for Users (Donors/Requesters) and Admins |
| 🩸 **Blood Donation Management** | Register to donate, search for donors by blood group and location |
| 🔴 **Urgent Blood Requests** | Users can post and browse urgent blood requests |
| 📊 **Admin Analytics** | Dashboard with live counts of users, donations, requests, and orders |
| 🤖 **AI Chatbot (Dr. BloodBridge)** | Medical assistant for blood health Q&A |
| 👤 **User Profiles** | Full profile management with photo upload, blood group, DOB, and contact |
| 🔒 **Authentication** | Secure login, registration, and password change for users and admins |
| 🌗 **Dark Mode UI** | Premium dark-themed, responsive interface with glassmorphism effects |
| ⚡ **AJAX & Dynamic Pages** | Smooth, no-reload interactions throughout the app |

---

## 🛠️ Technology Stack

**Backend**
- Python 3.11
- Django 4.0.4
- SQLite (Database)
- python-decouple (Environment variables)

**Frontend**
- HTML5, CSS3, JavaScript
- Bootstrap 5
- Font Awesome 6
- Google Fonts (Inter, Outfit)
- AJAX / Fetch API

**AI Integration**
- Rule-based AI Doctor Chatbot

---

## 📸 Screenshots

> The app features a premium dark-themed UI with crimson accents.

- **Home Page** — Hero section with animated stats and call-to-action
- **Profile Page** — User profile card with blood group badge
- **Admin Dashboard** — Live stats: total users, donations, requests, orders
- **AI Chatbot** — Floating widget for health Q&A

---

## 🚀 Local Setup & Installation

### Prerequisites

- Python 3.9+
- pip

### Step 1 — Clone the Repository

```bash
git clone https://github.com/your-username/Blood-Bank-System.git
cd Blood-Bank-System-main
```

### Step 2 — Create & Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure Environment Variables

Create a `.env` file in the project root (same folder as `manage.py`) with the following content:

```env
DEBUG=True
```

> ⚠️ **Important:** Save the `.env` file with **UTF-8 encoding** (not UTF-16). In Notepad, choose *Save As → Encoding: UTF-8*.

### Step 5 — Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6 — Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```
Follow the prompts to set a username, email, and password.

### Step 7 — Run the Development Server

```bash
python manage.py runserver
```

Open your browser and go to: **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 🔐 Environment Variables

| Variable | Description | Required |
|---|---|---|
| `DEBUG` | Debug mode (`True` / `False`) | ✅ Yes |

---

## 🏃 Running the Project

```bash
# Activate virtual environment
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# Start the server
python manage.py runserver
```

| URL | Description |
|---|---|
| `http://127.0.0.1:8000/` | Main website |
| `http://127.0.0.1:8000/admin/` | Django Admin panel |
| `http://127.0.0.1:8000/admin_login` | Custom Admin login |
| `http://127.0.0.1:8000/register` | User registration |
| `http://127.0.0.1:8000/profile` | User profile page |

---

## 📁 Project Structure

```
Blood-Bank-System-main/
├── Blood_Bank/               # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── blood_app/                # Main application
│   ├── templates/            # HTML templates
│   │   ├── index.html        # Base template (navbar, footer, chatbot)
│   │   ├── profile.html      # User profile page
│   │   ├── edit_profile.html # Profile edit form
│   │   ├── carousel.html     # Home page
│   │   └── ...
│   ├── static/               # CSS, JS, images
│   ├── models.py             # Database models
│   ├── views.py              # View logic & AI chatbot
│   ├── urls.py               # URL routing
│   └── migrations/
├── media/                    # User-uploaded files
├── .env                      # Environment variables (not committed)
├── manage.py
└── requirements.txt
```

---

## 📖 Usage Guide

### For Users
1. **Register** at `/register` with your blood group and profile details
2. **Login** at `/login`
3. **Donate Blood** — Go to *Services → Register to Donate*
4. **Find Donors** — Go to *Services → Find Donors* and search by blood group/location
5. **View Profile** — Go to *My Health*
6. **AI Chatbot** — Click the floating red button (bottom-right) to chat with Dr. BloodBridge

### For Admins
1. **Login** at `/admin_login` with your superuser credentials
2. **Dashboard** — View live stats
3. **Inventory** — Add/manage blood type categories
4. **Donations** — View and manage donor logs
5. **Urgent Requests** — Approve/reject blood requests

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">

Made with ❤️ and 🩸 | Blood-Bridge. — *Every Drop Counts*

</div>

____________________________________________________________


cd 'd:\ROSHAN\PROJECT\MINE\Blood\Blood-Bank-System-main'


python manage.py runserver