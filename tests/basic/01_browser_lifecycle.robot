*** Settings ***
Documentation       Step 2: Browser, Context, and Page Lifecycle Management
...
...                 Demonstrates how to create and manage browser instances,
...                 browser contexts (isolated sessions), and pages.

Library             Browser
Variables           ../../resources/variables/common.py


*** Test Cases ***
Open Browser And Navigate To Page
    [Documentation]    Basic flow: open browser, create context, open page.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}
    Get Title    contains    Internet

Auto-Create Browser Chain
    [Documentation]    New Page auto-creates browser and context if not open.
    ...    The library manages a stack of browsers > contexts > pages.
    New Page    ${BASE_URL}
    Get Url    ==    ${BASE_URL}/

Multiple Browsers Simultaneously
    [Documentation]    Multiple browser instances can run at the same time.
    New Browser    browser=chromium    headless=${HEADLESS}
    New Page    ${BASE_URL}
    ${chromium_title}=    Get Title

    New Browser    browser=firefox    headless=${HEADLESS}
    New Page    ${BASE_URL}
    ${firefox_title}=    Get Title

    Should Be Equal    ${chromium_title}    ${firefox_title}

    [Teardown]    Close Browser    ALL

Isolated Browser Contexts
    [Documentation]    Each context provides an isolated session with separate cookies.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}

    # First context - navigate to login
    New Context
    New Page    ${LOGIN_URL}
    Get Url    contains    login

    # Second context - independent session
    New Context
    New Page    ${BASE_URL}
    Get Url    ==    ${BASE_URL}/

    [Teardown]    Close Browser    CURRENT

Custom Viewport Configuration
    [Documentation]    Create a context with custom viewport dimensions.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context    viewport={'width': 375, 'height': 812}
    New Page    ${BASE_URL}
    ${viewport}=    Get Viewport Size
    Should Be Equal As Numbers    ${viewport}[width]    375
    Should Be Equal As Numbers    ${viewport}[height]    812

    [Teardown]    Close Browser    CURRENT

Close Browser Cleanup
    [Documentation]    Closing a browser also closes all its contexts and pages.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}
    Close Browser    CURRENT
