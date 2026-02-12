*** Settings ***
Documentation       Example: Async operations with Promise To / Wait For.
...                 Demonstrates handling dynamic content that loads asynchronously.

Library             Browser


*** Variables ***
${DYNAMIC_URL}      https://the-internet.herokuapp.com/dynamic_loading/1


*** Test Cases ***
Wait For Dynamically Loaded Content
    [Documentation]    Click a button that triggers async loading,
    ...    then wait for the result to appear.

    New Page    ${DYNAMIC_URL}

    # Step 5: Use Promise To pattern
    # Start the wait BEFORE clicking (prevents race condition)
    ${promise}=    Promise To    Wait For Elements State    css=#finish h4    visible    15s
    Click    css=#start button
    Wait For    ${promise}

    # Step 4: Assert the loaded content
    Get Text    css=#finish h4    ==    Hello World!

    [Teardown]    Close Browser    ALL

Wait For Loading Indicator To Disappear
    [Documentation]    Wait for a loading spinner to disappear before asserting content.

    New Page    ${DYNAMIC_URL}

    Click    css=#start button

    # Wait for loading indicator to become hidden
    Wait For Elements State    css=#loading    hidden    timeout=15s

    # Now the content should be visible
    Get Text    css=#finish h4    ==    Hello World!

    [Teardown]    Close Browser    ALL
