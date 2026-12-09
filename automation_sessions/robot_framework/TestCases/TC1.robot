*** Settings ***
Library           SeleniumLibrary

*** Variables ***

*** Test Cases ***
LoginTest
    Open Browser    https://ecommerce-playground.lambdatest.io/    chrome
    Wait Until Element Contains    xpath=//span[normalize-space()='My Account']    My Account    10s
    Click Link    My Account    xpath=//span[normalize-space()='My Account']
    click Link    Login
    Input Text    id=input-email    zadid.ahsan1@mailinator.com
    Input Text    id=input-password    123456
    Click Button   xpath=//button[normalize-space()='Login']
    Close Browser

*** Keywords ***