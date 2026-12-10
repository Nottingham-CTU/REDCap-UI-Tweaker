# Generated from Selenium IDE
# Test name: t09 - Alternate status icons
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_09_Alternate_status_icons:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_09_Alternate_status_icons(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"alternate-status-icons\"]")))
    self.vars["revert"] = self.driver.execute_script("return $('[name=\"alternate-status-icons\"]').prop('checked') == false")
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"alternate-status-icons\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/record_status_dashboard.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".uit-rsi .fas.fa-file.incom")))
    self.driver.execute_script("//SETDESC:Assert status icons replaced")
    self.driver.find_element(By.ID, "rsd_legend").send_keys("SAVESCREENSHOT")
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "img[src*=\"ExternalModules\"][src*=\"prefix=redcap_ui_tweaker\"][src*=\"page=status_icon\"][src*=\"icon=red\"]")) > 0
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "img[src*=\"ExternalModules\"][src*=\"prefix=redcap_ui_tweaker\"][src*=\"page=status_icon\"][src*=\"icon=gray\"]")) > 0
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "img[src*=\"ExternalModules\"][src*=\"prefix=redcap_ui_tweaker\"][src*=\"page=status_icon\"][src*=\"icon=yellow\"]")) > 0
    if self.driver.execute_script("return (arguments[0])", self.vars["revert"]):
      self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
      self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
      WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
      self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
      WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"alternate-status-icons\"]")))
      None if not (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"alternate-status-icons\"]")).is_selected() else element.click()
      self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
