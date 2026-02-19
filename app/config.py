"""Application configuration and constants."""

import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
WORDLIST_DIR = DATA_DIR / "wordlists"
REPORTS_DIR = BASE_DIR / "reports"

# Ensure directories exist
REPORTS_DIR.mkdir(exist_ok=True)

# HTTP Client settings
DEFAULT_TIMEOUT = 10.0
DEFAULT_RETRIES = 3
USER_AGENT = "WebEnum/1.0 (Python Web Enumeration Tool)"

# Crawling settings
MAX_CRAWL_DEPTH = 2
MAX_CRAWL_LINKS = 500

# Directory enumeration
DEFAULT_DIRS_WORDLIST = WORDLIST_DIR / "dirs_small.txt"
DEFAULT_SUBDOMAINS_WORDLIST = WORDLIST_DIR / "subdomains_small.txt"

# Threading settings
MAX_THREADS = 5
QUEUE_TIMEOUT = 30

# UI settings
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
WINDOW_TITLE = "WebEnum - Web Enumeration Tool"

# Logging
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_LEVEL = "INFO"
