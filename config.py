import os

class Config:
    # General paths
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    LOG_DIR = os.path.join(BASE_DIR, 'logs')
    MODULE_DIR = os.path.join(BASE_DIR, 'modules')

    # Ensure directories exist
    os.makedirs(LOG_DIR, exist_ok=True)
    os.makedirs(MODULE_DIR, exist_ok=True)

    # Log file
    OPERATION_LOG_FILE = os.path.join(LOG_DIR, 'operation.log')

    # API Keys
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', 'YOUR_OPENAI_API_KEY_HERE')

    # Web application settings
    WEB_STATIC_DIR = os.path.join(BASE_DIR, 'static')
    WEB_TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')

    # AI model settings
    AI_MODEL = "gpt-3.5-turbo"

    # Ensure static and template directories exist for the web app
    os.makedirs(WEB_STATIC_DIR, exist_ok=True)
    os.makedirs(WEB_TEMPLATE_DIR, exist_ok=True)