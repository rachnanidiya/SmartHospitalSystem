# Smart Hospital Appointment & Queue Management System

A modern hospital appointment and queue management system built using Flask, SQLite, HTML, CSS, Bootstrap, and SQLAlchemy.

The system allows patients to book appointments, track live queue status, and manage hospital visits efficiently. Admins can manage doctors, approve appointments, and control live patient queues.

---

# Features

## Authentication
- User Registration
- User Login
- Session-Based Authentication
- Admin Role Access

## Doctor Management
- Add Doctors
- View Doctor Listings
- Manage Specializations

## Appointment System
- Book Appointments
- Time Slot Selection
- Duplicate Slot Prevention
- Appointment Cancellation

## Queue Management
- Automatic Token Generation
- Live Queue Tracking
- Patients Ahead Calculation
- Estimated Waiting Time
- Current Running Token Display

## Admin Features
- Approve Appointments
- Reject Appointments
- Move Queue Forward
- Complete Patient Appointments

## UI Features
- Responsive Design
- Bootstrap-Based UI
- Modern Dashboard
- Live Queue Display
- Glassmorphism Inspired Cards

---

# Tech Stack

## Backend
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- SQLite

## Frontend
- HTML
- CSS
- Bootstrap
- Jinja Templates

---

# Project Structure

```plaintext
smart-hospital/
│
├── app.py
├── models.py
├── requirements.txt
├── README.md
│
├── migrations/
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── doctors.html
│   ├── add_doctors.html
│   ├── book.html
│   ├── appointments.html
│   ├── manage_appointments.html
│   └── live_queue.html
│
├── static/
│
└── hospital.db
```

---

# Installation

## Clone Repository

```bash
git clone YOUR_GITHUB_REPO_LINK
```

## Move Into Project

```bash
cd smart-hospital
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Project

```bash
python app.py
```

The application will run on:

```plaintext
http://127.0.0.1:5000
```

---

# Database Migration Commands

## Initialize Migrations

```bash
flask db init
```

## Create Migration

```bash
flask db migrate -m "Initial Migration"
```

## Apply Migration

```bash
flask db upgrade
```

---

# Future Improvements

- REST APIs
- JWT Authentication
- Email Notifications
- Doctor Profile Photos
- Search & Filtering
- Online Payments
- AI-Based Queue Prediction



# Author

Developed as a Flask Full Stack Project for learning backend development, queue systems, authentication, and database management.
