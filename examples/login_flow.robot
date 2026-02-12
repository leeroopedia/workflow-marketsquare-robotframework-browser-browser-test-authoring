*** Settings ***
Documentation       Example: Complete login test flow.
...                 Demonstrates the full workflow from browser setup through
...                 interaction, assertion, and cleanup.

Library             Browser


*** Variables ***
${LOGIN_URL}        https://the-internet.herokuapp.com/login
${USERNAME}         tomsmith
${PASSWORD}         SuperSecretPassword!


*** Test Cases ***
Successful Login
    [Documentation]    Test a successful login flow end-to-end.

    # Step 2: Browser lifecycle
    New Browser    chromium    headless=${TRUE}
    New Context    viewport={'width': 1280, 'height': 720}
    New Page    ${LOGIN_URL}

    # Step 3: Navigate and interact
    Fill Text    id=username    ${USERNAME}
    Fill Text    id=password    ${PASSWORD}
    Click    css=button[type='submit']

    # Step 4: Assert page state
    Get Url    contains    secure
    Get Text    css=.flash.success    contains    You logged into a secure area

    # Step 6: Cleanup
    [Teardown]    Close Browser    ALL

Failed Login Shows Error
    [Documentation]    Test that invalid credentials show an error message.

    New Page    ${LOGIN_URL}

    Fill Text    id=username    invaliduser
    Fill Text    id=password    wrongpassword
    Click    css=button[type='submit']

    Get Text    css=.flash.error    contains    Your username is invalid

    [Teardown]    Close Browser    ALL
