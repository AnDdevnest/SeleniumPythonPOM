from datetime import datetime
import os

import pytest_html
from dotenv import load_dotenv
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path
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
#for Screen image
##===========================================================
# Hook to take a screenshot and embed it in the HTML report
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    now = datetime.now()
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])
    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            file_name = report.nodeid.replace("::", "_") + ".png"
            # file_name = "screenshot" + now.strftime("%S%H%d%m%Y") + ".png"
            # _capture_screenshot(file_name)
            if file_name:
                html = screenimage_pic
                extra.append(pytest_html.extras.html(html))
                # html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                #        'onclick="window.open(this.src)" align="right"/></div>' % file_name
                # extra.append(pytest_html.extras.html(html))
        report.extra = extra


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    now = datetime.now()
    report_dir = Path('Reports', now.strftime("%S%H%d%m%Y"))
    report_dir.mkdir(parents=True, exist_ok=True)
    pytest_html = report_dir / f"report_{now.strftime('%H%M%S')}.html"
    config.option.htmlpath = pytest_html
    config.option.self_contained_html = True


def _capture_screenshot(name):
    driver.get_screenshot_as_file(name)


def pytest_html_report_title(report):
    report.title = "Automation Report"
