# 🚖 Rapido Clone – Cab Booking System (Django)

A full-stack cab/bike booking web application inspired by **Rapido**, built with **Django** and **MySQL**. This is my first Django project, built to learn and demonstrate core backend web-development concepts: authentication, OTP-based phone verification, role-based access (Customer vs Driver), and complete ride lifecycle management — all through Django's MVT (Model-View-Template) architecture.

> 🎓 **Status:** Personal learning project — first Django application, built end-to-end (models, views, templates, URLs, admin, static files).

---

## 📌 Overview

The app supports two types of users — **Customers** and **Drivers** — who register with a phone number, verify it via a one-time password (OTP), and then either book a ride or accept/manage rides as a driver. All ride data (pickup, drop, fare, status) is tracked from request to completion.

---

## ✨ Features

- **User Authentication** — Register, login, and logout using Django's built-in `auth` system.
- **Role-Based Accounts** — Every user has a `Profile` with a role of either `CUSTOMER` or `DRIVER`.
- **OTP Verification** — Phone number verification flow using a custom `OTP` model (`send-otp` → `verify-otp`), simulating real-world mobile-first onboarding.
- **Ride Booking (Customer)**
  - Book a ride by entering pickup & drop locations.
  - View all personal rides and their live status in **My Rides**.
- **Ride Management (Driver)**
  - View all pending ride requests in **Available Rides**.
  - Accept a ride, then progress it through its lifecycle: `ACCEPTED → RIDE_STARTED → COMPLETED`.
- **Ride Lifecycle / Status Tracking** — Every ride moves through `REQUESTED`, `ACCEPTED`, `RIDE_STARTED`, `COMPLETED`, or `CANCELED`.
- **Django Admin Panel** — Full CRUD access to Profiles, OTPs, and Rides via the built-in Django admin, using a superuser account.
- **Responsive UI** — Clean, card-based templates styled with a custom stylesheet (no external frameworks).

---

## 🏗️ Tech Stack

| Layer          | Technology                     |
|----------------|---------------------------------|
| Backend        | Django 6.0 (Python)             |
| Database       | MySQL                           |
| Frontend       | Django Templates, HTML5, CSS3   |
| Auth           | Django's built-in auth system   |
| Config         | `python-decouple` (`.env` based)|

---

## 🗂️ Project Structure

```
CabBooking/
├── CabBooking/                 # Project configuration
│   ├── settings.py             # Django settings (env-based config)
│   ├── urls.py                 # Root URL configuration
│   ├── asgi.py
│   └── wsgi.py
│
├── Rapido/                     # Main application
│   ├── models.py               # Profile, OTP, Ride models
│   ├── views.py                # All business logic / view functions
│   ├── urls.py                 # App-level URL routing
│   ├── admin.py                # Django admin registrations
│   ├── apps.py
│   ├── migrations/             # Database migrations
│   ├── static/
│   │   └── style.css           # App styling
│   └── templates/              # HTML templates
│       ├── home.html
│       ├── login.html
│       ├── register.html
│       ├── send_otp.html
│       ├── verify_otp.html
│       ├── book_ride.html
│       ├── my_rides.html
│       ├── available_rides.html
│       └── driver_rides.html
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🧩 Data Models

**`Profile`** — extends Django's `User` with a phone number and a role (`CUSTOMER` / `DRIVER`).

**`OTP`** — stores a generated 6-digit OTP per phone number along with its verification status and timestamp.

**`Ride`** — represents a single ride: customer, driver (nullable until accepted), pickup/drop locations, fare, status, and booking time.

---

## 🔗 URL Routes

| Route                                   | View              | Description                          |
|------------------------------------------|-------------------|---------------------------------------|
| `/`, `/home/`                            | `home`            | Landing page                          |
| `/register/`                             | `register`        | Create a new account                  |
| `/login/`                                | `loginuser`       | Log in                                |
| `/logout/`                               | `logoutuser`      | Log out                               |
| `/send-otp/`                             | `send_otp`        | Generate & "send" an OTP              |
| `/verify-otp/`                           | `verify_otp`      | Verify the entered OTP                |
| `/book/`                                 | `book_ride`        | Customer books a ride                 |
| `/my_rides/`                             | `my_rides`        | Customer's ride history               |
| `/available_rides/`                      | `available_rides` | Driver views open ride requests       |
| `/accept/<ride_id>/`                     | `accept_ride`      | Driver accepts a ride                 |
| `/driver_rides/`                         | `driver_rides`     | Driver's accepted rides                |
| `/status/<ride_id>/<status>/`            | `update_status`    | Driver updates ride status             |
| `/admin/`                                | Django Admin       | Manage all data as a superuser        |

---

## 🔐 About the OTP Flow

This project simulates real-world OTP-based verification without depending on a paid SMS gateway:

1. A user enters their phone number on the **Send OTP** page.
2. A random 6-digit code is generated and saved to the database, linked to that phone number.
3. In development, the OTP is printed to the **console/terminal** (instead of being sent via SMS) so you can test the flow without an SMS provider.
4. The user enters the code on the **Verify OTP** page; on a match, the OTP is marked as verified.

> 💡 In a production version, step 3 would be replaced with an integration to an SMS gateway such as Twilio, MSG91, or Fast2SMS.

---

## ⚙️ Getting Started (Local Setup)

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example file and fill in your own local values:

```bash
cp .env.example .env
```

Edit `.env` with your MySQL credentials and a fresh Django `SECRET_KEY`.

### 5. Create the MySQL database

```sql
CREATE DATABASE RAPIDO;
```

(Match the name to whatever you set as `DB_NAME` in `.env`.)

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create a superuser (for the admin panel)

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** in your browser, and **http://127.0.0.1:8000/admin/** to log in to the admin panel with your superuser account.

---

## 🖥️ Django Admin

The Django admin site is fully wired up for this project's models:

- **Profiles** — view/edit every user's phone number and role.
- **OTPs** — inspect generated OTPs and their verification status.
- **Rides** — monitor and manually manage every ride in the system.

Access it at `/admin/` after creating a superuser with `python manage.py createsuperuser`.

---

## 🗺️ Roadmap / Possible Improvements

- [ ] Integrate a real SMS gateway (Twilio / MSG91) for OTP delivery
- [ ] Add live location tracking with a maps API
- [ ] Add ride fare calculation based on distance (e.g. using Google Maps Distance Matrix API)
- [ ] Build REST APIs with Django REST Framework for a mobile app frontend
- [ ] Add automated tests for models and views
- [ ] Deploy to a cloud platform (Render / Railway / PythonAnywhere) with PostgreSQL

---

## 📸 Screens

The app includes the following pages: Home, Register, Login, Send OTP, Verify OTP, Book Ride, My Rides, Available Rides, and Driver Rides — each styled through a shared `style.css`.

---

## 👤 Author

Sathishkumar D
First Django project — built to learn full-stack web development with Python & Django.

- GitHub: [@your-username](https://github.com/your-username)
- LinkedIn: [your-linkedin](https://linkedin.com/in/your-linkedin)

---

## 📄 License

This project is licensed under the [MIT License]
