# Business AI Solutions — Django Web Application
## CET333 Product Development | Computer Systems Engineering

---

## Quick Start (5 Steps)

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply database migrations
```bash
python manage.py migrate
```

### 3. Seed demo data + create admin user
```bash
python manage.py shell < seed_data.py
```
*Or create a superuser manually:*
```bash
python manage.py createsuperuser
```

### 4. Collect static files (optional for dev)
```bash
python manage.py collectstatic
```

### 5. Run the development server
```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser.

---

## Pre-seeded Admin Credentials
| Username | Password   |
|----------|-----------|
| `admin`  | `Admin@1234` |

Admin Panel: **http://127.0.0.1:8000/admin-panel/login/**

---

## Project Structure

```
businessai_solutions/
├── manage.py
├── requirements.txt
├── db.sqlite3              ← SQLite database (auto-created)
│
├── businessai/             ← Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── core/                   ← Main application
│   ├── models.py           ← All database models
│   ├── views.py            ← All views (public + admin panel)
│   ├── urls.py             ← URL routing
│   ├── forms.py            ← Django forms with validation
│   ├── admin.py            ← Django admin registration
│   └── context_processors.py
│
├── templates/
│   ├── base.html           ← Public base (nav, footer, chatbot)
│   ├── public/
│   │   ├── home.html
│   │   ├── services.html
│   │   ├── projects.html
│   │   ├── project_detail.html
│   │   ├── articles.html
│   │   ├── article_detail.html
│   │   ├── events.html
│   │   ├── feedback.html
│   │   └── contact.html
│   └── admin_panel/
│       ├── base_admin.html ← Admin sidebar layout
│       ├── login.html
│       ├── dashboard.html
│       ├── inquiries.html
│       ├── inquiry_detail.html
│       ├── item_form.html  ← Shared create/edit form
│       ├── services.html
│       ├── projects.html
│       ├── articles.html
│       ├── events.html
│       ├── gallery.html
│       └── feedbacks.html
│
├── static/
│   ├── css/
│   │   ├── main.css        ← Public site styles
│   │   └── admin.css       ← Admin panel styles
│   └── js/
│       └── main.js         ← Nav, chatbot, counters
│
└── media/                  ← User-uploaded images (auto-created)
```

---

## Features

### Public Website
| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Hero, stats, featured services, projects, testimonials, articles |
| Services | `/services/` | Full services catalogue |
| Projects | `/projects/` | Case study grid |
| Project Detail | `/projects/<slug>/` | Full case study with sidebar |
| Articles | `/articles/` | Blog/insights listing |
| Article Detail | `/articles/<slug>/` | Full article view |
| Events | `/events/` | Upcoming + past events, photo gallery |
| Feedback | `/feedback/` | All testimonials with rating breakdown |
| Contact | `/contact/` | Full contact form (7 fields) |

### Admin Panel
| Section | URL |
|---------|-----|
| Login | `/admin-panel/login/` |
| Dashboard | `/admin-panel/dashboard/` |
| Inquiries | `/admin-panel/inquiries/` |
| Services CMS | `/admin-panel/services/` |
| Projects CMS | `/admin-panel/projects/` |
| Articles CMS | `/admin-panel/articles/` |
| Events CMS | `/admin-panel/events/` |
| Gallery CMS | `/admin-panel/gallery/` |
| Feedback CMS | `/admin-panel/feedbacks/` |

### AI Chatbot
- Floating chat widget on all public pages
- Powered by On-Demand.io API (`rnd_9hEsGb0ToclDvRhAyDiuPUP4kPRB`)
- Intelligent fallback responses if API unavailable
- Session-based conversations
- API endpoint: `POST /api/chatbot/`

---

## Database Models

| Model | Key Fields |
|-------|-----------|
| `Service` | title, slug, short/full description, icon, image, is_featured |
| `Project` | title, slug, client, industry, challenge, solution, outcome, technologies |
| `Article` | title, slug, content, author, category, read_time, is_published |
| `Event` | title, description, location, event_date, is_upcoming |
| `GalleryImage` | event (FK), title, image |
| `Feedback` | client_name, company, role, rating (1-5), review, avatar |
| `Inquiry` | name, email, phone, company, country, job_title, job_details, is_read |

---

## Production Deployment (Optional)

### Using Gunicorn + Nginx

1. Install Gunicorn: `pip install gunicorn`
2. Run: `gunicorn businessai.wsgi:application --bind 0.0.0.0:8000`
3. Set in settings.py: `DEBUG = False`, `ALLOWED_HOSTS = ['yourdomain.com']`
4. Configure Nginx to proxy to Gunicorn and serve `/static/` and `/media/` directly

### Environment Variables (Production)
```bash
SECRET_KEY=your-secure-random-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
```

---

## Chatbot API Note
The chatbot uses the On-Demand.io API. If the API key expires or the endpoint changes, the chatbot falls back to intelligent hardcoded responses covering: services, pricing, contact, projects, demos, and general greetings. The user experience remains smooth in either case.

---

## Assessment Information
- **Module:** CET333 Product Development
- **University:** University of Sunderland  
- **Scenario:** Computer Systems Engineering
- **Stack:** Django (Python) + SQLite + Vanilla JS/CSS
