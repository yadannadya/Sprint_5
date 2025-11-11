import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import locators
import data
import helpers


class TestTransition:
    
    def test_transition_account_on_click(self, driver):
        
        driver.find_element(*locators.button_login_in_acc).click()
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
        driver.find_element(*locators.button_account).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_logout)))
        
        
    def test_transition_constructor_on_click(self, driver):
        
        
        driver.find_element(*locators.button_login_in_acc).click()
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        driver.find_element(*locators.button_account).click()
        driver.find_element(*locators.link_constructor).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))

        

    def test_transition_logo_on_click(self, driver):
        
        
        driver.find_element(*locators.button_login_in_acc).click()
        driver.find_element(*locators.email_input).send_keys(data.email_for_login)
        driver.find_element(*locators.password_input).send_keys(data.password_for_login)
        driver.find_element(*locators.button_login).click()
        driver.find_element(*locators.button_account).click()
        driver.find_element(*locators.link_logo).click()
        assert WebDriverWait(driver, 10).until(EC.element_to_be_clickable((locators.button_check)))
       

    def test_transition_in_consrtuctor_on_sauce(self, driver):
        
        
        driver.find_element(*locators.button_sauce).click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.h2_sauce)))

        

    def test_transition_in_consrtuctor_on_filling(self, driver):
        
        
        driver.find_element(*locators.button_filling).click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.h2_filling)))

        

    def test_transition_in_consrtuctor_on_bread(self, driver):
        
        
        driver.find_element(*locators.button_sauce).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.h2_sauce)))
        driver.find_element(*locators.button_bread).click()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located((locators.button_bread)))

        
