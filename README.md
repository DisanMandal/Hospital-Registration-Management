# 🏥 Hospital Patient Registration System

A Django-based web application for managing hospital patient records. I built this project to strengthen my understanding of Django, authentication, CRUD operations, database management, and deployment practices.

The application allows authenticated users to register, search, update, view, and delete patient records. It uses SQLite during development and can be configured to use MySQL (including AWS RDS) for production through environment variables.

---

## Features

- User authentication using Django's built-in authentication system
- Register new patients
- View patient details
- Update existing patient records
- Delete patient records
- Search patients by:
  - Name
  - Doctor
  - Disease
  - Phone Number
  - Blood Group
- Pagination (10 records per page)
- Django Admin support
- SQLite for local development
- MySQL / AWS RDS support for deployment
- Environment-based configuration using `.env`

---

## Tech Stack

### Backend

- Python
- Django

### Frontend

- HTML
- CSS
- Django Templates

### Database

- SQLite
- MySQL
- AWS RDS

### Deployment

- AWS EC2
- AWS RDS
- IAM
- Security Groups

### Tools

- Git
- GitHub
- Virtual Environment
- python-dotenv

---

## Project Structure

```
hospital_registration/
│
├── hospital_config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── patients/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── admin.py
│   ├── urls.py
│   └── templates/
│
├── templates/
│   ├── base.html
│   └── registration/
│
├── static/
│   └── css/
│
├── .env.example
├── requirements.txt
├── manage.py
└── README.md
```

---

# Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/DisanMandal/hospital-patient-registration.git

cd hospital-patient-registration
```

---

## 2. Create a Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create Environment File

```bash
cp .env.example .env
```

No changes are required to run locally because SQLite is used by default.

---

## 5. Apply Migrations

```bash
python manage.py migrate
```

---

## 6. Create an Admin User

```bash
python manage.py createsuperuser
```

---

## 7. Start the Development Server

```bash
python manage.py runserver
```

Open your browser and visit

```
http://127.0.0.1:8000/
```

Log in with the superuser account you created.

The Django admin panel is available at

```
http://127.0.0.1:8000/admin/
```

---

# Environment Variables

### Local Development (SQLite)

```env
DB_ENGINE=sqlite

SECRET_KEY=your_secret_key

DEBUG=True
```

---

### Production (MySQL / AWS RDS)

```env
DB_ENGINE=mysql

DB_NAME=hospitaldb

DB_USER=admin

DB_PASSWORD=your_password

DB_HOST=your-rds-endpoint.rds.amazonaws.com

DB_PORT=3306

SECRET_KEY=your_secret_key

DEBUG=False
```

After changing the database configuration, run

```bash
python manage.py migrate
```

---

# Application Routes

| Route | Description |
|--------|-------------|
| `/` | Patient List |
| `/login/` | Login |
| `/logout/` | Logout |
| `/admin/` | Django Admin |
| `/patients/add/` | Register Patient |
| `/patients/<id>/` | View Patient |
| `/patients/<id>/edit/` | Update Patient |
| `/patients/<id>/delete/` | Delete Patient |

---

# Database

Development

- SQLite

Production

- MySQL
- AWS RDS

---

# Deployment

The project can be deployed on AWS using:

- Amazon EC2
- Amazon RDS
- IAM
- Security Groups
- EBS Storage
- EBS Snapshots

Deployment instructions are available in the accompanying deployment guide.

---

# Screenshots

Create a folder named **screenshots** and add images like:

```
screenshots/
├── login.png
├── dashboard.png
├── patient-list.png
├── patient-form.png
└── patient-details.png
```

Then include them like this:

```markdown
![Dashboard](screenshots/dashboard.png)

![Patient Form](screenshots/patient-form.png)
```

---

# What I Learned

Building this project helped me gain hands-on experience with:

- Django project structure
- CRUD operations
- Django Forms
- Django ORM
- Authentication and authorization
- Search and pagination
- Environment variables
- Working with SQLite and MySQL
- Preparing a Django application for AWS deployment
- Git and GitHub workflow

---

# Future Improvements

Some features I'd like to add in the future:

- Appointment booking
- Doctor management
- Patient medical history
- Upload medical reports
- Email notifications
- REST API using Django REST Framework
- Docker support
- CI/CD using GitHub Actions
- Unit and integration tests
- Improved responsive UI

---

# Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Describe your changes"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# License

This project is licensed under the MIT License.

---

# Author

**Disan Mandal**

Computer Science Student | AI & Software Development Enthusiast

GitHub: https://github.com/DisanMandal

---

If you found this project useful, consider giving it a ⭐ on GitHub.
