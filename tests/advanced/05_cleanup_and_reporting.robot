*** Settings ***
Documentation       Step 6: Cleanup and Reporting
...
...                 Demonstrates browser cleanup, run-on-failure handling,
...                 and test reporting configuration.

Library             Browser
Variables           ../../resources/variables/common.py


*** Test Cases ***
Auto Cleanup After Test
    [Documentation]    Browser resources are automatically managed.
    ...    At the default auto_closing_level (TEST), contexts and pages
    ...    created during a test are cleaned up after the test completes.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}
    Get Title    contains    Internet
    # Resources cleaned up automatically after this test

Register Custom Failure Handler
    [Documentation]    Configure a custom keyword to run when a test fails.
    ...    By default, the Browser library runs 'Take Screenshot' on failure.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}

    # Register custom failure handler
    ${previous}=    Register Keyword To Run On Failure    Take Screenshot    custom-failure-{index}    fullPage=True
    Log    Previous failure handler: ${previous}

    # Restore original handler
    Register Keyword To Run On Failure    ${previous}[name]

    [Teardown]    Close Browser    CURRENT

Disable Run On Failure
    [Documentation]    Temporarily disable automatic failure screenshots.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}

    # Disable failure handler
    ${previous}=    Register Keyword To Run On Failure    ${NONE}

    # ... perform operations where screenshots are not needed ...

    # Re-enable failure handler
    Register Keyword To Run On Failure    ${previous}[name]

    [Teardown]    Close Browser    CURRENT

Close Specific Browser
    [Documentation]    Close a specific browser by selection type.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    New Page    ${BASE_URL}

    # CURRENT closes the active browser
    Close Browser    CURRENT

Close All Browsers
    [Documentation]    Close all open browsers.
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Page    ${BASE_URL}

    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Page    ${BASE_URL}

    # ALL closes every open browser
    Close Browser    ALL
