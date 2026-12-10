*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}    https://www.tutorialspoint.com/selenium/practice/select-menu.php
${browser}    edge

*** Test Cases ***
Handling Dropdowns and Lists
    Open Browser    ${url}    ${browser}
    Maximize Browser Window

    # Select single option
    Select From List By Index  id=inputGroupSelect03  2
    Sleep    1s
    Select From List By Value    id=inputGroupSelect03    3
    Sleep    1s
    Select From List By Label    id=inputGroupSelect03    Proof.
    Sleep    1s

    # Select multiple options from the dropdown
    Select From List By Label    id=demo-multiple-select-input    Books
    Select From List By Label    id=demo-multiple-select-input    Movies, Music & Games
    Select From List By Label    id=demo-multiple-select-input    Electronics & Computers
    Sleep    2s

    Close Browser