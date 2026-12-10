# Generated from Selenium IDE
# Test name: t06 - Default missing data codes
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_06_Default_missing_data_codes:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_06_Default_missing_data_codes(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker MDC Test')]")) == 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"missing-data-codes\"]")))
    self.driver.execute_script("sessionStorage.setItem('test-savedsetting',$('[name=\"missing-data-codes\"]').val())")
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"missing-data-codes\"]").send_keys("ND, Not done")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "New Project").click()
    self.driver.find_element(By.ID, "app_title").send_keys("REDCap UI Tweaker MDC Test")
    self.driver.find_element(By.ID, "purpose").find_element(By.XPATH, "(descendant::option)[. = 'Practice / Just for fun']").click()
    self.driver.find_element(By.CSS_SELECTOR, ".btn-primaryrc").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker MDC Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "button[onclick*=\"displayCustomizeProjPopup\"]").click()
    self.driver.execute_script("//SETDESC:Assert Missing Data Codes entered")
    self.driver.find_element(By.ID, "missing_data_codes").send_keys("SAVESCREENSHOT")
    assert self.driver.find_element(By.ID, "missing_data_codes").get_attribute("value") == "ND, Not done"
    self.driver.find_element(By.CSS_SELECTOR, ".ui-dialog-titlebar-close").click()
    self.driver.find_element(By.LINK_TEXT, "Other Functionality").click()
    self.driver.find_element(By.CSS_SELECTOR, ".btn-danger").click()
    self.driver.find_element(By.ID, "delete_project_confirm").send_keys("DELETE")
    self.driver.find_element(By.CSS_SELECTOR, ".ui-dialog-buttonset > .ui-button:nth-child(2)").click()
    self.driver.find_element(By.XPATH, "//button[contains(.,'Yes, delete the project') or contains(.,'CONFIRM DELETION')]").click()
    self.driver.find_element(By.XPATH, "//div[contains(.,'successfully deleted')]/button[contains(.,'Close')]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"missing-data-codes\"]")))
    if self.driver.execute_script("return ($('[name=\"missing-data-codes\"]').val() != sessionStorage.getItem('test-savedsetting'))"):
      self.driver.execute_script("$('[name=\"missing-data-codes\"]').val(sessionStorage.getItem('test-savedsetting'))")
      self.driver.execute_script("//SETDESC:Reset Default Missing Data Codes")
      self.driver.find_element(By.NAME, "missing-data-codes").send_keys("SAVESCREENSHOT")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
