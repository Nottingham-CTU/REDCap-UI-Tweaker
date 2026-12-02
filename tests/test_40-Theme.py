# Generated from Selenium IDE
# Test name: t40 - Theme
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_40_Theme:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_40_Theme(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"theme-banner\"]")))
    self.driver.execute_script("sessionStorage.setItem('test-savedsetting',JSON.stringify([$('[name=\"theme-banner\"]').prop('checked'),$('[name=\"theme-banner-text\"]').val(),$('[name=\"theme-edge\"]').prop('checked'),$('[name=\"theme-icon\"]').prop('checked'),$('[name=\"theme-hue\"]:checked').val()]))")
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-banner\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-banner-text\"]").send_keys("Hello!")
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-hue\"][value=\"blue\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    assert len(self.driver.find_elements(By.XPATH, "//div[contains(@style,'--page-top')][contains(@style,'1000000')][contains(@style,'background-color: rgb(0, 100, 255)')][contains(@style,' color: rgb(255, 255, 255)')][contains(text(),'Hello!')]")) > 0
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"theme-banner\"]")))
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-banner-text\"]").send_keys("World!")
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-hue\"][value=\"white\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    assert len(self.driver.find_elements(By.XPATH, "//div[contains(@style,'--page-top')][contains(@style,'1000000')][contains(@style,'background-color: rgb(255, 255, 255)')][contains(@style,' color: rgb(0, 0, 0)')][contains(text(),'World!')]")) > 0
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"theme-banner\"]")))
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-hue\"][value=\"blue\"]")).is_selected() else element.click()
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-edge\"]")).is_selected() else element.click()
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"theme-icon\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "[style*=\"999999\"][style*=\"4px solid rgb(0, 100, 255)\"]")) > 0
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "link[rel=\"shortcut icon\"][href*=\"page=redcap_icon\"][href*=\"c=0064ff\"]")) > 0
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"theme-banner\"]")))
    self.driver.execute_script("$('[name=\"theme-banner\"]').prop('checked',JSON.parse(sessionStorage.getItem('test-savedsetting'))[0]);$('[name=\"theme-banner-text\"]').val(JSON.parse(sessionStorage.getItem('test-savedsetting'))[1]);$('[name=\"theme-edge\"]').prop('checked',JSON.parse(sessionStorage.getItem('test-savedsetting'))[2]);$('[name=\"theme-icon\"]').prop('checked',JSON.parse(sessionStorage.getItem('test-savedsetting'))[3]);$('[name=\"theme-hue\"][value=\"' + JSON.parse(sessionStorage.getItem('test-savedsetting'))[4] + '\"]').prop('checked',true)")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
