*** Settings ***
Documentation       Keywords for browser lifecycle management.
...                 Handles browser, context, and page creation/teardown.

Library             Browser
Variables           ../variables/common.py


*** Keywords ***
Open Browser With Defaults
    [Documentation]    Opens a browser with configured defaults from common variables.
    ...    Creates a new browser, context, and optionally navigates to a URL.
    [Arguments]    ${url}=${EMPTY}
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    ...    viewport={'width': ${VIEWPORT_WIDTH}, 'height': ${VIEWPORT_HEIGHT}}
    ...    acceptDownloads=${TRUE}
    IF    "${url}" != "${EMPTY}"
        New Page    ${url}
    ELSE
        New Page
    END

Open Browser To Login Page
    [Documentation]    Opens browser and navigates directly to the login page.
    Open Browser With Defaults    ${LOGIN_URL}

Open Browser With Custom Viewport
    [Documentation]    Opens browser with a custom viewport size.
    [Arguments]    ${width}    ${height}    ${url}=${EMPTY}
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context    viewport={'width': ${width}, 'height': ${height}}
    IF    "${url}" != "${EMPTY}"
        New Page    ${url}
    END

Open Browser With Authentication
    [Documentation]    Opens browser with HTTP basic authentication credentials.
    [Arguments]    ${username}    ${password}    ${url}=${EMPTY}
    New Browser    browser=${BROWSER}    headless=${HEADLESS}
    New Context
    ...    httpCredentials={'username': '${username}', 'password': '${password}'}
    IF    "${url}" != "${EMPTY}"
        New Page    ${url}
    END

Close Test Browser
    [Documentation]    Closes the current browser instance.
    Close Browser    CURRENT

Close All Test Browsers
    [Documentation]    Closes all open browser instances.
    Close Browser    ALL
