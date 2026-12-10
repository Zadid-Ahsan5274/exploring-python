*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${browser}    chrome
${url}    https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php

*** Test Cases ***
Testing Radio Buttons and Check Boxes
    Open Browser    ${url}    ${browser}
    Maximize Browser Window

    Select Radio Button    id=gender    Male
    Sleep    2s
    Select Radio Button    id=gender    Female
    Sleep    2s
    Close Browser

