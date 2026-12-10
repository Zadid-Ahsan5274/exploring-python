*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${browser}    chrome
${url}    https://practice-automation.com/form-fields/

*** Test Cases ***
Testing Radio Buttons and Check Boxes
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Sleep    3s

    # Selecting Radio Buttons
    Select Radio Button  fav_color  Yellow
    Sleep    2s
    Select Radio Button    fav_color    Blue
    Sleep    2s
    Select Radio Button  fav_color  Red
    Sleep    2s
    Select Radio Button    fav_color    Green
    Sleep    2s
    Select Radio Button  fav_color  \#FFC0CB
    Sleep    2s

    # Selecting Check Boxes
    Select Checkbox    Water
    Sleep    1s
    Select Checkbox    Milk
    Sleep    1s
    Select Checkbox    Coffee
    Sleep    1s
    Select Checkbox    Wine
    Sleep    1s
    Select Checkbox    Ctrl-Alt-Delight
    Sleep    1s

    # Unselecting Check Boxes
    Unselect Checkbox    Water
    Sleep    1s
    Unselect Checkbox    Milk
    Sleep    1s
    Unselect Checkbox    Coffee
    Sleep    1s
    Unselect Checkbox    Wine
    Sleep    1s
    Unselect Checkbox    Ctrl-Alt-Delight
    Sleep    1s

    Close Browser

