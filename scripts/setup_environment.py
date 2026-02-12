#!/usr/bin/env python3
"""
Setup Browser Test Environment

Installs dependencies and initializes the Browser library for test execution.
This script handles the one-time setup required before running tests.

Usage:
    python scripts/setup_environment.py
    python scripts/setup_environment.py --skip-browsers
    python scripts/setup_environment.py --browser chromium
    python scripts/setup_environment.py --help
"""

import argparse
import logging
import subprocess
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        Parsed argument namespace.
    """
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--skip-browsers",
        action="store_true",
        help="Skip browser binary installation",
    )
    parser.add_argument(
        "--browser",
        choices=["chromium", "firefox", "webkit"],
        default=None,
        help="Install only a specific browser (default: all)",
    )
    return parser.parse_args()


def run_command(cmd: list[str], description: str) -> bool:
    """Run a shell command and log the result.

    Args:
        cmd: Command to execute as list of strings.
        description: Human-readable description of the command.

    Returns:
        True if the command succeeded, False otherwise.
    """
    logger.info("Step: %s", description)
    logger.info("Running: %s", " ".join(cmd))
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        logger.error("Failed: %s", description)
        if result.stderr:
            logger.error("stderr: %s", result.stderr)
        return False
    logger.info("Done: %s", description)
    return True


def main() -> None:
    """Set up the browser test environment."""
    args = parse_args()

    logger.info("Setting up Browser Test Authoring environment...")

    # Step 1: Install Python dependencies
    requirements_file = PROJECT_ROOT / "requirements.txt"
    if not run_command(
        [sys.executable, "-m", "pip", "install", "-r", str(requirements_file)],
        "Install Python dependencies",
    ):
        sys.exit(1)

    # Step 2: Initialize Browser library (installs Node.js dependencies)
    init_cmd = [sys.executable, "-m", "Browser.entry", "init"]
    if args.skip_browsers:
        init_cmd.append("--skip-browsers")
    if not run_command(init_cmd, "Initialize Browser library (Node.js + Playwright)"):
        # Try alternative command
        init_cmd_alt = ["rfbrowser", "init"]
        if args.skip_browsers:
            init_cmd_alt.append("--skip-browsers")
        if not run_command(init_cmd_alt, "Initialize Browser library (via rfbrowser CLI)"):
            sys.exit(1)

    # Step 3: Install specific browser if requested
    if args.browser and not args.skip_browsers:
        install_cmd = ["rfbrowser", "install", args.browser]
        if not run_command(install_cmd, f"Install {args.browser} browser"):
            logger.warning("Browser-specific install failed, browsers may already be available")

    # Step 4: Verify installation
    if not run_command(
        ["rfbrowser", "show-versions"],
        "Verify Browser library installation",
    ):
        logger.warning("Version check failed, but setup may still be functional")

    logger.info("Environment setup complete.")
    logger.info("Run tests with: python scripts/run_tests.py")


if __name__ == "__main__":
    main()
