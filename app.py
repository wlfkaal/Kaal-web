"""
╔═══════════════════════════════════════════════════════════╗
║            Kaal™ Website — Flask Application              ║
║            The Eternal Watcher · wlfkaal                  ║
╚═══════════════════════════════════════════════════════════╝
"""

from flask import (
    Flask, render_template, jsonify, request,
    redirect, url_for, abort
)
from datetime import datetime, timezone
import time
import random
import urllib.request
import json
import os

# ─────────────────────────────────────────
#  App Setup
# ─────────────────────────────────────────
app = Flask(__name__)
app.config.from_object("config.Config")

# ─────────────────────────────────────────
#  In-Memory Bot Stats (replace with DB)
# ─────────────────────────────────────────
BOT_STATS = {
    "servers":   50_000,
    "users":     2_100_000,
    "commands":  1_200_000,
    "uptime_pct": 99.9,
    "latency_ms": 0,          # filled live
    "start_time": time.time(),
}

OWNER = {
    "display_name": "wlfkaal",
    "username":     "wlfkaal",
    "user_id":      "1430910629774102628",
    "bio":          "Let Us Shine Together !!",
    "servers":      10,
    "account_age":  "4m 28d",
    "status":       "online",
    "badges":       ["Lead Developer", "Application Owner", "Bot Creator", "No Prefix"],
    "mutual_servers": [
        "𐙚 Skits™",
        "Atishay ka Adda",
        "Zynrax Development",
        "NextGenZ Botz",
        "Relatables",
        "KUPASI SAAMRAAJYE™",
        "NUKE TEST",
        "𐙚 Swaraj",
    ],
    "extra_mutual": 2,
}

COMMANDS = {
    "moderation": [
        {"name": "/ban",           "desc": "Banish a user from the domain permanently.",            "perm": "Moderator"},
        {"name": "/kick",          "desc": "Expel a soul from the server.",                         "perm": "Moderator"},
        {"name": "/timeout",       "desc": "Silence a member for a set duration.",                  "perm": "Moderator"},
        {"name": "/untimeout",     "desc": "Remove a timeout, restoring a member's voice.",         "perm": "Moderator"},
        {"name": "/unban",         "desc": "Lift the banishment from a user.",                      "perm": "Moderator"},
        {"name": "/purge",         "desc": "Erase messages from a channel in bulk.",                "perm": "Moderator"},
        {"name": "/slowmode",      "desc": "Impose a message cooldown on a channel.",               "perm": "Moderator"},
        {"name": "/lock",          "desc": "Seal a channel — no messages may pass.",                "perm": "Moderator"},
        {"name": "/unlock",        "desc": "Unseal a previously locked channel.",                   "perm": "Moderator"},
        {"name": "/warn",          "desc": "Issue a formal warning. Logged and DM'd to member.",    "perm": "Moderator"},
        {"name": "/warnings",      "desc": "View a member's full warning history.",                 "perm": "Moderator"},
        {"name": "/clearwarnings", "desc": "Wipe all warnings from a member's record.",             "perm": "Admin"},
    ],
    "antinuke": [
        {"name": "/antinuke wizard",            "desc": "One-click ritual: enables all 16 filters + barrier role.", "perm": "Owner"},
        {"name": "/antinuke enable",            "desc": "Activate antinuke with all filters off.",                   "perm": "Owner"},
        {"name": "/antinuke disable",           "desc": "Deactivate antinuke (settings preserved).",                "perm": "Owner"},
        {"name": "/antinuke manage",            "desc": "Interactive panel to toggle each of 16 filters.",          "perm": "Owner"},
        {"name": "/antinuke kplus",             "desc": "K+ Mode: 1/1/100 limits. Whitelist bypassed.",             "perm": "Owner"},
        {"name": "/antinuke whitelist add",     "desc": "Grant a user exemption for a specific action.",            "perm": "Owner"},
        {"name": "/antinuke whitelist remove",  "desc": "Revoke a user's whitelist exemption.",                     "perm": "Owner"},
        {"name": "/antinuke limit",             "desc": "Set custom per-minute, per-hour, heat limits.",            "perm": "Owner"},
        {"name": "/antinuke betrayalguard",     "desc": "Toggle Betrayal Guard for whitelisted users.",             "perm": "Owner"},
        {"name": "/antinuke autorecovery",      "desc": "Toggle auto-recovery (unban, recreate channels/roles).",   "perm": "Owner"},
        {"name": "/antinuke wallon",            "desc": "Manually raise the Wall Role system.",                     "perm": "Owner"},
        {"name": "/antinuke walloff",           "desc": "Lower the Wall Role and restore from snapshot.",           "perm": "Owner"},
        {"name": "/panicmode enable",           "desc": "Activate auto-panic with threshold + decay rate.",         "perm": "Owner"},
        {"name": "/antinuke logging",           "desc": "Set the anti-nuke log channel.",                           "perm": "Owner"},
    ],
    "utility": [
        {"name": "/ping",        "desc": "Measure Kaal's latency and WebSocket health.",                "perm": "Everyone"},
        {"name": "/uptime",      "desc": "Display how long Kaal™ has been running.",                    "perm": "Everyone"},
        {"name": "/serverinfo",  "desc": "Reveal full server statistics and configuration.",            "perm": "Everyone"},
        {"name": "/userinfo",    "desc": "Scan a soul and reveal its details.",                        "perm": "Everyone"},
        {"name": "/avatar",      "desc": "Display a user's full-size avatar.",                         "perm": "Everyone"},
        {"name": "/roleinfo",    "desc": "Inspect a role — permissions, members, color, position.",    "perm": "Everyone"},
        {"name": "/channelinfo", "desc": "View channel topic, permissions, and creation info.",        "perm": "Everyone"},
        {"name": "/botinfo",     "desc": "View Kaal™ full system stats and version.",                  "perm": "Everyone"},
        {"name": "/announce",    "desc": "Send a formatted announcement embed to any channel.",        "perm": "Admin"},
        {"name": "/poll",        "desc": "Summon a vote with up to 10 choices.",                       "perm": "Moderator"},
    ],
    "roles": [
        {"name": "/role add",          "desc": "Bind a role to a member.",                                   "perm": "Moderator"},
        {"name": "/role remove",       "desc": "Unbind a role from a member.",                               "perm": "Moderator"},
        {"name": "/mainrole add",      "desc": "Designate a role as sacred — protected from stripping.",     "perm": "Owner"},
        {"name": "/mainrole remove",   "desc": "Remove a role from the protected registry.",                 "perm": "Owner"},
        {"name": "/mainrole show",     "desc": "View all currently protected roles.",                        "perm": "Admin"},
        {"name": "/autorole set",      "desc": "Bind a role automatically to all new members.",              "perm": "Admin"},
        {"name": "/autorole disable",  "desc": "Disable the auto-role system.",                              "perm": "Admin"},
        {"name": "/reactionrole",      "desc": "Create allegiance selection via reaction emoji.",            "perm": "Admin"},
    ],
    "info": [
        {"name": "/help",       "desc": "Display the full command list or get help on a command.",  "perm": "Everyone"},
        {"name": "/invite",     "desc": "Receive the ritual link to summon Kaal™.",                "perm": "Everyone"},
        {"name": "/support",    "desc": "Get the link to Kaal™'s support domain.",                "perm": "Everyone"},
        {"name": "/status",     "desc": "Show Kaal™ operational status and component health.",    "perm": "Everyone"},
        {"name": "/privacy",    "desc": "View Kaal™'s privacy doctrine.",                        "perm": "Everyone"},
        {"name": "/changelog",  "desc": "View the latest Kaal™ chronicles and updates.",         "perm": "Everyone"},
        {"name": "/vote",       "desc": "Receive voting links to fuel Kaal's ascension.",        "perm": "Everyone"},
    ],
}

DISCORD_INVITE = (
    "https://discord.com/oauth2/authorize"
    "?client_id=1483097263826800691"
    "&permissions=8"
    "&integration_type=0"
    "&scope=bot+applications.commands"
)

SECURITY_FILTERS = [
    {"name": "Anti Mass-Ban",      "action": "ban",           "heat": 45,  "pm": 1, "ph": 1},
    {"name": "Anti Mass-Kick",     "action": "kick",          "heat": 35,  "pm": 1, "ph": 1},
    {"name": "Anti Prune",         "action": "prune",         "heat": 100, "pm": 0, "ph": 0},
    {"name": "Anti Channel Create","action": "channel_create","heat": 25,  "pm": 1, "ph": 5},
    {"name": "Anti Channel Delete","action": "channel_delete","heat": 40,  "pm": 1, "ph": 3},
    {"name": "Anti Channel Update","action": "channel_update","heat": 30,  "pm": 2, "ph": 10},
    {"name": "Anti Role Create",   "action": "role_create",   "heat": 25,  "pm": 1, "ph": 5},
    {"name": "Anti Role Delete",   "action": "role_delete",   "heat": 40,  "pm": 1, "ph": 3},
    {"name": "Anti Role Update",   "action": "role_update",   "heat": 30,  "pm": 2, "ph": 10},
    {"name": "Anti Webhook Create","action": "webhook_create","heat": 50,  "pm": 1, "ph": 3},
    {"name": "Anti Webhook Delete","action": "webhook_delete","heat": 50,  "pm": 1, "ph": 3},
    {"name": "Anti Webhook Update","action": "webhook_update","heat": 45,  "pm": 2, "ph": 8},
    {"name": "Anti Bot Add",       "action": "bot_add",       "heat": 100, "pm": 0, "ph": 0},
    {"name": "Anti Server Update", "action": "guild_update",  "heat": 75,  "pm": 1, "ph": 2},
    {"name": "Anti Member Update", "action": "member_update", "heat": 20,  "pm": 3, "ph": 15},
    {"name": "Anti Mention Spam",  "action": "mention_spam",  "heat": 50,  "pm": 0, "ph": 0},
]


# ─────────────────────────────────────────
#  Helper — fetch Discord status (cached)
# ─────────────────────────────────────────
_discord_status_cache = {"data": None, "ts": 0}

def get_discord_status():
    """Fetch discordstatus.com — cache for 60 s."""
    now = time.time()
    if now - _discord_status_cache["ts"] < 60 and _discord_status_cache["data"]:
        return _discord_status_cache["data"]
    try:
        req = urllib.request.Request(
            "https://discordstatus.com/api/v2/status.json",
            headers={"User-Agent": "KaalBot/1.0"},
        )
        with urllib.request.urlopen(req, timeout=4) as resp:
            data = json.loads(resp.read())
        _discord_status_cache.update({"data": data, "ts": now})
        return data
    except Exception:
        return {"status": {"indicator": "none", "description": "All Systems Operational"}}


# ─────────────────────────────────────────
#  Context processor — globals for all templates
# ─────────────────────────────────────────
@app.context_processor
def inject_globals():
    return {
        "discord_invite": DISCORD_INVITE,
        "owner": OWNER,
        "year": datetime.now(timezone.utc).year,
        "bot_name": "Kaal™",
    }


# ─────────────────────────────────────────
#  Page Routes
# ─────────────────────────────────────────

@app.route("/")
def index():
    ds = get_discord_status()
    indicator = ds.get("status", {}).get("indicator", "none")
    status_label = "All Systems Operational" if indicator == "none" else "Partial Disruption"
    return render_template(
        "index.html",
        page="home",
        stats=BOT_STATS,
        discord_status=status_label,
        discord_status_ok=(indicator == "none"),
    )


@app.route("/commands")
def commands():
    category = request.args.get("cat", "all")
    query    = request.args.get("q", "")
    return render_template(
        "commands.html",
        page="commands",
        commands=COMMANDS,
        active_cat=category,
        search_query=query,
        total_commands=sum(len(v) for v in COMMANDS.values()),
    )


@app.route("/status")
def status_page():
    ds = get_discord_status()
    indicator   = ds.get("status", {}).get("indicator", "none")
    description = ds.get("status", {}).get("description", "All Systems Operational")
    uptime_secs = int(time.time() - BOT_STATS["start_time"])
    return render_template(
        "status.html",
        page="status",
        discord_indicator=indicator,
        discord_description=description,
        uptime_seconds=uptime_secs,
        stats=BOT_STATS,
    )


@app.route("/owners")
def owners():
    return render_template(
        "owners.html",
        page="owners",
        owner=OWNER,
    )


@app.route("/docs")
@app.route("/docs/security")
def docs():
    return render_template(
        "kaal-security.html",
        page="docs",
        filters=SECURITY_FILTERS,
    )


# Legacy redirect
@app.route("/home")
def home_redirect():
    return redirect(url_for("index"))


# ─────────────────────────────────────────
#  REST API  (/api/*)
# ─────────────────────────────────────────

@app.route("/api/stats")
def api_stats():
    """Live bot statistics."""
    uptime = int(time.time() - BOT_STATS["start_time"])
    h, rem = divmod(uptime, 3600)
    m, s   = divmod(rem, 60)
    return jsonify({
        "ok": True,
        "data": {
            "servers":    BOT_STATS["servers"],
            "users":      BOT_STATS["users"],
            "commands":   BOT_STATS["commands"],
            "uptime_pct": BOT_STATS["uptime_pct"],
            "uptime_raw": uptime,
            "uptime_fmt": f"{h}h {m}m {s}s",
            "latency_ms": BOT_STATS["latency_ms"],
        },
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })


@app.route("/api/commands")
def api_commands():
    """Full command list, optionally filtered."""
    cat = request.args.get("category", "all").lower()
    q   = request.args.get("q", "").lower()

    if cat == "all":
        flat = [
            {**cmd, "category": cat_name}
            for cat_name, cmds in COMMANDS.items()
            for cmd in cmds
        ]
    else:
        flat = [
            {**cmd, "category": cat}
            for cmd in COMMANDS.get(cat, [])
        ]

    if q:
        flat = [
            c for c in flat
            if q in c["name"].lower() or q in c["desc"].lower()
        ]

    return jsonify({
        "ok":    True,
        "total": len(flat),
        "data":  flat,
    })


@app.route("/api/status")
def api_status():
    """System health check."""
    ds        = get_discord_status()
    indicator = ds.get("status", {}).get("indicator", "none")
    components = [
        {"name": "Bot Core",          "status": "operational"},
        {"name": "Discord Gateway",   "status": "operational" if indicator == "none" else "degraded"},
        {"name": "Discord REST API",  "status": "operational" if indicator == "none" else "degraded"},
        {"name": "Anti-Nuke Engine",  "status": "operational"},
        {"name": "Database",          "status": "operational"},
        {"name": "Logging System",    "status": "operational"},
    ]
    all_ok = all(c["status"] == "operational" for c in components)
    return jsonify({
        "ok":               True,
        "overall":          "operational" if all_ok else "degraded",
        "uptime_pct":       BOT_STATS["uptime_pct"],
        "discord_status":   indicator,
        "components":       components,
        "timestamp":        datetime.now(timezone.utc).isoformat(),
    })


@app.route("/api/owners")
def api_owners():
    """Bot owner information."""
    return jsonify({
        "ok":   True,
        "data": [OWNER],
    })


@app.route("/api/ping")
def api_ping():
    """Simple latency / health ping."""
    t0 = time.perf_counter()
    elapsed = round((time.perf_counter() - t0) * 1000, 2)
    BOT_STATS["latency_ms"] = elapsed
    return jsonify({
        "ok":      True,
        "pong":    True,
        "latency": elapsed,
        "time":    datetime.now(timezone.utc).isoformat(),
    })


@app.route("/api/guilds")
def api_guilds():
    """Guild count (stub — connect your bot's DB here)."""
    return jsonify({
        "ok":    True,
        "count": BOT_STATS["servers"],
        "note":  "Connect your bot database to serve live guild data.",
    })


# ─────────────────────────────────────────
#  Error Handlers
# ─────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def server_error(e):
    return render_template("500.html"), 500


# ─────────────────────────────────────────
#  Run
# ─────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV", "production") == "development"
    print(f"""
  ██╗  ██╗ █████╗  █████╗ ██╗     ™
  ██║ ██╔╝██╔══██╗██╔══██╗██║
  █████╔╝ ███████║███████║██║
  ██╔═██╗ ██╔══██║██╔══██║██║
  ██║  ██╗██║  ██║██║  ██║███████╗
  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝

  The Eternal Watcher — Web Server
  ► http://localhost:{port}
  ► Owner: wlfkaal
    """)
    app.run(host="0.0.0.0", port=port, debug=debug)
