"""
Common test variables for Browser Test Authoring workflow.

Provides centralized variable definitions used across test suites.
Import in Robot Framework with:
    Variables    ../resources/variables/common.py
"""

import os
from pathlib import Path

# Browser configuration
BROWSER: str = os.getenv("BROWSER", "chromium")
HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
SLOW_MO: int = int(os.getenv("SLOW_MO", "0"))

# Timeouts (in seconds, converted to Robot Framework timedelta strings)
TIMEOUT: str = os.getenv("TIMEOUT", "10s")
RETRY_ASSERTIONS_FOR: str = os.getenv("RETRY_ASSERTIONS_FOR", "1s")

# Viewport
VIEWPORT_WIDTH: int = int(os.getenv("VIEWPORT_WIDTH", "1280"))
VIEWPORT_HEIGHT: int = int(os.getenv("VIEWPORT_HEIGHT", "720"))

# URLs - override via environment variables for different environments
BASE_URL: str = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
LOGIN_URL: str = f"{BASE_URL}/login"
FORM_URL: str = f"{BASE_URL}/inputs"
DROPDOWN_URL: str = f"{BASE_URL}/dropdown"
CHECKBOXES_URL: str = f"{BASE_URL}/checkboxes"
DYNAMIC_LOADING_URL: str = f"{BASE_URL}/dynamic_loading/1"

# Output paths
OUTPUT_DIR: str = str(Path(os.getenv("OUTPUT_DIR", "output")).resolve())
