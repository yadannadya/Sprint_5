import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data
import helpers


class TestLogout:      

 
    def test_logout_on_button_exit(self, driver):
        
        
        driver.find_element(*locators.button_login_in_acc).click()
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_logout)))
        driver.find_element(*locators.button_logout).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_login)))
        