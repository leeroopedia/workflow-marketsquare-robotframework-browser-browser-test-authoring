*** Settings ***
Documentation       Keywords for common page state assertions.
...                 Wraps Browser library getter/assertion keywords with descriptive names.

Library             Browser


*** Keywords ***
Page Title Should Be
    [Documentation]    Asserts the page title matches the expected value.
    [Arguments]    ${expected_title}
    Get Title    ==    ${expected_title}

Page Title Should Contain
    [Documentation]    Asserts the page title contains the expected substring.
    [Arguments]    ${expected_substring}
    Get Title    contains    ${expected_substring}

Page URL Should Be
    [Documentation]    Asserts the current page URL matches exactly.
    [Arguments]    ${expected_url}
    Get Url    ==    ${expected_url}

Page URL Should Contain
    [Documentation]    Asserts the current page URL contains the expected substring.
    [Arguments]    ${expected_substring}
    Get Url    contains    ${expected_substring}

Element Text Should Be
    [Documentation]    Asserts an element's text content matches the expected value.
    [Arguments]    ${selector}    ${expected_text}
    Get Text    ${selector}    ==    ${expected_text}

Element Text Should Contain
    [Documentation]    Asserts an element's text content contains the expected substring.
    [Arguments]    ${selector}    ${expected_substring}
    Get Text    ${selector}    contains    ${expected_substring}

Element Should Be Visible
    [Documentation]    Waits for an element to become visible.
    [Arguments]    ${selector}    ${timeout}=${NONE}
    Wait For Elements State    ${selector}    visible    timeout=${timeout}

Element Should Be Hidden
    [Documentation]    Waits for an element to become hidden.
    [Arguments]    ${selector}    ${timeout}=${NONE}
    Wait For Elements State    ${selector}    hidden    timeout=${timeout}

Element Should Have Attribute
    [Documentation]    Asserts that an element has a specific attribute value.
    [Arguments]    ${selector}    ${attribute}    ${expected_value}
    Get Attribute    ${selector}    ${attribute}    ==    ${expected_value}

Element Count Should Be
    [Documentation]    Asserts the number of elements matching a selector.
    [Arguments]    ${selector}    ${expected_count}
    Get Element Count    ${selector}    ==    ${expected_count}
