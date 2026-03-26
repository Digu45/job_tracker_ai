# 🤖 JobTrack AI — Smart Job Application Tracker

A full-stack AI-powered web application that helps job seekers
organize, track, and prepare for job applications using
Groq AI (Llama 3.3) for intelligent job description analysis.

---

## 🌟 Features

- ✅ **User Authentication** — Secure Register/Login/Logout
- ✅ **Job Tracking** — Add, Edit, Delete job applications
- ✅ **Status Management** — Applied/Interview/Offer/Rejected
- ✅ **AI Job Analysis** — Paste JD, get instant AI insights
- ✅ **Interview Countdown** — Never miss an interview
- ✅ **Search & Sort** — Find applications instantly
- ✅ **Dashboard Stats** — Visual overview of job search
- ✅ **Responsive UI** — Works on mobile and desktop
- ✅ **Admin Panel** — Django Jazzmin powered backend

---

## 🤖 AI Agent Feature

When user pastes a job description, the AI agent:
1. Analyzes the job description using Groq API
2. Extracts top 5 required skills
3. Identifies experience level needed
4. Gives 3 personalized resume tips
5. Suggests likely interview topics

---

## 🛠️ Tech Stack

| Category   | Technology                    |
|------------|-------------------------------|
| Backend    | Python 3.12, Django 4.2       |
| Database   | MySQL (XAMPP)                 |
| Frontend   | HTML5, CSS3, Bootstrap 5      |
| AI/API     | Groq API (Llama 3.3 Model)    |
| Auth       | Django Authentication System  |
| Admin UI   | Django Jazzmin                |
| Icons      | Font Awesome 6.5              |
| Fonts      | Google Fonts (Plus Jakarta)   |
| Tools      | Git, GitHub, VS Code          |

---

## 📁 Project Structure
```
Job_Tracker/
└── backend/
    ├── manage.py
    ├── backend/
    │   ├── settings.py      ← All configurations
    │   └── urls.py          ← Main URL routing
    └── jobs/
        ├── models.py        ← Database tables
        ├── views.py         ← Business logic + AI
        ├── forms.py         ← Form definitions
        ├── urls.py          ← App URL routing
        ├── admin.py         ← Admin panel setup
        └── templates/
            └── jobs/
                ├── base.html
                ├── home.html
                ├── login.html
                ├── register.html
                ├── detail.html
                ├── add_application.html
                └── edit_application.html
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/Digu45/job_tracker_ai.git
cd job-tracker-ai
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install django==4.2 pymysql requests django-jazzmin
```

### 4. Setup MySQL Database
- Start XAMPP and run MySQL
- Open phpMyAdmin
- Create database named `jobtracker`

### 5. Configure Settings
In `backend/settings.py` update:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'jobtracker',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}

Create .env file:

GROQ_API_KEY = 'your-groq-api-key-here'```

### 6. Run Migrations
```bash
python3 manage.py migrate
```

### 7. Create Admin User
```bash
python3 manage.py createsuperuser
```

### 8. Run Server
```bash
python3 manage.py runserver
```

### 9. Open Browser
```
http://127.0.0.1:8000          ← Main App
http://127.0.0.1:8000/admin    ← Admin Panel
```

---

## 📱 Pages

| Page | URL | Description |
|------|-----|-------------|
| Dashboard | / | Stats + All applications |
| Add Job | /add/ | Add new application |
| Detail | /job/1/ | Full job detail + AI |
| Edit | /job/1/edit/ | Edit application |
| Login | /login/ | User login |
| Register | /register/ | New account |
| Admin | /admin/ | Backend management |

---

## 🔑 Get Free Groq API Key

1. Go to https://console.groq.com
2. Sign up for free
3. Click API Keys → Create API Key
4. Copy and paste in settings.py

---

## 👨‍💻 Developer

**Digvijay Vapilkar**
- GitHub: [github.com/digvijayvapilkar](https://github.com/Digu45)

---

## 📄 License

This project is open source and available under the MIT License.
