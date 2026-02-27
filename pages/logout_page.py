from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LogoutPage(BasePage):
    logout_btn_drop = (By.CSS_SELECTOR, '.oxd-icon.bi-caret-down-fill.oxd-userdropdown-icon')
    logout_btn = (By.CSS_SELECTOR, 'li > ul > li:nth-child(4) > a')

    def load(self, driver: str):  # intitialise this page
        self.open(driver)


    def logout_app(self):
        self.click(self.logout_btn_drop)
        self.click(self.logout_btn)