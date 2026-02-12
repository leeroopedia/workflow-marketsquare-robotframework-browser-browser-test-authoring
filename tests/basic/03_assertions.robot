*** Settings ***
Documentation       Step 4: Asserting Page State
...
...                 Demonstrates using getter keywords with inline assertions,
...                 assertion operators, and automatic retry polling.

Library             Browser
Resource            ../../resources/keywords/browser_setup.resource
Resource            ../../resources/keywords/assertions.resource
Variables           ../../resources/variables/common.py
Variables           ../../resources/variables/selectors.py

Suite Setup         Open Browser With Defaults    ${LOGIN_URL}
Suite Teardown      Close All Test Browsers


*** Test Cases ***
Get Text With Equality Assertion
    [Documentation]    Assert exact text match using the == operator.
    Fill Text    ${LOGIN_USERNAME_INPUT}    testuser
    Get Text    ${LOGIN_USERNAME_INPUT}    ==    testuser

Get Title Assertion
    [Documentation]    Assert the page title matches expected value.
    Get Title    contains    Internet

Get URL Assertion
    [Documentation]    Assert the current URL.
    Get Url    contains    login

Text Contains Assertion
    [Documentation]    Use 'contains' operator for partial text matching.
    Get Title    contains    Internet

Text Matches Regex Assertion
    [Documentation]    Use 'matches' operator with regular expressions.
    Get Title    matches    .*Internet.*

Not Equal Assertion
    [Documentation]    Assert a value does NOT equal something.
    Fill Text    ${LOGIN_USERNAME_INPUT}    admin
    Get Text    ${LOGIN_USERNAME_INPUT}    !=    root

Using Resource Assertion Keywords
    [Documentation]    Use higher-level assertion keywords from resource files.
    Page Title Should Contain    Internet
    Page URL Should Contain    login
    Element Should Be Visible    ${LOGIN_SUBMIT_BUTTON}

Wait For Element State
    [Documentation]    Explicitly wait for an element to reach a desired state.
    Wait For Elements State    ${LOGIN_SUBMIT_BUTTON}    visible    timeout=5s
    Wait For Elements State    ${LOGIN_USERNAME_INPUT}    enabled    timeout=5s

Element Count Assertion
    [Documentation]    Assert how many elements match a selector.
    Get Element Count    css=input    >=    2
