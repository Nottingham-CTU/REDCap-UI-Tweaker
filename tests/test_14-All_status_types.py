# Generated from Selenium IDE
# Test name: t14 - All status types
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_14_All_status_types:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_14_All_status_types(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.NAME, "all-status-types")))
    self.vars["revert"] = self.driver.execute_script("return $('[name=\"all-status-types\"]').prop('checked') == false")
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"all-status-types\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"record_status_dashboard.php\"]").click()
    self.driver.find_element(By.LINK_TEXT, "All status types").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"record_home.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"record_status_dashboard.php\"]").click()
    time.sleep(2)
    self.driver.execute_script("//SETDESC:Assert \"All status types\" selected")
    self.driver.find_element(By.CSS_SELECTOR, ".statuslink_selected").send_keys("SAVESCREENSHOT")
    self.driver.execute_script("if ($('.statuslink_selected').text() == 'All status types') document.body.setAttribute('data-allstatustypes',1)")
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "body[data-allstatustypes]")) > 0
    if self.driver.execute_script("return (arguments[0])", self.vars["revert"]):
      self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
      self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
      WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
      self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
      WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.NAME, "all-status-types")))
      None if not (element := self.driver.find_element(By.NAME, "all-status-types")).is_selected() else element.click()
      self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
