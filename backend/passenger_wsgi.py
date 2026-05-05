#!/usr/bin/env python3
"""
Passenger WSGI entry point for cPanel deployment.
cPanel uses Phusion Passenger which looks for passenger_wsgi.py
in the project root directory.
"""
import os
import sys

# Add the project directory to the Python path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

# Load environment variables
from dotenv import load_dotenv
load_dotenv(os.path.join(PROJECT_ROOT, '.env'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
