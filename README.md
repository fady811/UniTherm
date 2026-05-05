<div align="center">

# 🔥 UniTherm Refractory

**Sustainable Refractory Solutions for Industry**

*A headless web platform for showcasing and managing refractory products, content, and customer inquiries.*

[![Django](https://img.shields.io/badge/Backend-Django%206.0-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Next.js](https://img.shields.io/badge/Frontend-Next.js%2016-000000?logo=next.js&logoColor=white)](https://nextjs.org/)
[![REST API](https://img.shields.io/badge/API-DRF-ff1709?logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

</div>

---

## 📋 Overview

UniTherm is a full-stack web application for **UniTherm Refractory**, a company specializing in sourcing, processing, and recycling refractory materials for steel, cement, and glass industries. The platform features a public-facing website and a powerful admin panel for content management.

## 🏗️ Architecture

```
UniTherm/
├── backend/          # Django REST Framework API
│   ├── accounts/     # Custom user model & authentication (JWT)
│   ├── products/     # Product catalog (categories, products, images)
│   ├── content/      # CMS (pages, company info, site settings, social links)
│   ├── inquiries/    # Customer inquiry management
│   ├── analytics/    # Dashboard analytics API
│   ├── config/       # Django project settings, URLs, WSGI
│   └── manage.py
├── frontend/         # Next.js 16 (App Router)
│   ├── app/          # Pages: Home, About, Products, Contact
│   ├── components/   # Navbar, Footer
│   ├── lib/          # API client (api.ts)
│   └── public/       # Static assets & product images
└── .gitignore
```

**Pattern:** Headless CMS — Django serves a REST API; Next.js consumes it as a client-side SPA.

## ✨ Features

### Public Website
- **Home** — Hero, featured products, CTA sections with CMS-driven content
- **About** — Company story, mission, vision (all editable from admin)
- **Products** — Catalog with categories, detail pages, image galleries
- **Contact** — Inquiry form with product-specific inquiries

### Admin Panel (Django Jazzmin)
- Product CRUD with image galleries
- Content management (page sections, company info, site settings, social links)
- Inquiry management with status tracking (New → In Progress → Responded → Closed)
- Dashboard analytics (product counts, inquiry stats, trends)
- User management with role-based access (Super Admin / Admin)

### Technical
- JWT authentication with token refresh & blacklist
- CORS configuration for headless deployment
- Environment-driven settings (dev vs. production)
- PostgreSQL support for production, SQLite for development
- Responsive, animated UI with Tailwind CSS & Framer Motion

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Django 6.0, Django REST Framework, SimpleJWT, django-cors-headers, Jazzmin |
| **Frontend** | Next.js 16, React 19, TypeScript, Tailwind CSS 4, Framer Motion |
| **Database** | SQLite (dev) / PostgreSQL (prod) |
| **Auth** | JWT (access + refresh tokens with rotation & blacklisting) |
| **Deployment** | cPanel (Passenger/Gunicorn), static export or Node server |

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- npm or yarn

### 1. Clone the Repository

```bash
git clone https://github.com/fady811/UniTherm.git
cd UniTherm
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
# Edit .env with your settings (at minimum, generate a new SECRET_KEY)

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# (Optional) Seed demo content
python seed_content.py

# Run development server
python manage.py runserver
```

Backend runs at `http://127.0.0.1:8000`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env.local
# Edit .env.local if your backend runs on a different port

# Run development server
npm run dev
```

Frontend runs at `http://localhost:3000`

## 🔐 Environment Variables

### Backend (`backend/.env`)

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | *Required in production* |
| `DEBUG` | Enable debug mode | `True` |
| `ALLOWED_HOSTS` | Comma-separated host list | `localhost,127.0.0.1` |
| `DATABASE_URL` | PostgreSQL connection string | SQLite fallback |
| `CORS_ALLOWED_ORIGINS` | Comma-separated frontend URLs | `http://localhost:3000` |
| `SESSION_COOKIE_SECURE` | Secure session cookies | `False` |
| `CSRF_COOKIE_SECURE` | Secure CSRF cookies | `False` |
| `SECURE_SSL_REDIRECT` | Force HTTPS redirect | `False` |
| `SECURE_HSTS_SECONDS` | HSTS max-age | `0` |

### Frontend (`frontend/.env.local`)

| Variable | Description | Default |
|----------|-------------|---------|
| `NEXT_PUBLIC_API_URL` | Backend API base URL | `http://127.0.0.1:8000/api/v1` |
| `NEXT_PUBLIC_MEDIA_URL` | Backend media base URL | `http://127.0.0.1:8000` |

> **Important:** Never commit `.env` or `.env.local` files. Use the `.env.example` templates.

## 📦 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `POST /api/v1/token/` | Obtain JWT token pair |
| `POST /api/v1/token/refresh/` | Refresh access token |
| `GET /api/v1/products/` | List products (paginated) |
| `GET /api/v1/products/featured/` | Featured products |
| `GET /api/v1/products/{slug}/` | Product detail |
| `GET /api/v1/content/pages/` | Page contents |
| `GET /api/v1/content/company-info/` | Company info |
| `GET /api/v1/content/site-settings/` | Site settings |
| `POST /api/v1/inquiries/` | Submit inquiry |
| `GET /api/v1/analytics/dashboard/` | Dashboard stats (admin) |
| `GET /api/v1/accounts/users/` | User management (admin) |

## 🌐 Deployment Guide — cPanel

### Backend (Django on cPanel)

1. **Setup Python App** in cPanel → Software → Setup Python App
   - Python version: 3.11+
   - App root: `/home/user/unitherm/backend`
   - App URL: `api.yourdomain.com` or `yourdomain.com/api`

2. **Upload Files** via File Manager or Git
   ```bash
   cd ~/unitherm/backend
   ```

3. **Install Requirements** via cPanel terminal or SSH
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment**
   ```bash
   cp .env.example .env
   nano .env  # Set SECRET_KEY, DEBUG=False, ALLOWED_HOSTS, DATABASE_URL
   ```

5. **Run Migrations & Collect Static**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

6. **Configure Passenger** — cPanel auto-generates `passenger_wsgi.py`. The included `passenger_wsgi.py` should work automatically. If needed, ensure the app root matches.

7. **Restart App** from cPanel Python App interface.

### Frontend (Next.js)

**Option A: Static Export (Recommended for cPanel)**

1. Build the static export:
   ```bash
   cd frontend
   npm install
   npm run build
   ```

2. Upload the `.next/` directory or configure Next.js for static export by adding `output: 'export'` to `next.config.ts`.

3. Serve the `out/` directory from cPanel's File Manager under `public_html`.

**Option B: Node.js Server**

1. Setup Node.js App in cPanel → Software → Setup Node.js App
2. Set app root to `/home/user/unitherm/frontend`
3. Run `npm install && npm run build`
4. Start script: `npm start`

**Option C: Deploy to Vercel / Netlify**

The frontend is a standard Next.js app and can be deployed to any platform that supports Next.js:
- Push the `frontend/` directory to a separate repo or configure the build root
- Set `NEXT_PUBLIC_API_URL` environment variable to your production backend URL

## 🔒 Security Checklist

- [x] No hardcoded secrets in source code
- [x] `SECRET_KEY` loaded from environment variable
- [x] `DEBUG = False` in production
- [x] `ALLOWED_HOSTS` restricted to actual domains
- [x] CORS origins restricted (not `*` in production)
- [x] JWT token blacklisting enabled
- [x] Production security headers (X-Frame-Options, HSTS, XSS filter, Content-Type-NOFF)
- [x] `.env` files excluded from version control
- [x] `db.sqlite3` excluded from version control
- [x] Password validators configured
- [ ] HTTPS enabled on server (set `SECURE_SSL_REDIRECT=True`)
- [ ] PostgreSQL with strong credentials in production
- [ ] Regular dependency updates

## 📄 License

This project is proprietary. All rights reserved by UniTherm Refractory.

---

<div align="center">
Built with ❤️ for UniTherm Refractory
</div>
