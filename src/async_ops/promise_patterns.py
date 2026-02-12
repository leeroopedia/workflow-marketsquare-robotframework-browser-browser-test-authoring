"""
Promise and Async Operation Patterns

Documents the Browser library's approach to handling asynchronous operations
in test automation.

The Browser library provides two key mechanisms for async operations:

1. Promise To / Wait For Pattern:
   - Promise To wraps any Browser keyword for async (background) execution
   - Returns a Python Future object
   - Wait For blocks until the Future resolves
   - Essential for operations where timing matters (e.g., capturing network
     responses triggered by a click)

2. Wait For Elements State:
   - Polls an element until it reaches a desired state
   - States: visible, hidden, attached, detached, enabled, disabled, etc.
   - Useful for waiting on dynamic content loading

Common Promise Pattern:
    # Start waiting BEFORE the action that triggers the event
    ${promise}=    Promise To    Wait For Response    /api/data
    Click    css=button#load-data
    ${response}=    Wait For    ${promise}

This pattern prevents race conditions where the response arrives
before the wait is set up.
"""

import logging
from dataclasses import dataclass
from enum import Enum

logger = logging.getLogger(__name__)


class ElementState(Enum):
    """Element states supported by Wait For Elements State.

    These map directly to the Browser library's ElementState enum.
    """

    VISIBLE = "visible"
    HIDDEN = "hidden"
    ATTACHED = "attached"
    DETACHED = "detached"
    ENABLED = "enabled"
    DISABLED = "disabled"
    EDITABLE = "editable"
    READONLY = "readonly"
    FOCUSED = "focused"
    CHECKED = "checked"
    UNCHECKED = "unchecked"
    SELECTED = "selected"
    DESELECTED = "deselected"
    STABLE = "stable"


@dataclass
class AsyncWaitConfig:
    """Configuration for an async wait operation.

    Args:
        keyword: The Browser keyword to execute asynchronously.
        args: Positional arguments for the keyword.
        timeout: Maximum time to wait (e.g., '10s', '30s').
    """

    keyword: str
    args: tuple[str, ...] = ()
    timeout: str = "10s"

    def to_robot_keywords(self) -> list[str]:
        """Generate Robot Framework keyword calls for this async pattern.

        Returns:
            List of Robot Framework keyword call strings demonstrating the pattern.
        """
        args_str = "    ".join(self.args) if self.args else ""
        return [
            f"${{promise}}=    Promise To    {self.keyword}    {args_str}".strip(),
            "# ... trigger action here ...",
            "${result}=    Wait For    ${promise}",
        ]


# Common async patterns
WAIT_FOR_RESPONSE_PATTERN = AsyncWaitConfig(
    keyword="Wait For Response",
    args=("/api/*",),
    timeout="10s",
)

WAIT_FOR_NAVIGATION_PATTERN = AsyncWaitConfig(
    keyword="Wait For Navigation",
    args=("**/success",),
    timeout="10s",
)
