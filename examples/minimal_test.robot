*** Settings ***
Documentation       Minimal browser test example.
...                 This is the simplest possible browser test using the Browser library.

Library             Browser


*** Test Cases ***
Open Page And Verify Title
    [Documentation]    Navigate to a web page and verify its title.
    New Page    https://the-internet.herokuapp.com
    Get Title    contains    Internet
    [Teardown]    Close Browser    ALL
