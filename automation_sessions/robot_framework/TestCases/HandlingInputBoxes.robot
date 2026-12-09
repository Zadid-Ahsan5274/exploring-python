*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${browser}    chrome
${url}    https://ecommerce-playground.lambdatest.io/


*** Test Cases ***
TestingInputBox
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Title Should Be    Your Store
    Mouse Over    xpath=//a[normalize-space()='My account']
    Click Element    xpath=//a[normalize-space()='Login']
    ${"email_text"}    Set Variable    id=input-email
    
    # Element Should Be Visible    ${"email_text"}
    # Element Should Be Enabled    ${"email_text"}

    Element Should Not Be Visible    ${"email_text"}
    
    Input Text    ${"email_text"}    zadid.ahsan1@mailinator.com
    Sleep    5s
    Clear Element Text    ${"email_text"}
    Sleep    5s
    Close Browser

*** Keywords ***
