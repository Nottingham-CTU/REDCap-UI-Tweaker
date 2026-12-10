# Generated from Selenium IDE
# Test name: t22 - Reason for change
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_22_Reason_for_change:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_22_Reason_for_change(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"ExternalModules/manager/project.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "[data-module=\"redcap_ui_tweaker\"] .external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.NAME, "require-change-reason-complete")))
    None if (element := self.driver.find_element(By.NAME, "require-change-reason-complete")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/record_status_dashboard.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "button.btn-rcgreen[onclick*=\"DataEntry/record_home.php\"]").click()
    self.driver.execute_script("sessionStorage.setItem('test-inputform',window.location.href.replace('&auto=1',''))")
    self.driver.execute_script("$('#south').remove()")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[id^=\"submit-btn-save\"]")))
    self.driver.find_element(By.CSS_SELECTOR, "[id^=\"submit-btn-save\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "south")))
    self.driver.execute_script("$('#south').remove()")
    self.driver.execute_script("//SAVEDESC:Return to data entry form")
    self.driver.execute_script("window.location.href=sessionStorage.getItem('test-inputform')")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "south")))
    self.driver.find_element(By.NAME, "first_name").send_keys("A")
    self.driver.find_element(By.NAME, "demographics_complete").find_element(By.CSS_SELECTOR, "*[value='2']").click()
    self.driver.execute_script("$('#south').remove()")
    self.driver.find_element(By.CSS_SELECTOR, "[id^=\"submit-btn-save\"]").click()
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "[aria-describedby=\"change_reason_popup\"]")) == 0
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "south")))
    self.driver.execute_script("$('#south').remove()")
    self.driver.execute_script("//SAVEDESC:Return to data entry form")
    self.driver.execute_script("window.location.href=sessionStorage.getItem('test-inputform')")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "south")))
    self.driver.find_element(By.NAME, "first_name").send_keys("B")
    time.sleep(0.5)
    self.driver.find_element(By.CSS_SELECTOR, "[id^=\"submit-btn-save\"]").click()
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "[aria-describedby=\"change_reason_popup\"]")) > 0
    time.sleep(2)
