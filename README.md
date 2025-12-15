🧑‍💼 Job Portal Web Application

A full-stack Job Portal web application built using Django, where users can browse jobs, apply with resumes, and track their application status. Admins can manage jobs and applications through the Django admin panel.

This project is designed to demonstrate real-world backend + frontend integration and is suitable for job interviews and placements.

🚀 Features
👤 User Features

User Registration, Login, Logout

Browse latest job openings

View detailed job descriptions

Apply for jobs with resume upload (PDF)

Prevent duplicate applications

Track applied jobs in My Applications

View application status:

Pending

Reviewed

Selected

Rejected

🛠 Admin Features

Admin dashboard using Django Admin

Add, update, delete jobs

View all job applications

Download user resumes

Update application status

🧱 Tech Stack

Backend: Python, Django

Frontend: HTML, CSS

Database: SQLite (default Django DB)

Authentication: Django Auth System

File Uploads: Django FileField (Resumes)

📂 Project Structure (Simplified)
jobportal/
│
├── jobportal/        # Main project settings
├── jobs/             # Job listing & apply logic
├── applications/     # Job application & status
├── accounts/         # Login / Signup
├── templates/        # HTML templates
├── media/            # Uploaded resumes
├── manage.py
└── README.md

⚙️ How to Run This Project Locally
1️⃣ Clone the Repository
git clone <your-github-repo-url>
cd jobportal

2️⃣ Create & Activate Virtual Environment
python -m venv env
env\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install django

4️⃣ Run Migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Create Superuser (Admin)
python manage.py createsuperuser

6️⃣ Run Server
python manage.py runserver


Open in browser:

http://127.0.0.1:8000/


Admin panel:

http://127.0.0.1:8000/admin/

📌 How the Application Works (Flow)

User signs up / logs in

User browses jobs

User applies for a job by uploading resume

Application is saved with Pending status

Admin reviews application and updates status

User views updated status in My Applications

🎯 Why This Project?

This project demonstrates:

Real-world Django usage

Authentication & authorization

File uploads

Database relationships

Admin management

Clean UI & UX flow

It is suitable for:

Fresher interviews

Placement projects

Django backend roles

📌 Future Enhancements (Optional)

Job search & filters

Email notifications

Resume validation

Deployment to cloud (Render / PythonAnywhere)

👨‍💻 Author

Your Name
Python & Django Developer (Fresher)