*** Settings ***
Documentation       Step 3: Navigation and Basic Interaction
...
...                 Demonstrates navigating to URLs, clicking elements,
...                 filling forms, and typing text.

Library             Browser
Resource            ../../resources/keywords/browser_setup.resource
Resource            ../../resources/keywords/interaction.resource
Variables           ../../resources/variables/common.py
Variables           ../../resources/variables/selectors.py

Suite Setup         Open Browser With Defaults
Suite Teardown      Close All Test Browsers


*** Test Cases ***
Navigate To URL
    [Documentation]    Use Go To to navigate to a page and verify the URL.
    Go To    ${BASE_URL}
    Get Url    ==    ${BASE_URL}/

Navigate And Check Status Code
    [Documentation]    Go To returns the HTTP status code.
    ${status}=    Go To    ${BASE_URL}
    Should Be Equal As Numbers    ${status}    200

Navigate With Wait Until
    [Documentation]    Specify when navigation is considered complete.
    Go To    ${LOGIN_URL}    wait_until=networkidle

Fill Text Into Form Field
    [Documentation]    Fill Text clears the field and sets the value directly.
    Go To    ${LOGIN_URL}
    Fill Text    ${LOGIN_USERNAME_INPUT}    tomsmith
    Get Text    ${LOGIN_USERNAME_INPUT}    ==    tomsmith

Type Text Character By Character
    [Documentation]    Type Text simulates individual keystrokes.
    Go To    ${LOGIN_URL}
    Type Text    ${LOGIN_USERNAME_INPUT}    tomsmith    delay=50ms
    Get Text    ${LOGIN_USERNAME_INPUT}    ==    tomsmith

Click Element
    [Documentation]    Click an element using a selector.
    Go To    ${LOGIN_URL}
    Fill Text    ${LOGIN_USERNAME_INPUT}    tomsmith
    Fill Text    ${LOGIN_PASSWORD_INPUT}    SuperSecretPassword!
    Click    ${LOGIN_SUBMIT_BUTTON}
    Get Url    contains    secure

Login Using Resource Keywords
    [Documentation]    Use higher-level keywords from resource files.
    Go To    ${LOGIN_URL}
    Login With Credentials    tomsmith    SuperSecretPassword!
    Get Url    contains    secure
