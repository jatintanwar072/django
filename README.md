# Job Portal Web Application

A Django-based Job Portal where:

- Job Seekers can register, search and apply
- Employers can post and manage jobs
- Admin can manage everything

## Tech Stack
- Python
- Django
- SQLite
- Bootstrap 5

## Setup Instructions

```bash
git clone <your-repo-link>
cd jobportal
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
