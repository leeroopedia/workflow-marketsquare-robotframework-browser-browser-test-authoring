#!/usr/bin/env python3
"""
Run Browser Test Suites

Entry point for executing the browser test authoring workflow test suites.
Wraps Robot Framework execution with sensible defaults and configuration.

Usage:
    python scripts/run_tests.py
    python scripts/run_tests.py --suite basic
    python scripts/run_tests.py --suite advanced --browser firefox
    python scripts/run_tests.py --headed --browser chromium
    python scripts/run_tests.py --help
"""

import argparse
import logging
import os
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
        "--suite",
        choices=["basic", "advanced", "all"],
        default="all",
        help="Which test suite to run (default: all)",
    )
    parser.add_argument(
        "--browser",
        choices=["chromium", "firefox", "webkit"],
        default="chromium",
        help="Browser engine to use (default: chromium)",
    )
    parser.add_argument(
        "--headed",
        action="store_true",
        help="Run with visible browser window (default: headless)",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output",
        help="Directory for test output files (default: output)",
    )
    parser.add_argument(
        "--log-level",
        choices=["TRACE", "DEBUG", "INFO", "WARN", "ERROR"],
        default="INFO",
        help="Robot Framework log level (default: INFO)",
    )
    parser.add_argument(
        "--base-url",
        type=str,
        default="https://the-internet.herokuapp.com",
        help="Base URL for the test application",
    )
    return parser.parse_args()


def build_robot_command(args: argparse.Namespace) -> list[str]:
    """Build the Robot Framework command from parsed arguments.

    Args:
        args: Parsed command-line arguments.

    Returns:
        List of command-line arguments for robot execution.
    """
    cmd = [
        sys.executable, "-m", "robot",
        "--outputdir", str(PROJECT_ROOT / args.output_dir),
        "--loglevel", args.log_level,
        "--variable", f"BROWSER:{args.browser}",
        "--variable", f"HEADLESS:{'false' if args.headed else 'true'}",
        "--variable", f"BASE_URL:{args.base_url}",
    ]

    # Determine test path
    tests_dir = PROJECT_ROOT / "tests"
    if args.suite == "all":
        cmd.append(str(tests_dir))
    else:
        cmd.append(str(tests_dir / args.suite))

    return cmd


def main() -> None:
    """Execute the browser test suites."""
    args = parse_args()

    logger.info("Browser Test Authoring - Test Runner")
    logger.info("Browser: %s | Headless: %s | Suite: %s",
                args.browser, not args.headed, args.suite)

    # Set environment variables for test configuration
    os.environ["BROWSER"] = args.browser
    os.environ["HEADLESS"] = "false" if args.headed else "true"
    os.environ["BASE_URL"] = args.base_url

    cmd = build_robot_command(args)
    logger.info("Running: %s", " ".join(cmd))

    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT))

    if result.returncode == 0:
        logger.info("All tests passed.")
    else:
        logger.error("Tests failed with exit code %d", result.returncode)

    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
