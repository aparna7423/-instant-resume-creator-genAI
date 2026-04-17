# backend/config.py
# This file handles all configuration, including loading the API key.

import os
from dotenv import load_dotenv

# Find the absolute path of the root directory
basedir = os.path.abspath(os.path.dirname(__file__))

# Load the .env file from the root directory
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    """Set Flask configuration variables from a .env file."""

    # Get the Gemini API key from the environment variables
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

    # A check to ensure the API key is present, otherwise the app won't start.
    if not GEMINI_API_KEY:
        raise ValueError("FATAL: No GEMINI_API_KEY found in .env file. Please create one.")