from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.NAME,'username')
    PASSWORD = (By.NAME,'password')
    LOGIN_BTN = (By.CSS_SELECTOR,'button[type="submit"]')

    def load(self,base_url:str):     #intitialise this page
        self.open(base_url)

    def login(self,username:str,password:str):
        self.type(self.USERNAME,username)
        self.type(self.PASSWORD,password)
        self.click(self.LOGIN_BTN)



