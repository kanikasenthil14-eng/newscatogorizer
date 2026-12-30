#!/usr/bin/env python
"""
Django management script for News Categorizer project.
This script provides command-line utilities for managing the Django application.
"""
import os
import sys
from pathlib import Path

def check_environment():
    """
    Check if the environment is properly set up.
    """
    project_root = Path(__file__).resolve().parent
    settings_file = project_root / 'news_categorizer' / 'settings.py'
    if not settings_file.exists():
        print("Warning: settings.py not found. Make sure you're in the project root.")
    else:
        print(f"Settings file found at: {settings_file}")

def main():
    """
    Main function to run administrative tasks.
    Sets up the Django environment and executes management commands.
    """
    # Check environment before proceeding
    check_environment()

    # Set the Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_categorizer.settings')

    # Check if Django is installed
    try:
        from django.core.management import execute_from_command_line
        import django
        print(f"News Categorizer - Django {django.get_version()}")
        print("Available commands: runserver, makemigrations, migrate, shell, etc.")
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # Execute the command
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
