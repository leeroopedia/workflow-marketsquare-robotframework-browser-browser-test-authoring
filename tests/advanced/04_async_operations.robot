*** Settings ***
Documentation       Step 5: Handling Asynchronous Operations
...
...                 Demonstrates using Promise To and Wait For patterns
...                 for operations that involve waiting for network responses,
...                 element state changes, or deferred actions.

Library             Browser
Resource            ../../resources/keywords/browser_setup.resource
Variables           ../../resources/variables/common.py
Variables           ../../resources/variables/selectors.py

Suite Setup         Open Browser With Defaults    ${DYNAMIC_LOADING_URL}
Suite Teardown      Close All Test Browsers


*** Test Cases ***
Wait For Element To Appear
    [Documentation]    Wait for a dynamically loaded element to become visible.
    Click    ${DYNAMIC_START_BUTTON}
    Wait For Elements State    ${DYNAMIC_FINISH_TEXT}    visible    timeout=10s
    Get Text    ${DYNAMIC_FINISH_TEXT}    ==    Hello World!

Promise To Pattern For Click
    [Documentation]    Use Promise To to start an async wait before triggering an action.
    ...    This pattern is essential when the response arrives before Wait For is called.
    Go To    ${DYNAMIC_LOADING_URL}
    ${promise}=    Promise To    Wait For Elements State    ${DYNAMIC_FINISH_TEXT}    visible    10s
    Click    ${DYNAMIC_START_BUTTON}
    Wait For    ${promise}
    Get Text    ${DYNAMIC_FINISH_TEXT}    ==    Hello World!

Wait For Elements State Hidden
    [Documentation]    Wait for a loading indicator to disappear.
    Go To    ${DYNAMIC_LOADING_URL}
    Click    ${DYNAMIC_START_BUTTON}
    Wait For Elements State    ${DYNAMIC_LOADING_INDICATOR}    hidden    timeout=10s

Wait For Condition With Custom Timeout
    [Documentation]    Override the default timeout for a specific wait operation.
    Go To    ${DYNAMIC_LOADING_URL}
    Click    ${DYNAMIC_START_BUTTON}
    Wait For Elements State    ${DYNAMIC_FINISH_TEXT}    visible    timeout=15s
