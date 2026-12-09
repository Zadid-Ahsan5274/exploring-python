*** Settings ***
Library           SeleniumLibrary

*** Keywords ***
loginToApplication
      Mouse Over    xpath=//a[normalize-space()='My account']
      Click Element    xpath=//a[normalize-space()='Login']
      Input Text    id=input-email   ${email}
      Input Text    id=input-password    ${password}
      Click Button    xpath=//button[@type='submit']
      Sleep    3s

*** Variables ***
${browser}    chrome
${url}    https://ecommerce-playground.lambdatest.io/
${email}    zadid.ahsan1@mailinator.com
${password}    123456


*** Test Cases ***
LoginTest
    [Timeout]    50s
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    loginToApplication
    Close Browser
