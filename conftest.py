from datetime import datetime
import os
from dotenv import load_dotenv
import pytest
from lxml import html
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
#from pytest_metadata.plugin import metadata_obj
import xml.etree.ElementTree as ET
#from py.xml import html

import screeniamge_util
from screeniamge_util import screenimage_pic

load_dotenv()
#@ is used to say that this is test fixture
@pytest.fixture()
def driver():
    chrome_options = Options()  #disable password manager
    chrome_options.add_experimental_option("prefs",{
        "credential_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })   #disable password manager
#options added
    driver = webdriver.Chrome(options=chrome_options)  #to start up chrome
    driver.maximize_window()
    yield driver    #yield the driver for browser teardown
    driver.quit()

    #pip install python-dotenv was installed to store variables and values
@pytest.fixture()
def base_url():
    return os.getenv("BASE_URL")

@pytest.fixture()
def credentials():
    return {
        "username": os.getenv("APP_USERNAME"),
        "password": os.getenv("APP_PASSWORD")
    }
##===========================================================
# #for Screen image
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item):
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when == "call" and report.failed:
#         driver =item.funcargs.get("driver")
#         if driver:
#             screenimage_pic(driver,f"FAILED_{item.name}")
##===========================================================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    pytest_html = item.config.pluginmanager.getplugin('html')

    # Check if the test failed during the 'call' phase
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Initialize report.extras if it doesn't exist
            report.extras = getattr(report, "extras", [])

            # Embed image as Base64 for a self-contained report
            screenshot = driver.get_screenshot_as_base64()
            file_name =screenshot

            report.extras.append(extras.png(screenshot, name="Failure Screenshot"))
            extra = getattr(report, 'extra', [])
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))
