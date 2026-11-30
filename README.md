# 🏥 Hospital Management System

**A web-based hospital management application built with Python, FastAPI, Streamlit, and a relational database.**

## 📌 Project Overview

The Hospital Management System is designed to digitize and simplify essential hospital operations by providing a centralized platform for managing doctors, patients, and hospital staff.

Traditional hospital record management can be time-consuming and difficult to maintain. Scattered records, manual updates, and inefficient data retrieval can lead to errors and administrative challenges.

This project aims to solve these problems through a structured application with a RESTful API backend, database integration, and an interactive user interface.

## 🎯 Project Objectives

- Centralize hospital records.
- Manage doctor information.
- Maintain patient records.
- Manage hospital staff information.
- Establish doctor-patient relationships.
- Implement data validation and error handling.
- Provide RESTful APIs for hospital operations.
- Build a scalable and maintainable architecture.

## ✨ Core Modules

### 1. Doctor Management
- Add new doctors.
- View individual doctor records.
- Retrieve all doctors.
- Update doctor information.
- Delete doctor records.
- Maintain doctor specialization and contact details.

### 2. Patient Management
- Register new patients.
- View patient information.
- Update patient records.
- Delete patient records.
- Associate patients with doctors.
- Maintain basic patient and medical information.

### 3. Staff Management
- Register hospital staff.
- View staff records.
- Update staff information.
- Delete staff records.
- Maintain staff roles, shifts, and salary information.

## 🏗️ System Architecture

The application follows a layered architecture that separates the frontend, backend, business logic, and database operations.

```mermaid
flowchart TD
    A["User"] --> B["Streamlit Frontend"]
    B -->|"HTTP Requests"| C["FastAPI Backend"]
    C --> D["API Routes"]
    D --> E["Pydantic Validation"]
    E --> F["CRUD Operations"]
    F --> G["SQLAlchemy ORM"]
    G --> H[("Relational Database")]
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Streamlit | User interface |
| FastAPI | Backend API development |
| Pydantic | Request and data validation |
| SQLAlchemy | Database ORM |
| CRUD Layer | Database operations |
| Alembic | Database migrations |
| Relational Database | Persistent data storage |

## 🔗 API Endpoints

The initial API design includes the following CRUD operations.

### Doctor APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/doctor` | Create a doctor |
| GET | `/doctor` | Get all doctors |
| GET | `/doctor/{id}` | Get doctor by ID |
| PUT | `/doctor/{id}` | Update doctor |
| DELETE | `/doctor/{id}` | Delete doctor |

### Patient APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/patient` | Create a patient |
| GET | `/patient` | Get all patients |
| GET | `/patient/{id}` | Get patient by ID |
| PUT | `/patient/{id}` | Update patient |
| DELETE | `/patient/{id}` | Delete patient |

### Staff APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/staff` | Create staff member |
| GET | `/staff` | Get all staff |
| GET | `/staff/{id}` | Get staff by ID |
| PUT | `/staff/{id}` | Update staff |
| DELETE | `/staff/{id}` | Delete staff member |

*These endpoints describe the planned API design. Actual implemented routes may differ.*

## 🗄️ Database Design

The initial database design includes three primary entities:

- **Doctor:** Stores doctor information, specialization, email, phone, and salary.
- **Patient:** Stores patient details, age, gender, disease, and admission date.
- **Staff:** Stores staff details, role, shift, and salary.

### Database Relationship

The system uses a One-to-Many relationship between Doctors and Patients.

```text
Doctor (1)
    |
    |------ Patient 1
    |------ Patient 2
    |------ Patient 3
```

Each patient is associated with a doctor through a foreign key relationship.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend framework |
| Streamlit | Frontend framework |
| SQLAlchemy | Object Relational Mapping |
| Pydantic | Data validation |
| PostgreSQL | Planned database |
| Alembic | Database migrations |
| Uvicorn | ASGI server |
| Git & GitHub | Version control |

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10+
- Git
- A configured relational database

### 1. Clone the Repository

```bash
git clone https://github.com/Faiz-l/Hospital-Mangemant.git
```

```bash
cd Hospital-Mangemant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

Your repository currently uses the filename `requirments.txt`:

```bash
pip install -r requirments.txt
```

### 4. Configure Database

Configure the database connection using your application's database configuration.

The planned database name is:

```text
hospital_db
```

### 5. Run the Application

Start the FastAPI backend using the actual FastAPI application module:

```bash
uvicorn app.main:app --reload
```

If your Streamlit frontend has a separate entry-point file, start it in another terminal:

```bash
streamlit run app.py
```

Adjust these commands to match the actual entry-point files in your repository.

### 6. API Documentation

Once the FastAPI server is running, access the interactive API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 🔐 Planned Security Features

- JWT authentication.
- Password hashing.
- Role-based access control.
- Admin, Doctor, and Staff permissions.
- Protected API endpoints.
- Input validation and error handling.

## 🚀 Future Development Roadmap

| Phase | Planned Feature |
|---|---|
| Phase 1 | Doctor Management |
| Phase 2 | Patient Management |
| Phase 3 | Staff Management |
| Phase 4 | Database Relationships |
| Phase 5 | Streamlit Frontend Integration |
| Phase 6 | Alembic Database Migrations |
| Phase 7 | Authentication & Authorization |
| Phase 8 | Search, Filtering & Pagination |
| Phase 9 | Appointment Management |
| Phase 10 | Prescription Management |
| Phase 11 | Patient Reports & File Uploads |
| Phase 12 | Automated Testing |
| Phase 13 | Deployment & CI/CD |

## 🎓 Engineering Concepts

This project demonstrates practical software engineering concepts:

- RESTful API development.
- CRUD operations.
- Relational database design.
- One-to-Many relationships.
- Foreign keys and database constraints.
- ORM integration.
- Data validation with Pydantic.
- Layered backend architecture.
- Database migrations.
- Frontend and backend integration.

## ⚠️ Project Status

🚧 **In Development**

The initial development scope focuses on Doctor, Patient, and Staff Management. Additional functionality, including authentication, appointments, prescriptions, and medical reports, is planned for future development.

This project is an educational software development project and is not intended for handling real patient medical records without appropriate security, privacy, and compliance measures.

## 👨‍💻 Author

**Faiz Muhammad**

- GitHub: [@Faiz-l](https://github.com/Faiz-l)
- LinkedIn: [Faiz Muhammad](https://www.linkedin.com/in/faiz-muhammad-99bb9643a/)

---

⭐ If you find this project interesting, consider giving the repository a star!
