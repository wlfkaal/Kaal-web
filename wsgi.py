"""WSGI entry point for gunicorn / production servers."""
from app import app

if __name__ == "__main__":
    app.run()
