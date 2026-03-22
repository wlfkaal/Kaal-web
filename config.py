"""
Kaal™ — Flask Configuration
"""

import os

class Config:
    # ── Core ──────────────────────────────────────
    SECRET_KEY        = os.environ.get("SECRET_KEY", "kaal-eternal-watcher-change-in-prod")
    DEBUG             = False
    TESTING           = False

    # ── Bot ───────────────────────────────────────
    BOT_CLIENT_ID     = os.environ.get("BOT_CLIENT_ID",     "1483097263826800691")
    BOT_CLIENT_SECRET = os.environ.get("BOT_CLIENT_SECRET", "")
    BOT_TOKEN         = os.environ.get("BOT_TOKEN",         "")

    # ── Discord OAuth2 ────────────────────────────
    DISCORD_OAUTH_URL = (
        "https://discord.com/oauth2/authorize"
        f"?client_id={BOT_CLIENT_ID}"
        "&permissions=8"
        "&integration_type=0"
        "&scope=bot+applications.commands"
    )

    # ── Server ────────────────────────────────────
    HOST              = os.environ.get("HOST", "0.0.0.0")
    PORT              = int(os.environ.get("PORT", 5000))

    # ── Cache ─────────────────────────────────────
    DISCORD_STATUS_CACHE_TTL = 60   # seconds

    # ── Meta ──────────────────────────────────────
    SITE_NAME         = "Kaal™"
    SITE_TAGLINE      = "The Eternal Watcher"
    SITE_DESCRIPTION  = (
        "A powerful Discord entity forged for moderation, "
        "control, and absolute authority over your server."
    )
    OWNER_NAME        = "wlfkaal"
    OWNER_ID          = "1430910629774102628"


class DevelopmentConfig(Config):
    DEBUG      = True
    SECRET_KEY = "kaal-dev-secret"


class ProductionConfig(Config):
    DEBUG      = False
    # In production, always set SECRET_KEY via environment variable!


# Map name → class
config_map = {
    "development": DevelopmentConfig,
    "production":  ProductionConfig,
    "default":     Config,
}
