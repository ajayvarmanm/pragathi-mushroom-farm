# Pragathi Mushroom Farms

A responsive mushroom farming and business website built for **Pragathi Mushroom Farms**. It introduces the farm, showcases mushroom varieties, presents products for ordering, and provides contact and franchise enquiry journeys.

## Live Website

**[Visit Pragathi Mushroom Farms](https://pragathi-mushroom-farm.vercel.app/)**

## Screenshots

### Home
![Home page](screenshots/home.png)

### Mushroom Varieties
![Mushroom varieties](screenshots/mushroom-varieties.png)

### Mushroom Details
![Mushroom Details](screenshots/mushroom-details.png)

### Product Catalogue
![Product catalogue](screenshots/order-products.png)

### Gallery
![Gallery](screenshots/gallery.png)

### Contact
![Contact page](screenshots/contact.png)

### Franchise
![Franchise page](screenshots/franchise.png)

### Order Confirmation
![Order confirmation](screenshots/order-confirmation.png)

## Features

- Responsive home page introducing Pragathi Mushroom Farms.
- Mushroom varieties showcase.
- Product catalogue with add-to-cart and buy-now actions.
- Order confirmation page.
- Gallery with category filters.
- Contact enquiry form and business contact information.
- Franchise information and application journey.
- WhatsApp contact shortcut.
- Django admin interface for site administration.

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** Django templates, HTML, CSS and JavaScript
- **Database:** SQLite for local development; PostgreSQL (Neon) for the deployed environment
- **Deployment:** Vercel
- **Source control:** Git and GitHub

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ajayvarmanm/pragathi-mushroom-farm.git
cd pragathi-mushroom-farm
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:
```bash
venv\\Scripts\\activate
```

macOS / Linux:
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## Deployment

The live website is deployed on Vercel. The deployed environment uses environment-based configuration and PostgreSQL through Neon.

## Future Improvements

- Add dedicated SEO settings and optimization, including editable page titles and meta descriptions.
- Add Open Graph metadata for better social media sharing previews.
- Add XML sitemap, `robots.txt`, and structured data to improve search engine discovery.

## Repository

[github.com/ajayvarmanm/pragathi-mushroom-farm](https://github.com/ajayvarmanm/pragathi-mushroom-farm)

---

**Pragathi Mushroom Farms** — Fresh • Natural • Healthy
