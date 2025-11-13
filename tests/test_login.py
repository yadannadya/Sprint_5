import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data
import helpers


class TestLogin:

    def test_login_registration_on_click(self, driver):
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_registration)))
        driver.find_element(*locators.link_registration).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.link_login)))
        driver.find_element(*locators.link_login).click()
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.button_login)))
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
        

    def test_login_on_button_main_page(self, driver):
        
        
        driver.find_element(*locators.button_login_in_acc).click()
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
        

    def test_login_account_on_click(self, driver):
        
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.button_login)))
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
        


    def test_login_recover_password_on_click(self, driver):
        
        
        driver.find_element(*locators.button_account).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.recover_password)))
        driver.find_element(*locators.recover_password).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(((locators.link_login))))
        driver.find_element(*locators.link_login).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.button_login)))
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
        
