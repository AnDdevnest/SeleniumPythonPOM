import time

from selenium import webdriver

from conftestOrig import base_url, credentials
from pages.login_page import LoginPage

#def test_login(driver):
    #login=LoginPage(driver)
    #login.load()
    #Login.login(username:"Admin",password="admin123")
    #login.login("Admin", "admin123")
#New
def test_login(driver,base_url, credentials):
    login=LoginPage(driver)
    login.load(base_url)
    time.sleep(5)
    login.login(credentials["username"],credentials["password"])
    time.sleep(5)

    #Fail trigger by assertion for screen image
    assert "IncorrectURL" in driver.current_url,"Login Failed"
    #pytest tests/test_login.py -v
