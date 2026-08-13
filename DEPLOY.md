# Deploy this app (free public URL for interviewer)

You do **not** need MySQL on your laptop. The app uses **SQLite** when `DB_HOST` is not set. That is enough for the interviewer demo.

## Option A — Render (recommended, free public URL)

Anyone on the internet can open the link (interviewer on another network).

### 1. Push code to GitHub

From the `infatec` folder:

```powershell
git add .
git commit -m "Prepare Render free deploy without local MySQL"
git push origin peer
```

### 2. Create a free Render web service

1. Open https://dashboard.render.com and sign up (GitHub login is fine).
2. **New → Blueprint** (uses `render.yaml`) **or** **New → Web Service**.
3. Connect the repo: `Jagadee92/infatec`.
4. Settings if you create the Web Service manually:
   - **Root Directory:** leave blank if `infatec` is the repo root; otherwise set to `infatec`
   - **Runtime:** Python
   - **Build Command:** `./build.sh`  
     (on Windows-created repos, if that fails use: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate --noinput`)
   - **Start Command:** `gunicorn finance_project.wsgi:application`
   - **Plan:** Free
5. Environment variables:

| Key | Value |
|-----|--------|
| `DJANGO_SECRET_KEY` | any long random string |
| `DJANGO_DEBUG` | `False` |
| `DJANGO_ALLOWED_HOSTS` | `.onrender.com` |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://YOUR-SERVICE-NAME.onrender.com` |

Do **not** set `DB_HOST` / `DB_NAME` / etc. → SQLite is used automatically.

6. Click **Deploy**. Wait 5–10 minutes.

7. Open the URL Render shows, for example:

`https://infatec-company-peers.onrender.com`

Send **that URL** to the interviewer. Search for `tata`, `INFY`, or `NCC`.

**Note:** Free Render apps sleep after ~15 minutes idle. The first open after sleep can take 30–60 seconds.

---

## Option B — Free cloud MySQL later (optional)

Only if the interviewer insists on MySQL:

1. Create a free MySQL DB (e.g. https://www.freesqldatabase.com or Aiven free trial).
2. In Render → Environment, add:

| Key | Value |
|-----|--------|
| `DB_HOST` | host from provider |
| `DB_NAME` | database name |
| `DB_USER` | username |
| `DB_PASSWORD` | password |
| `DB_PORT` | `3306` |

3. Redeploy. The app switches to MySQL automatically.

---

## Option C — Fastest for a live interview (no Render wait)

If you only need a temporary public link from your laptop:

1. Run locally with SQLite:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

2. In another terminal, expose it with Cloudflare Tunnel (free):

```powershell
npx --yes cloudflared tunnel --url http://127.0.0.1:8000
```

Copy the `https://....trycloudflare.com` URL and give it to the interviewer. Your laptop must stay on and connected.

---

## What changed in this project for deploy

- No local MySQL required (SQLite when `DB_HOST` is unset)
- `Procfile`, `build.sh`, `runtime.txt`, `render.yaml` for Render
- Sample companies seeded in migration `0002_sample_companies.py`
- Fixed `requirements.txt` (`whitenoise`, `PyMySQL`, `gunicorn`)
