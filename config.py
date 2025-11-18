import os
import logging
from dotenv import load_dotenv

load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# API Keys - OAuth tokens for security
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# Twitter OAuth 1.0a tokens
TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
TWITTER_ACCESS_TOKEN_SECRET = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')

# LinkedIn OAuth 2.0 tokens (use official API)
LINKEDIN_ACCESS_TOKEN = os.getenv('LINKEDIN_ACCESS_TOKEN')
LINKEDIN_CLIENT_ID = os.getenv('LINKEDIN_CLIENT_ID')

# Instagram Basic Display API tokens
INSTAGRAM_ACCESS_TOKEN = os.getenv('INSTAGRAM_ACCESS_TOKEN')
INSTAGRAM_USER_ID = os.getenv('INSTAGRAM_USER_ID')

# Configuration
CONTENT_THEMES = ['Technology', 'AI', 'Business', 'Lifestyle', 'Education']
PLATFORMS = ['twitter', 'linkedin', 'instagram']
POSTING_SCHEDULE = {
    'twitter': ['09:00', '12:00', '18:00'],
    'linkedin': ['08:00', '14:00'],
    'instagram': ['10:00', '16:00']
}

# Validate required environment variables (only warn for missing optional ones)
REQUIRED_VARS = ['OPENAI_API_KEY']
OPTIONAL_VARS = [
    'TWITTER_API_KEY', 'TWITTER_API_SECRET',
    'TWITTER_ACCESS_TOKEN', 'TWITTER_ACCESS_TOKEN_SECRET',
    'LINKEDIN_ACCESS_TOKEN', 'LINKEDIN_CLIENT_ID',
    'INSTAGRAM_ACCESS_TOKEN', 'INSTAGRAM_USER_ID'
]

missing_required = [var for var in REQUIRED_VARS if not os.getenv(var)]
missing_optional = [var for var in OPTIONAL_VARS if not os.getenv(var)]

if missing_required:
    logger.error(f"Missing required environment variables: {', '.join(missing_required)}")
    raise ValueError(f"Missing required environment variables: {', '.join(missing_required)}")

if missing_optional:
    logger.warning(f"Missing optional environment variables (some features may not work): {', '.join(missing_optional)}")
