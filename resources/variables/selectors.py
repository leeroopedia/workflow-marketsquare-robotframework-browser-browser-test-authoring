"""
Selector definitions for UI elements.

Centralizes element selectors to avoid duplication and simplify maintenance.
Uses the Browser library's chained selector syntax with '>>' for combining strategies.

Import in Robot Framework with:
    Variables    ../resources/variables/selectors.py
"""

# Login page selectors
LOGIN_USERNAME_INPUT: str = "id=username"
LOGIN_PASSWORD_INPUT: str = "id=password"
LOGIN_SUBMIT_BUTTON: str = "css=button[type='submit']"
LOGIN_SUCCESS_MESSAGE: str = "css=.flash.success"
LOGIN_ERROR_MESSAGE: str = "css=.flash.error"

# Form page selectors
NUMBER_INPUT: str = "css=input[type='number']"

# Dropdown page selectors
DROPDOWN_SELECT: str = "id=dropdown"

# Checkboxes page selectors
CHECKBOX_1: str = "css=#checkboxes input >> nth=0"
CHECKBOX_2: str = "css=#checkboxes input >> nth=1"

# Dynamic loading page selectors
DYNAMIC_START_BUTTON: str = "css=#start button"
DYNAMIC_LOADING_INDICATOR: str = "css=#loading"
DYNAMIC_FINISH_TEXT: str = "css=#finish h4"
