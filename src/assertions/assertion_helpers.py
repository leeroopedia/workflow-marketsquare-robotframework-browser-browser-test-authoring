"""
Assertion Helpers

Documents and provides utilities for the Browser library's assertion system.

The Browser library has a built-in assertion mechanism where getter keywords
(Get Text, Get Title, Get Url, etc.) accept optional assertion_operator and
assertion_expected parameters. When provided, the keyword automatically retries
the assertion until it passes or the retry_assertions_for timeout expires.

Supported assertion operators:
    ==          Equal
    !=          Not equal
    <           Less than
    >           Greater than
    <=          Less than or equal
    >=          Greater than or equal
    contains    String contains
    not contains String does not contain
    starts      String starts with
    ends        String ends with
    matches     Regex match
    validate    Custom Python expression (value accessible as 'value')

The retry mechanism (with_assertion_polling) works as follows:
    1. Execute the getter keyword to retrieve the current value
    2. Apply the assertion operator against the expected value
    3. If assertion fails and retry time remains, wait 10ms and retry
    4. If assertion passes, return the value
    5. If retry timeout expires, raise AssertionError
"""

import logging
import re
from typing import Any

logger = logging.getLogger(__name__)


# Mapping of assertion operator names to their descriptions
ASSERTION_OPERATORS: dict[str, str] = {
    "==": "Equal - exact match comparison",
    "!=": "Not equal - value must differ",
    "<": "Less than - numeric comparison",
    ">": "Greater than - numeric comparison",
    "<=": "Less than or equal - numeric comparison",
    ">=": "Greater than or equal - numeric comparison",
    "contains": "String contains - substring check",
    "not contains": "String does not contain - negative substring check",
    "starts": "Starts with - string prefix check",
    "ends": "Ends with - string suffix check",
    "matches": "Regex match - regular expression pattern",
    "validate": "Custom validation - Python expression with 'value' variable",
}


def validate_regex_pattern(pattern: str) -> re.Pattern[str]:
    """Validate that a string is a valid regular expression.

    Use this to pre-validate patterns before passing them to
    Get Text / Get Title with the 'matches' operator.

    Args:
        pattern: Regular expression pattern string.

    Returns:
        Compiled regex pattern.

    Raises:
        ValueError: If the pattern is not a valid regular expression.
    """
    try:
        return re.compile(pattern)
    except re.error as e:
        raise ValueError(f"Invalid regex pattern '{pattern}': {e}") from e


def format_assertion_message(
    keyword_name: str,
    selector: str | None,
    operator: str,
    expected: Any,
    actual: Any,
) -> str:
    """Format a human-readable assertion failure message.

    Args:
        keyword_name: Name of the getter keyword (e.g., 'Get Text').
        selector: Element selector (None for page-level getters).
        operator: Assertion operator used.
        expected: Expected value.
        actual: Actual value retrieved.

    Returns:
        Formatted assertion failure message.
    """
    selector_part = f" on '{selector}'" if selector else ""
    return (
        f"{keyword_name}{selector_part}: "
        f"expected {operator} '{expected}', but got '{actual}'"
    )
