import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import curl
import locators
import data


@pytest.fixture
def driver():
    chrome_options = webdriver.ChromeOptions() 
    chrome_options.add_argument('--headless')
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(curl.main_url)
    yield driver
    driver.quit()

