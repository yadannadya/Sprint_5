import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data
import helpers



class TestRegistration:

    def test_registration_with_valid_name_email_password(self, driver):
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_registration)))
        driver.find_element(*locators.link_registration).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.name_input)))
        driver.find_element(*locators.name_input).send_keys(helpers.random_name())
        driver.find_element(*locators.email_input_reg).send_keys(helpers.random_email())
        driver.find_element(*locators.password_input).send_keys(helpers.random_password())
        driver.find_element(*locators.button_registration).click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.button_login)))
        

    def test_registration_with_zero_name(self, driver):
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_registration)))
        driver.find_element(*locators.link_registration).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.name_input)))
        driver.find_element(*locators.name_input).send_keys('')
        driver.find_element(*locators.email_input_reg).send_keys(helpers.random_email())
        driver.find_element(*locators.password_input).send_keys(helpers.random_password())
        driver.find_element(*locators.button_registration).click()
        assert driver.find_element(*locators.button_registration)
        


    @pytest.mark.parametrize('email', data.invalid_email)
    def test_registration_with_invalid_email(self, driver, email):
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_registration)))
        driver.find_element(*locators.link_registration).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.name_input)))
        driver.find_element(*locators.name_input).send_keys(helpers.random_name())
        driver.find_element(*locators.email_input_reg).send_keys(email)
        driver.find_element(*locators.password_input).send_keys(helpers.random_password())
        driver.find_element(*locators.button_registration).click()
        assert driver.find_element(*locators.button_registration)
        

    @pytest.mark.parametrize('password', data.valid_password)
    def test_registration_with_valid_leght_password(self, driver, password):
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_registration)))
        driver.find_element(*locators.link_registration).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.name_input)))
        driver.find_element(*locators.name_input).send_keys(helpers.random_name())
        driver.find_element(*locators.email_input_reg).send_keys(helpers.random_email())
        driver.find_element(*locators.password_input).send_keys(password)
        driver.find_element(*locators.button_registration).click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.button_login)))
        

    @pytest.mark.parametrize('password', data.invalid_password)
    def test_registration_with_invalid_leght_password(self, driver, password):
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_registration)))
        driver.find_element(*locators.link_registration).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.name_input)))
        driver.find_element(*locators.name_input).click()
        driver.find_element(*locators.name_input).send_keys(helpers.random_name())
        driver.find_element(*locators.email_input_reg).send_keys(helpers.random_email())
        driver.find_element(*locators.password_input).send_keys(password)
        driver.find_element(*locators.button_registration).click()
        assert driver.find_element(*locators.error_password)
        
