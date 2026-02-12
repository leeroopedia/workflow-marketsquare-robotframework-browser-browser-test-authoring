"""
Form Interaction Helpers

Provides utilities for common form interaction patterns used in
browser test authoring with the Browser library.

The Browser library offers two main text input approaches:
    - Fill Text: Clears the field and sets the value directly (fast, fires input event)
    - Type Text: Types character-by-character (simulates real keystrokes)

This module provides helper functions for building form interaction
data structures used in test suites.
"""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class FormField:
    """Represents a form field for automated interaction.

    Args:
        selector: CSS, XPath, or text selector for the element.
        value: Value to fill or type into the field.
        use_type: If True, use Type Text (character-by-character) instead of Fill Text.
        delay: Delay between keystrokes when using Type Text (e.g., '50ms').
    """

    selector: str
    value: str
    use_type: bool = False
    delay: str = "0ms"


@dataclass
class FormDefinition:
    """Defines a complete form with its fields and submit action.

    Args:
        fields: List of FormField definitions.
        submit_selector: Selector for the submit button.
        name: Human-readable name for the form (used in logging).
    """

    fields: list[FormField]
    submit_selector: str
    name: str = "form"


# Pre-defined form configurations for common test scenarios
LOGIN_FORM = FormDefinition(
    name="Login Form",
    fields=[
        FormField(selector="id=username", value="tomsmith"),
        FormField(selector="id=password", value="SuperSecretPassword!"),
    ],
    submit_selector="css=button[type='submit']",
)


def build_selector(strategy: str, locator: str) -> str:
    """Build a Browser library selector string.

    The Browser library supports multiple selector strategies:
    - css: CSS selectors (default)
    - xpath: XPath expressions
    - text: Text content matching
    - id: Element ID shorthand

    Chained selectors use '>>' to combine strategies:
        'div.dialog >> "Ok"' combines CSS and text selectors

    Args:
        strategy: Selector strategy ('css', 'xpath', 'text', 'id').
        locator: The locator value for the strategy.

    Returns:
        Formatted selector string for the Browser library.

    Examples:
        >>> build_selector('css', 'button.submit')
        'css=button.submit'
        >>> build_selector('id', 'username')
        'id=username'
        >>> build_selector('text', 'Click me')
        'text=Click me'
    """
    valid_strategies = {"css", "xpath", "text", "id"}
    if strategy not in valid_strategies:
        raise ValueError(
            f"Invalid selector strategy: {strategy}. "
            f"Valid strategies: {', '.join(sorted(valid_strategies))}"
        )
    return f"{strategy}={locator}"


def build_chained_selector(*parts: str) -> str:
    """Build a chained selector using the >> combinator.

    Chained selectors allow combining multiple selector strategies
    to precisely target elements within a page hierarchy.

    Args:
        *parts: Individual selector parts to chain together.

    Returns:
        Chained selector string using '>>' syntax.

    Examples:
        >>> build_chained_selector('css=div.modal', 'text=Confirm')
        'css=div.modal >> text=Confirm'
    """
    if not parts:
        raise ValueError("At least one selector part is required")
    return " >> ".join(parts)
