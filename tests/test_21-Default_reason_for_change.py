# Generated from Selenium IDE
# Test name: t21 - Default reason for change
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_21_Default_reason_for_change:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_21_Default_reason_for_change(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker RFC Test')]")) == 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"require-change-reason\"]")))
    self.driver.execute_script("sessionStorage.setItem('test-savedsetting',$('[name=\"require-change-reason\"]:checked').val())")
    self.driver.execute_script("//SETDESC:Click \"Yes, on forms previously marked 'complete' only\"")
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"require-change-reason\"][value=\"2\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "New Project").click()
    self.driver.find_element(By.ID, "app_title").send_keys("REDCap UI Tweaker RFC Test")
    self.driver.find_element(By.ID, "purpose").find_element(By.XPATH, "(descendant::option)[. = 'Practice / Just for fun']").click()
    self.driver.find_element(By.CSS_SELECTOR, ".btn-primaryrc").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker RFC Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "button[onclick*=\"displayCustomizeProjPopup\"]").click()
    self.driver.execute_script("//SETDESC:Assert 'Require a reason' checked")
    self.driver.find_element(By.CSS_SELECTOR, "td:has(#require_change_reason)").send_keys("SAVESCREENSHOT")
    assert self.driver.find_element(By.ID, "require_change_reason").is_selected() is True
    self.driver.find_element(By.CSS_SELECTOR, ".ui-dialog-titlebar-close").click()
    self.driver.find_element(By.CSS_SELECTOR, "[href*=\"ExternalModules/manager/project.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "[data-module=\"redcap_ui_tweaker\"] .external-modules-configure-button").click()
    self.driver.execute_script("//SETDESC:Assert 'Require a reason...' checked")
    self.driver.find_element(By.CSS_SELECTOR, "tr:has([name=\"require-change-reason-complete\"])").send_keys("SAVESCREENSHOT")
    assert self.driver.find_element(By.NAME, "require-change-reason-complete").is_selected() is True
    self.driver.find_element(By.XPATH, "//div[@id='external-modules-configure-modal']//button[contains(.,'Cancel')]").click()
    self.driver.find_element(By.CSS_SELECTOR, "[href*=\"ProjectSetup/index.php\"]").click()
    self.driver.find_element(By.LINK_TEXT, "Other Functionality").click()
    self.driver.find_element(By.CSS_SELECTOR, ".btn-danger").click()
    self.driver.find_element(By.ID, "delete_project_confirm").send_keys("DELETE")
    self.driver.find_element(By.CSS_SELECTOR, ".ui-dialog-buttonset > .ui-button:nth-child(2)").click()
    self.driver.find_element(By.XPATH, "//button[contains(.,'Yes, delete the project') or contains(.,'CONFIRM DELETION')]").click()
    self.driver.find_element(By.XPATH, "//div[contains(.,'successfully deleted')]/button[contains(.,'Close')]").click()
    time.sleep(0.5)
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"require-change-reason\"]")))
    self.driver.execute_script("$('[name=\"require-change-reason\"][value=\"'+sessionStorage.getItem('test-savedsetting')+'\"]').prop('checked',true)")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
