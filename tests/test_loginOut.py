import time
import pytest
from conftestTEST import base_url, credentials   #landing_page
from pages.login_page import LoginPage
from pages.logout_page import LogoutPage
@pytest.mark.smoke

class TestOne:
    def test_login1(self,driver):
        print("From Class TestA test_login")
        return driver

    def test_login2(self, driver, base_url, credentials):
        login = LoginPage(driver)   # pass driver
        login.load(base_url)
        driver.implicitly_wait(5)
        #time.sleep(2)
        login.login(credentials["username"], credentials["password"])
        return driver
       # return HomePage(self.driver)

    def test_logout(self,driver,landing_page):
         logout = LogoutPage(landing_page)
         logout = LogoutPage(driver)
         logout.logout_app()
         time.sleep(5)
      #  Fail trigger by assertion for screen image
     #   assert "IncorrectURL" in driver.current_url, "Login Failed"

