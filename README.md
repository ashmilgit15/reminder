# Reminder Web App (Django + PostgreSQL + Tailwind)

A simple, no-auth reminder app. Create, list, edit, and delete reminders with browser notifications at the reminder time. Frontend uses Tailwind via CDN; backend is Django with PostgreSQL. Deployable to Render or Railway free tiers.

## Features
- Add reminders (title, datetime, description)
- List all reminders in a responsive, modern UI
- Edit and delete reminders
- Browser notifications using the Notification API
- No authentication; public access

## Tech
- Django 5, PostgreSQL, dj-database-url, WhiteNoise, Gunicorn
- Tailwind CSS (CDN)

## Local Setup
1. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
```
2. Install dependencies
```bash
pip install -r requirements.txt
```
3. Configure environment (optional for local SQLite)
- By default, local runs use SQLite. To use Postgres locally, set `DATABASE_URL`.
- Example: `DATABASE_URL=postgres://USER:PASSWORD@localhost:5432/reminders`

4. Run migrations
```bash
python manage.py migrate
```
5. Start the dev server
```bash
python manage.py runserver
```
6. Open the app at `http://127.0.0.1:8000/`

## Project Structure
- `reminders/` app contains model, forms, views, and URLs
- `templates/` contains Tailwind-based templates
- `static/js/notifications.js` schedules and fires browser notifications

## Environment Variables
- `DJANGO_SECRET_KEY` (recommended in production)
- `DJANGO_DEBUG` ("True"/"False")
- `ALLOWED_HOSTS` (comma-separated, e.g. `example.com,.onrender.com`)
- `DATABASE_URL` (e.g. `postgres://USER:PASSWORD@HOST:PORT/DBNAME`)
- `CSRF_TRUSTED_ORIGINS` (comma-separated full origins, e.g. `https://yourapp.onrender.com`)

## Deploy to Render (Free)
1. Push this repo to GitHub.
2. Create a new Web Service on Render:
   - Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - Start command: `gunicorn reminderproject.wsgi --log-file -`
   - Environment: `PYTHON_VERSION=3.11` (or your version)
3. Add a free PostgreSQL database on Render. Copy the external `DATABASE_URL` and add it as an environment variable on your Web Service.
4. Set `DJANGO_DEBUG=False`, set `ALLOWED_HOSTS` to Render hostname, and set `CSRF_TRUSTED_ORIGINS` to `https://your-service.onrender.com`.
5. Deploy. Static files are served by WhiteNoise, and migrations run via the build command.

## Deploy to Railway (Free)
1. Push to GitHub and create a Railway project from the repo.
2. Add the PostgreSQL plugin; copy the `DATABASE_URL` provided by Railway.
3. Set Variables on the service:
   - `DATABASE_URL=<copied>`
   - `DJANGO_SECRET_KEY=<random-long-secret>`
   - `DJANGO_DEBUG=False`
   - `ALLOWED_HOSTS=your-service.up.railway.app`
   - `CSRF_TRUSTED_ORIGINS=https://your-service.up.railway.app`
4. Set Start Command: `gunicorn reminderproject.wsgi --log-file -`
5. Add a Deploy hook or predeploy command to run:
```bash
python manage.py collectstatic --noinput
python manage.py migrate
```

## Notes
- Tailwind is included via CDN for simplicity; no Node build needed.
- Browser notifications require the page to be open (can be background). The script checks every ~15s and fires notifications within a 60s window of the reminder time.
- Timezone: the project uses UTC; adjust if needed in `settings.py`.
