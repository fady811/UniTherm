# cPanel Deployment Guide — UniTherm

This guide covers deploying the UniTherm project (Django backend + Next.js frontend) on a cPanel-based hosting environment.

---

## Prerequisites

- cPanel hosting with:
  - **Python 3.11+** support (Setup Python App)
  - **Node.js 18+** support (optional, for frontend)
  - **PostgreSQL** or **MySQL** database (recommended for production)
  - **SSH access** (recommended) or File Manager

---

## Part 1: Backend Deployment (Django)

### Step 1: Upload Project Files

**Via Git (recommended):**
```bash
cd ~/unitherm
git clone https://github.com/fady811/UniTherm.git .
```

**Via File Manager:**
Upload the `backend/` folder to `/home/youruser/unitherm/backend/`.

### Step 2: Create Python Application

1. In cPanel, go to **Software → Setup Python App**
2. Click **Create Application**
3. Configure:
   - **Python version:** 3.11 or higher
   - **App root:** `/home/youruser/unitherm/backend`
   - **App URL:** Your domain or subdomain (e.g., `api.yourdomain.com`)
   - **Startup file:** `passenger_wsgi.py` (already included)
4. Click **Create**

### Step 3: Install Dependencies

Open the terminal (SSH or cPanel Terminal):

```bash
cd /home/youruser/unitherm/backend
source /home/youruser/virtualenv/unitherm/3.11/bin/activate
pip install -r requirements.txt
```

> **Note:** If `psycopg2-binary` fails to install, try `pip install psycopg2` instead, or check if PostgreSQL dev headers are available on your server.

### Step 4: Configure Environment

```bash
cp .env.example .env
nano .env
```

Update these values:
```env
SECRET_KEY=your-actual-secret-key-generate-with-python-secrets
DEBUG=False
ALLOWED_HOSTS=api.yourdomain.com,yourdomain.com
DATABASE_URL=postgresql://dbuser:dbpassword@localhost:5432/unitherm_db
CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

**Generate a secure SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

### Step 5: Setup Database

**Create PostgreSQL database in cPanel:**
1. Go to **Databases → PostgreSQL Databases**
2. Create a database (e.g., `unitherm_db`)
3. Create a user and assign it to the database

**Run migrations:**
```bash
python manage.py migrate
```

### Step 6: Create Superuser

```bash
python manage.py createsuperuser
```

### Step 7: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

This collects all static files into the `static/` directory.

### Step 8: Verify WSGI Configuration

The included `passenger_wsgi.py` should work automatically with cPanel's Passenger. If you encounter issues, check:

1. The Python app's **Startup file** field points to `passenger_wsgi.py`
2. The virtual environment path in cPanel matches
3. The `.env` file is in the same directory as `passenger_wsgi.py`

### Step 9: Restart the Application

From cPanel → Setup Python App → click **Restart**.

### Step 10: Verify

Visit `https://api.yourdomain.com/admin/` — you should see the Django admin login.

---

## Part 2: Frontend Deployment (Next.js)

### Option A: Static Export (Recommended for Shared Hosting)

This is the simplest approach for cPanel shared hosting.

1. **Build locally** (on your development machine):
   ```bash
   cd frontend
   npm install

   # Create production .env.local
   echo "NEXT_PUBLIC_API_URL=https://api.yourdomain.com/api/v1" > .env.local
   echo "NEXT_PUBLIC_MEDIA_URL=https://api.yourdomain.com" >> .env.local

   # Build static export
   npm run build
   ```

2. **Upload** the `.next/` folder contents to `public_html/` via File Manager.

> **Note:** For full static export, add `output: 'export'` to `next.config.ts` before building. This generates an `out/` directory with pure HTML/CSS/JS files that can be served by any web server.

### Option B: Node.js Application (cPanel)

If your cPanel supports Node.js:

1. Go to **Software → Setup Node.js App**
2. Create application:
   - **Node version:** 18+
   - **App root:** `/home/youruser/unitherm/frontend`
   - **App URL:** `yourdomain.com`
3. Install dependencies and build:
   ```bash
   cd /home/youruser/unitherm/frontend
   npm install
   npm run build
   ```
4. Set the start command to: `npm start`
5. Configure environment variables in the Node.js app settings

### Option C: Vercel / Netlify (External)

The frontend can be deployed separately on Vercel or Netlify:

1. Push the `frontend/` directory to a separate repository
2. Connect to Vercel/Netlify
3. Set build settings:
   - **Framework:** Next.js
   - **Build command:** `npm run build`
   - **Output directory:** `.next`
4. Add environment variables:
   - `NEXT_PUBLIC_API_URL` = `https://api.yourdomain.com/api/v1`
   - `NEXT_PUBLIC_MEDIA_URL` = `https://api.yourdomain.com`

---

## Part 3: Post-Deployment

### Seed Initial Content

```bash
python manage.py seed_content.py
```

### Configure Admin Panel

1. Visit `https://api.yourdomain.com/admin/`
2. Log in with superuser credentials
3. Update:
   - **Site Settings** — Logo, favicon, site name
   - **Company Info** — Phone, email, address
   - **Page Contents** — Hero text, about sections, etc.
   - **Social Links** — Facebook, LinkedIn, etc.
   - **Products** — Add categories and products with images

### SSL Configuration

1. In cPanel, go to **Security → SSL/TLS**
2. Enable AutoSSL or install a certificate
3. Update `.env`:
   ```env
   SECURE_SSL_REDIRECT=True
   SESSION_COOKIE_SECURE=True
   CSRF_COOKIE_SECURE=True
   SECURE_HSTS_SECONDS=31536000
   ```
4. Restart the Python app

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| 500 Internal Server Error | Check `~/logs/error_log` in cPanel |
| Static files not loading | Run `python manage.py collectstatic --noinput` |
| CORS errors | Update `CORS_ALLOWED_ORIGINS` in `.env` |
| Database connection failed | Verify `DATABASE_URL` format and credentials |
| Media uploads fail | Ensure `media/` directory has write permissions (`chmod 755`) |
| Passenger not finding app | Verify `passenger_wsgi.py` is in the app root |

---

## File Permissions

```bash
chmod 755 ~/unitherm/backend/
chmod 644 ~/unitherm/backend/passenger_wsgi.py
chmod 755 ~/unitherm/backend/media/
chmod 644 ~/unitherm/backend/.env
```
