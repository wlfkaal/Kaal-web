# Kaal™ Website — Flask Application
### The Eternal Watcher · wlfkaal

A full-stack Python/Flask web application for the Kaal™ Discord bot website,
complete with live status monitoring, REST API, and all 5 pages.

---

## 📁 Project Structure

```
kaal_website/
├── app.py                  ← Main Flask application (routes, API, logic)
├── config.py               ← Configuration classes (dev / prod)
├── requirements.txt        ← Python dependencies
├── Procfile                ← Gunicorn deployment (Railway, Render, Heroku)
├── .env.example            ← Copy to .env and fill in your values
│
└── templates/
    ├── index.html          ← Home / landing page
    ├── commands.html       ← Full command reference
    ├── status.html         ← Live status dashboard
    ├── owners.html         ← Bot owners page
    ├── kaal-security.html  ← Security architecture docs
    ├── 404.html            ← Not Found error page
    └── 500.html            ← Server Error page
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set environment variables
```bash
cp .env.example .env
# Edit .env with your Discord bot credentials
```

### 3. Run in development
```bash
FLASK_ENV=development python app.py
```

The site will be available at **http://localhost:5000**

---

## 🌐 Pages & Routes

| URL                  | Page                         |
|----------------------|------------------------------|
| `/`                  | Home / Landing               |
| `/commands`          | Command Reference            |
| `/status`            | Live Status Dashboard        |
| `/owners`            | Bot Owners                   |
| `/docs`              | Security Architecture Docs   |

---

## 🔌 REST API Endpoints

| Method | Endpoint          | Description                        |
|--------|-------------------|------------------------------------|
| `GET`  | `/api/stats`      | Live bot statistics (servers, users, commands, uptime) |
| `GET`  | `/api/commands`   | Full command list (`?category=moderation&q=ban`)       |
| `GET`  | `/api/status`     | System health and component status  |
| `GET`  | `/api/owners`     | Bot owner information               |
| `GET`  | `/api/ping`       | Latency ping + health check         |
| `GET`  | `/api/guilds`     | Guild / server count                |

### Example API Response — `/api/stats`
```json
{
  "ok": true,
  "data": {
    "servers": 50000,
    "users": 2100000,
    "commands": 1200000,
    "uptime_pct": 99.9,
    "uptime_fmt": "14h 22m 5s",
    "latency_ms": 48.3
  },
  "timestamp": "2026-03-21T10:00:00+00:00"
}
```

---

## ⚙️ Environment Variables

| Variable             | Description                         | Default              |
|----------------------|-------------------------------------|----------------------|
| `FLASK_ENV`          | `development` or `production`       | `production`         |
| `SECRET_KEY`         | Flask secret key (change in prod!)  | dev key              |
| `PORT`               | Server port                         | `5000`               |
| `BOT_CLIENT_ID`      | Discord application client ID       | `1483097263826800691`|
| `BOT_CLIENT_SECRET`  | Discord OAuth2 client secret        | —                    |
| `BOT_TOKEN`          | Discord bot token (for live stats)  | —                    |

---

## 🚢 Deploy to Railway / Render / Heroku

1. Push to GitHub
2. Connect your repo to Railway/Render/Heroku
3. Add environment variables in the dashboard
4. The `Procfile` handles gunicorn automatically

```bash
# Heroku
heroku create kaal-website
heroku config:set SECRET_KEY=your-secret BOT_TOKEN=your-token
git push heroku main
```

---

## 🔧 Connecting Live Bot Stats

To serve real-time data from your bot, edit `app.py` — replace the
`BOT_STATS` dict with calls to your bot's database or internal API:

```python
# Example: fetch from your bot's internal API
import requests

def get_live_stats():
    r = requests.get("http://your-bot-host:8080/stats", timeout=2)
    return r.json()
```

---

## 👑 Owner

**wlfkaal** · Discord ID: `1430910629774102628`

---

*Kaal™ — The Eternal Watcher. Control. Dominate. Erase.*
