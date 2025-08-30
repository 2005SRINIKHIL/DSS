"""
Configuration file for AI Email Assistant
Handles API keys and model configurations
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for AI Email Assistant"""
    
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = 'static/uploads'
    
    # API Keys (Set these in your .env file)
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    
    # Model Configuration
    GEMINI_MODEL = 'gemini-pro'  # or 'gemini-pro-vision' for image support
    
    # AI Assistant Settings
    MAX_TOKENS = 1000
    TEMPERATURE = 0.7
    
    # Email Analysis Settings
    MAX_EMAIL_LENGTH = 5000
    SUPPORTED_FILE_TYPES = {'txt', 'eml', 'msg'}
    
    # Debug Settings
    DEBUG = True
    VERBOSE_LOGGING = True

# Model availability check
def check_api_availability():
    """Check which APIs are available based on environment variables"""
    available_apis = {
        'gemini': bool(Config.GEMINI_API_KEY),
        'openai': bool(Config.OPENAI_API_KEY),
        'offline_models': True  # Always available (will be trained models)
    }
    return available_apis
