# Pragathi Mushroom Farm

A Django-powered website project for Pragathi Mushroom Farms, featuring mushroom varieties, product showcase, farm gallery, contact enquiries, franchise applications, job applications and product orders.

## Live frontend preview

**GitHub Pages:** Enable Pages in repository settings using **Deploy from a branch → main → /docs**.

The published Pages site is a static portfolio preview. It showcases the public-facing website design and content. It does not run the Django application or connect to its database.

## Project features

- Home page and farm introduction
- Mushroom varieties and product catalogue
- Farm process and image gallery
- Responsive website layout
- Contact enquiry workflow (Django backend)
- Franchise application workflow (Django backend)
- Job application and resume upload workflow (Django backend)
- Product order workflow (Django backend)
- Django admin for managing application and order records

## Technology stack

- Python
- Django 6.0.7
- HTML, CSS and JavaScript
- SQLite for local development
- Git and GitHub

## Run the full Django application locally

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure the environment variables described in `.env.example` (including a unique `DJANGO_SECRET_KEY`).
4. Run database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/`.

## Important: GitHub Pages preview limitations

GitHub Pages hosts static files only. It cannot execute Django/Python views, access the Django database, process file uploads, or run Django Admin.

Therefore, on the GitHub Pages preview:

- Contact, franchise and job application submissions are not processed or stored.
- Resume uploads are unavailable.
- Product orders and callback requests are not submitted to the Django backend.
- Django Admin and database-backed content are unavailable.

These workflows are implemented in the Django source code and can be demonstrated by running the full project locally. A separate backend and persistent database/media hosting setup is required to make them live on the internet.

## Repository structure

- `core/` – Django app, models, views, forms and migrations
- `pragathi_farm/` – Django project configuration
- `templates/` – Django templates
- `static/` – CSS, JavaScript and image assets
- `docs/` – Static GitHub Pages portfolio preview

## Security note

Do not commit real secret keys, database files, private uploaded documents, resumes, or credentials to this public repository.
