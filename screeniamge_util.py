import base64
import os
from datetime import datetime

def screenimage_pic (driver,name="screenimage"):
    folder = "screenimages"
    if not os.path.exists(folder):
        os.mkdir(folder)

    timestamp=datetime.now().strftime("%Y%m%d__%H_%M_%S")
  #  filepath = f"{folder}/{name}_{timestamp}.jpg"
    filepath = f"{folder}/{name}_{timestamp}.jpg"
    driver.save_screenshot(filepath)
    print("Screen image saved to:",filepath)


######################################
def get_base64_screenshot(driver):
    """Returns base64 string for direct embedding in HTML reports"""
    return driver.get_screenshot_as_base64()

