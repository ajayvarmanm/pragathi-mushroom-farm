# Pragathi Mushroom Farm

A Django-powered website for Pragathi Mushroom Farm, featuring mushroom varieties, products, gallery, contact enquiries, franchise applications and job applications.

## Tech stack
- Python
- Django 6.0.7
- HTML, CSS and JavaScript
- SQLite for local development

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set a unique `DJANGO_SECRET_KEY`.
4. Run migrations: `python manage.py migrate`
5. Start the server: `python manage.py runserver`

Do not commit `.env`, database files, uploaded media, or credentials.
