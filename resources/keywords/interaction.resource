*** Settings ***
Documentation       Keywords for common page interactions.
...                 Wraps Browser library interaction keywords with domain-specific naming.

Library             Browser
Variables           ../variables/selectors.py


*** Keywords ***
Login With Credentials
    [Documentation]    Logs in using the provided username and password.
    [Arguments]    ${username}    ${password}
    Fill Text    ${LOGIN_USERNAME_INPUT}    ${username}
    Fill Text    ${LOGIN_PASSWORD_INPUT}    ${password}
    Click    ${LOGIN_SUBMIT_BUTTON}

Type Into Field
    [Documentation]    Types text character-by-character into an input field.
    ...    Useful when the application responds to individual keystrokes.
    [Arguments]    ${selector}    ${text}    ${delay}=50ms    ${clear}=${TRUE}
    Type Text    ${selector}    ${text}    delay=${delay}    clear=${clear}

Fill And Verify Field
    [Documentation]    Fills a text field and verifies the value was set correctly.
    [Arguments]    ${selector}    ${text}
    Fill Text    ${selector}    ${text}
    Get Text    ${selector}    ==    ${text}

Clear Input Field
    [Documentation]    Clears an input field by filling with empty string.
    [Arguments]    ${selector}
    Fill Text    ${selector}    ${EMPTY}

Submit Form
    [Documentation]    Submits a form by clicking a submit button or pressing Enter.
    [Arguments]    ${submit_selector}=${EMPTY}
    IF    "${submit_selector}" != "${EMPTY}"
        Click    ${submit_selector}
    ELSE
        Keyboard Key    press    Enter
    END
