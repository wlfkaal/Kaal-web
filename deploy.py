#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════╗
║        Kaal™ — Auto Deploy Script                        ║
║        Run this to get a live URL in minutes             ║
╚══════════════════════════════════════════════════════════╝

HOW TO USE:
  python deploy.py

This script will:
  1. Check your environment
  2. Initialize a git repo
  3. Give you step-by-step instructions for Railway / Render
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

# ── Colors ──────────────────────────────
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"
DIM    = "\033[2m"

def pr(color, msg):
    print(f"{color}{msg}{RESET}")

def banner():
    print(f"""
{RED}  ██╗  ██╗ █████╗  █████╗ ██╗     ™{RESET}
{RED}  ██║ ██╔╝██╔══██╗██╔══██╗██║{RESET}
{RED}  █████╔╝ ███████║███████║██║{RESET}
{RED}  ██╔═██╗ ██╔══██║██╔══██║██║{RESET}
{RED}  ██║  ██╗██║  ██║██║  ██║███████╗{RESET}
{RED}  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝{RESET}

{BOLD}  Kaal™ — Auto Deploy Helper{RESET}
{DIM}  The Eternal Watcher · wlfkaal{RESET}
""")

def check_git():
    try:
        subprocess.run(["git", "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def init_git():
    """Initialize git repo if not already done."""
    if not Path(".git").exists():
        pr(CYAN, "\n► Initializing git repository...")
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(
            ["git", "commit", "-m", "🚀 Initial commit — Kaal™ website"],
            check=True,
        )
        pr(GREEN, "  ✓ Git repo initialized and files committed")
    else:
        pr(YELLOW, "\n► Git repo already exists — adding latest changes...")
        subprocess.run(["git", "add", "."], check=True)
        result = subprocess.run(
            ["git", "status", "--porcelain"], capture_output=True, text=True
        )
        if result.stdout.strip():
            subprocess.run(
                ["git", "commit", "-m", "♻️  Update Kaal™ website"],
                check=True,
            )
            pr(GREEN, "  ✓ Changes committed")
        else:
            pr(GREEN, "  ✓ No changes — repo is up to date")

def check_files():
    """Verify required files are present."""
    required = ["app.py", "config.py", "requirements.txt", "Procfile", "wsgi.py"]
    pr(CYAN, "\n► Checking required files...")
    all_ok = True
    for f in required:
        exists = Path(f).exists()
        status = f"{GREEN}✓{RESET}" if exists else f"{RED}✗{RESET}"
        print(f"  {status} {f}")
        if not exists:
            all_ok = False
    return all_ok

def show_railway_steps():
    pr(BOLD + CYAN, "\n" + "═" * 58)
    pr(BOLD + RED,  "  🚂  OPTION 1 — Railway.app  (FREE · Fastest)")
    pr(BOLD + CYAN, "═" * 58 + RESET)
    print(f"""
  {BOLD}Step 1:{RESET} Push to GitHub
  {DIM}  (if you haven't already){RESET}

    git remote add origin https://github.com/YOUR_USER/kaal-website.git
    git branch -M main
    git push -u origin main

  {BOLD}Step 2:{RESET} Go to {CYAN}https://railway.app{RESET}
  {BOLD}Step 3:{RESET} Click {YELLOW}"New Project"{RESET} → {YELLOW}"Deploy from GitHub repo"{RESET}
  {BOLD}Step 4:{RESET} Select your {YELLOW}kaal-website{RESET} repo
  {BOLD}Step 5:{RESET} Railway auto-detects Python → click {YELLOW}"Deploy Now"{RESET}
  {BOLD}Step 6:{RESET} Go to {YELLOW}Settings → Domains → Generate Domain{RESET}

  {GREEN}✓ Your site will be live at:{RESET}
    {BOLD}https://kaal-website.up.railway.app{RESET}
    {DIM}(exact URL shown after deploy){RESET}
""")

def show_render_steps():
    pr(BOLD + CYAN, "\n" + "═" * 58)
    pr(BOLD + RED,  "  🌐  OPTION 2 — Render.com  (FREE · Easy)")
    pr(BOLD + CYAN, "═" * 58 + RESET)
    print(f"""
  {BOLD}Step 1:{RESET} Push to GitHub (same as above)

  {BOLD}Step 2:{RESET} Go to {CYAN}https://render.com{RESET}
  {BOLD}Step 3:{RESET} Click {YELLOW}"New +" → "Web Service"{RESET}
  {BOLD}Step 4:{RESET} Connect GitHub → select {YELLOW}kaal-website{RESET}
  {BOLD}Step 5:{RESET} Fill in:
    • {YELLOW}Name:{RESET}          kaal-website
    • {YELLOW}Runtime:{RESET}       Python 3
    • {YELLOW}Build Command:{RESET} pip install -r requirements.txt
    • {YELLOW}Start Command:{RESET} gunicorn wsgi:app --bind 0.0.0.0:\$PORT
  {BOLD}Step 6:{RESET} Click {YELLOW}"Create Web Service"{RESET}

  {GREEN}✓ Your site will be live at:{RESET}
    {BOLD}https://kaal-website.onrender.com{RESET}
    {DIM}(exact URL shown after deploy){RESET}
""")

def show_replit_steps():
    pr(BOLD + CYAN, "\n" + "═" * 58)
    pr(BOLD + RED,  "  🔄  OPTION 3 — Replit  (FREE · No GitHub needed)")
    pr(BOLD + CYAN, "═" * 58 + RESET)
    print(f"""
  {BOLD}Step 1:{RESET} Go to {CYAN}https://replit.com{RESET} and sign in
  {BOLD}Step 2:{RESET} Click {YELLOW}"Create Repl" → "Import from ZIP"{RESET}
  {BOLD}Step 3:{RESET} Upload {YELLOW}kaal_website.zip{RESET}
  {BOLD}Step 4:{RESET} In the Shell tab, run:
    {DIM}pip install -r requirements.txt{RESET}
  {BOLD}Step 5:{RESET} In {YELLOW}.replit{RESET} file set:
    {DIM}run = "python app.py"{RESET}
  {BOLD}Step 6:{RESET} Click the green {YELLOW}▶ Run{RESET} button

  {GREEN}✓ Your site will be live at:{RESET}
    {BOLD}https://kaal-website.YOUR_USER.repl.co{RESET}
""")

def show_env_vars():
    pr(BOLD + CYAN, "\n" + "═" * 58)
    pr(BOLD + YELLOW, "  ⚙️   Set These Environment Variables on Your Platform")
    pr(BOLD + CYAN, "═" * 58 + RESET)
    print(f"""
  {BOLD}Variable{RESET}           {BOLD}Value{RESET}
  ─────────────────────────────────────────────
  SECRET_KEY         {DIM}(auto-generated by platform){RESET}
  FLASK_ENV          production
  BOT_CLIENT_ID      1483097263826800691
  BOT_TOKEN          {DIM}(your bot token — optional for live stats){RESET}
  BOT_CLIENT_SECRET  {DIM}(for OAuth2 login — optional){RESET}

  {DIM}On Railway: Settings → Variables → Add Variable
  On Render:  Environment → Add Environment Variable{RESET}
""")

def show_summary():
    pr(BOLD + CYAN, "\n" + "═" * 58)
    pr(BOLD + GREEN, "  🎉  Kaal™ Website — Ready to Deploy!")
    pr(BOLD + CYAN, "═" * 58 + RESET)
    print(f"""
  {BOLD}Files ready in this folder:{RESET}

    {GREEN}✓{RESET}  app.py              ← Flask application
    {GREEN}✓{RESET}  config.py           ← Configuration
    {GREEN}✓{RESET}  wsgi.py             ← WSGI entry point
    {GREEN}✓{RESET}  requirements.txt    ← Dependencies
    {GREEN}✓{RESET}  Procfile            ← Gunicorn command
    {GREEN}✓{RESET}  railway.json        ← Railway config
    {GREEN}✓{RESET}  render.yaml         ← Render config
    {GREEN}✓{RESET}  runtime.txt         ← Python 3.11
    {GREEN}✓{RESET}  templates/          ← All 7 HTML pages

  {BOLD}Your live URL will look like:{RESET}
    {CYAN}https://kaal-website.up.railway.app{RESET}   (Railway)
    {CYAN}https://kaal-website.onrender.com{RESET}     (Render)
    {CYAN}https://kaal-website.USER.repl.co{RESET}     (Replit)

  {BOLD}Pages available:{RESET}
    /           → Home
    /commands   → Commands
    /status     → Live Status
    /owners     → Owners (wlfkaal)
    /docs       → Security Docs
    /api/stats  → REST API

  {DIM}Owned by wlfkaal · Kaal™ — The Eternal Watcher{RESET}
""")

def main():
    banner()

    # Check git
    if not check_git():
        pr(RED, "✗ Git is not installed. Install from https://git-scm.com/")
        sys.exit(1)

    # Check files
    if not check_files():
        pr(RED, "\n✗ Some required files are missing. Run from the kaal_website folder.")
        sys.exit(1)

    # Init git
    init_git()

    # Show all options
    show_railway_steps()
    show_render_steps()
    show_replit_steps()
    show_env_vars()
    show_summary()

    # Ask to open browser
    choice = input(f"\n{BOLD}Open Railway in browser now? (y/n):{RESET} ").strip().lower()
    if choice == "y":
        webbrowser.open("https://railway.app/new")
        pr(GREEN, "► Opening Railway.app...")

    print(f"\n{DIM}Run this script anytime: python deploy.py{RESET}\n")

if __name__ == "__main__":
    main()
