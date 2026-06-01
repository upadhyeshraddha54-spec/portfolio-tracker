# Investment Portfolio Tracker

## Overview

Investment Portfolio Tracker is a full-stack web application that enables users to manage and monitor their investment portfolios efficiently. The platform provides secure authentication, role-based access control, portfolio management features, and an administrative dashboard for monitoring platform activity.

The application is built using FastAPI for the backend and HTML, CSS, and JavaScript for the frontend, following RESTful API principles and modern web development practices.

---

## Features

### User Features

* Secure User Registration and Login
* JWT-Based Authentication
* Role-Based Access Control (User/Admin)
* Add New Investments
* View Investment Portfolio
* Update Existing Investments
* Delete Investments
* Portfolio Value Calculation
* Responsive Dashboard Interface

### Admin Features

* Dedicated Admin Dashboard
* View Registered Users
* Monitor Platform Statistics
* Track Total Investments
* Manage User Activity

---

## Technology Stack

### Backend

* FastAPI
* SQLAlchemy ORM
* SQLite Database
* JWT Authentication
* Pydantic Validation

### Frontend

* HTML5
* CSS3
* JavaScript (ES6)

### Development Tools

* Git
* GitHub
* Uvicorn
* Swagger UI

---

## Project Structure

```text
portfolio-tracker/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routers/
│   │   ├── schemas/
│   │   ├── auth.py
│   │   ├── database.py
│   │   ├── dependencies.py
│   │   └── main.py
│   │
│   └── portfolio.db
│
├── frontend/
│   ├── index.html
│   ├── admin.html
│   ├── script.js
│   ├── admin.js
│   ├── style.css
│   └── admin.css
│
├── .gitignore
└── README.md
```

---

## Installation & Setup

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/portfolio-tracker.git
cd portfolio-tracker
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### macOS / Linux

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Backend

Navigate to the backend directory:

```bash
cd backend
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Backend will run on:

```text
http://127.0.0.1:8000
```

---

## Running the Frontend

Open the frontend folder and launch:

```text
frontend/index.html
```

Alternatively, use VS Code Live Server:

```text
http://127.0.0.1:5500
```

---

## API Documentation

FastAPI automatically generates API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

## Available APIs

### Authentication

| Method | Endpoint              | Description   |
| ------ | --------------------- | ------------- |
| POST   | /api/v1/auth/register | Register User |
| POST   | /api/v1/auth/login    | User Login    |

### Investments

| Method | Endpoint                 | Description           |
| ------ | ------------------------ | --------------------- |
| POST   | /api/v1/investments/     | Create Investment     |
| GET    | /api/v1/investments/     | Get Investments       |
| GET    | /api/v1/investments/{id} | Get Single Investment |
| PUT    | /api/v1/investments/{id} | Update Investment     |
| DELETE | /api/v1/investments/{id} | Delete Investment     |

### Admin

| Method | Endpoint            | Description         |
| ------ | ------------------- | ------------------- |
| GET    | /api/v1/admin/stats | Platform Statistics |
| GET    | /api/v1/admin/users | List All Users      |

---

## Security Features

* Password Hashing
* JWT Authentication
* Protected Routes
* Role-Based Authorization
* Input Validation using Pydantic

---

## Scalability Considerations

Although the current implementation uses SQLite for simplicity, the application can be scaled for production environments by:

* Migrating from SQLite to PostgreSQL
* Introducing Redis for caching
* Implementing Nginx Load Balancing
* Containerizing services using Docker
* Deploying on AWS, Azure, or Google Cloud
* Splitting modules into Microservices Architecture
* Adding CI/CD Pipelines for automated deployment

---

## Future Enhancements

* Real-Time Stock Price Integration
* Portfolio Performance Analytics
* Investment Reports & Exports
* Email Notifications
* Multi-Factor Authentication (MFA)
* Cloud Deployment
* Advanced Admin Controls

---

## Author

**Shraddha Upadhye**


## License

This project is developed for educational and assessment purposes.
