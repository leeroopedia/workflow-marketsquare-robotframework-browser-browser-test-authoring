"""
Browser Lifecycle Manager

Demonstrates the Browser library's browser/context/page hierarchy and
provides a Python library that can be used alongside the Browser library
for custom lifecycle management patterns.

The Browser library manages a stack:
    Browser → Context → Page
    - Each Browser can have multiple Contexts
    - Each Context can have multiple Pages
    - Contexts provide session isolation (cookies, storage, auth)

Usage in Robot Framework:
    Library    Browser
    Library    src/lifecycle/browser_manager.py
"""

import logging
from dataclasses import dataclass, field
from typing import Any

logger = logging.getLogger(__name__)


@dataclass
class BrowserConfig:
    """Configuration for a browser instance.

    Args:
        browser_type: Browser engine to use (chromium, firefox, webkit).
        headless: Whether to run in headless mode.
        slow_mo: Milliseconds to slow down operations (for debugging).
        timeout: Default timeout for operations in milliseconds.
        viewport_width: Default viewport width in pixels.
        viewport_height: Default viewport height in pixels.
    """

    browser_type: str = "chromium"
    headless: bool = True
    slow_mo: int = 0
    timeout: int = 10000
    viewport_width: int = 1280
    viewport_height: int = 720
    extra_args: list[str] = field(default_factory=list)

    def to_robot_args(self) -> dict[str, Any]:
        """Convert to keyword arguments for New Browser / New Context.

        Returns:
            Dictionary of keyword arguments compatible with Browser library keywords.
        """
        return {
            "browser": self.browser_type,
            "headless": self.headless,
            "slowMo": f"{self.slow_mo}ms",
        }

    def to_context_args(self) -> dict[str, Any]:
        """Convert to keyword arguments for New Context.

        Returns:
            Dictionary of keyword arguments for context creation.
        """
        return {
            "viewport": {
                "width": self.viewport_width,
                "height": self.viewport_height,
            },
        }


@dataclass
class ContextConfig:
    """Configuration for a browser context.

    Browser contexts provide isolated browser sessions. Each context has its
    own cookies, local storage, and session storage. This is useful for:
    - Testing multiple users simultaneously
    - Testing authenticated vs unauthenticated states
    - Isolating test state between test cases

    Args:
        viewport_width: Viewport width in pixels.
        viewport_height: Viewport height in pixels.
        locale: Browser locale (e.g., 'en-US', 'de-DE').
        ignore_https_errors: Whether to ignore HTTPS certificate errors.
        base_url: Base URL for relative navigation.
        http_credentials: Dict with 'username' and 'password' for basic auth.
    """

    viewport_width: int = 1280
    viewport_height: int = 720
    locale: str = "en-US"
    ignore_https_errors: bool = False
    base_url: str | None = None
    http_credentials: dict[str, str] | None = None

    def to_robot_args(self) -> dict[str, Any]:
        """Convert to keyword arguments for New Context.

        Returns:
            Dictionary of keyword arguments compatible with Browser library keywords.
        """
        args: dict[str, Any] = {
            "viewport": {
                "width": self.viewport_width,
                "height": self.viewport_height,
            },
            "locale": self.locale,
            "ignoreHTTPSErrors": self.ignore_https_errors,
        }
        if self.base_url:
            args["baseURL"] = self.base_url
        if self.http_credentials:
            args["httpCredentials"] = self.http_credentials
        return args


def validate_browser_type(browser_type: str) -> str:
    """Validate that the browser type is supported.

    Args:
        browser_type: Browser engine name to validate.

    Returns:
        The validated browser type string.

    Raises:
        ValueError: If browser_type is not one of the supported engines.
    """
    supported = {"chromium", "firefox", "webkit"}
    if browser_type.lower() not in supported:
        raise ValueError(
            f"Unsupported browser: {browser_type}. "
            f"Supported browsers: {', '.join(sorted(supported))}"
        )
    return browser_type.lower()


def validate_viewport(width: int, height: int) -> tuple[int, int]:
    """Validate viewport dimensions.

    Args:
        width: Viewport width in pixels.
        height: Viewport height in pixels.

    Returns:
        Tuple of validated (width, height).

    Raises:
        ValueError: If dimensions are not positive integers.
    """
    if width <= 0 or height <= 0:
        raise ValueError(
            f"Viewport dimensions must be positive: got {width}x{height}"
        )
    return (width, height)
